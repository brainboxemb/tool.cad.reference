"""Assemble prepared main/dev Markdown with the source template of each build."""
import argparse
import re
from pathlib import Path
import shutil
import subprocess
import tempfile

from .payload import report_payload, require_capacity
from .theme import theme_scope, read_format
from .projection import source_sha
from .hextra_pilot import build_hextra_pilot
from cad_reference_publication.publish import git, remote_sha, fetch_parent, output_tree, publish_tree


def extract_template(repo, scope, dest):
    """Use the exact source commit that produced the scope, not the current branch tip."""
    sha = source_sha(scope)
    git(repo, "fetch", "--no-tags", "origin", sha)
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp) / "site.tar"
        git(repo, "archive", "--format=tar", f"--output={archive}", sha, "site")
        shutil.unpack_archive(str(archive), str(dest), "tar")
    template = dest / "site"
    read_format(template)
    return template


def assemble(build, out, *, theme, dev_theme, base_url, compact=False):
    if out.exists() and any(out.iterdir()):
        raise ValueError("Pages output must be empty")
    for lane, template in (("main", theme), ("dev", dev_theme)):
        scope = build / lane
        read_format(scope)
        read_format(template)
        source_sha(scope)
    options = {"compact": True} if compact else {}
    theme_scope(build / "main", out, theme, base_url.rstrip("/") + "/", **options)
    theme_scope(build / "dev", out / "dev", dev_theme, base_url.rstrip("/") + "/dev/", **options)
    (out / ".nojekyll").write_text("", encoding="utf-8")


def assemble_shared_candidate(repo, build, out, *, base_url, parser, license_file, repository):
    """Rehearse a deployment from the exact published build and source templates.

    No branch update is performed here. Both templates must support the packed
    viewer, and the original full Markdown fallback is pinned to the build SHA.
    """
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Invalid GitHub repository name")
    source = git(build, "rev-parse", "HEAD")
    if not re.fullmatch(r"[a-f0-9]{40}", source):
        raise ValueError("Invalid build commit")
    if remote_sha(repo, "build") != source:
        raise RuntimeError("Build advanced; refusing stale Pages candidate")
    if git(build, "status", "--porcelain", "--untracked-files=all"):
        raise RuntimeError("Build checkout is dirty; refusing an unpinned Pages candidate")
    with tempfile.TemporaryDirectory(prefix="reference-templates-") as temp:
        root = Path(temp)
        main = extract_template(repo, build / "main", root / "main")
        dev = extract_template(repo, build / "dev", root / "dev")
        expected = "packed-hextra-v1"
        for lane, template in (("main", main), ("dev", dev)):
            marker = template / "PAGES_RENDERER.txt"
            if not marker.is_file() or marker.read_text(encoding="utf-8").strip() != expected:
                raise RuntimeError(f"Waiting for compatible source-pinned {lane} Pages renderer")
        build_hextra_pilot(build, out, template=main, dev_template=dev,
                           parser=parser, license_file=license_file, base_url=base_url,
                           packed=True, defer_native=True,
                           fallback_base=f"https://github.com/{repository}/blob/{source}")
    (out / "BUILD_COMMIT.txt").write_text(source + "\n", encoding="utf-8")
    require_capacity(out)
    if remote_sha(repo, "build") != source:
        raise RuntimeError("Build advanced during Pages candidate assembly")
    return source


def publish_pages(repo, build, out, *, base_url, shared=False, parser=None,
                  license_file=None, repository=None):
    """Publish only a fully assembled, current and capacity-qualified site."""
    if shared:
        if not all((parser, license_file, repository)):
            raise ValueError("Shared publication requires a pinned parser, license and repository")
        source = assemble_shared_candidate(repo, build, out, base_url=base_url,
                                           parser=parser, license_file=license_file,
                                           repository=repository)
    else:
        source = git(build, "rev-parse", "HEAD")
        if remote_sha(repo, "build") != source:
            raise RuntimeError("Build advanced; refusing stale Pages publication")
        with tempfile.TemporaryDirectory(prefix="reference-templates-") as temp:
            root = Path(temp)
            main = extract_template(repo, build / "main", root / "main")
            dev = extract_template(repo, build / "dev", root / "dev")
            assemble(build, out, theme=main, dev_theme=dev, base_url=base_url)
        (out / "BUILD_COMMIT.txt").write_text(source + "\n", encoding="utf-8")
        require_capacity(out)
    tree = output_tree(repo, out)
    parent = fetch_parent(repo, "gh-pages")
    if remote_sha(repo, "build") != source:
        raise RuntimeError("Build advanced during Pages assembly")
    return publish_tree(repo, "gh-pages", tree, parent, f"Pages from build {source}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--shared", action="store_true", help="Publish the compatible packed Hextra renderer")
    parser.add_argument("--shared-candidate", action="store_true", help="Source-pinned shared viewer rehearsal; never publish")
    parser.add_argument("--parser", type=Path)
    parser.add_argument("--license", type=Path)
    parser.add_argument("--repository", help="GitHub owner/repository for immutable Markdown fallback")
    parser.add_argument("--compact", action="store_true", help="Local compact static HTML experiment")
    parser.add_argument("--theme", type=Path)
    parser.add_argument("--dev-theme", type=Path)
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
    if args.shared_candidate:
        if args.publish or args.shared or args.compact or args.theme or args.dev_theme or not all((args.parser, args.license, args.repository)):
            parser.error("Shared candidate requires parser, license and repository; no publication or template overrides")
        print(assemble_shared_candidate(Path.cwd(), args.build.resolve(), args.out.resolve(),
                                        base_url=args.base_url, parser=args.parser.resolve(),
                                        license_file=args.license.resolve(), repository=args.repository))
        return
    if args.shared:
        if not args.publish or args.compact or args.theme or args.dev_theme or not all((args.parser, args.license, args.repository)):
            parser.error("Shared publication requires --publish, parser, license and repository; no template overrides")
        print(publish_pages(Path.cwd(), args.build.resolve(), args.out.resolve(), base_url=args.base_url,
                            shared=True, parser=args.parser.resolve(), license_file=args.license.resolve(),
                            repository=args.repository))
        return
    if args.parser or args.license or args.repository:
        parser.error("Parser, license and repository are only for shared rendering")
    if args.publish:
        if args.theme or args.dev_theme or args.compact:
            parser.error("Publication resolves templates from recorded source commits; compact is local only")
        print(publish_pages(Path.cwd(), args.build.resolve(), args.out.resolve(), base_url=args.base_url))
    else:
        if not args.theme or not args.dev_theme:
            parser.error("Local assembly requires both --theme and --dev-theme")
        assemble(args.build, args.out, theme=args.theme, dev_theme=args.dev_theme, base_url=args.base_url,
                 compact=args.compact)
        report_payload(args.out)


if __name__ == "__main__":
    main()
