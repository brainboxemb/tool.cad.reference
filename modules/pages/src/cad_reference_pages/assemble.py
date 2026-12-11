"""Assemble prepared main/dev Markdown with the source template of each build."""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile

from .payload import report_payload, require_capacity
from .theme import theme_scope, read_format
from cad_reference_publication.publish import git, remote_sha, fetch_parent, output_tree, publish_tree


def source_sha(scope):
    sha = (scope / "SOURCE_COMMIT.txt").read_text(encoding="utf-8").strip()
    if len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError(f"Invalid source commit in {scope}")
    return sha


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


def publish_pages(repo, build, out, *, base_url):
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
    parser.add_argument("--compact", action="store_true", help="Local compact static HTML experiment")
    parser.add_argument("--theme", type=Path)
    parser.add_argument("--dev-theme", type=Path)
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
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
