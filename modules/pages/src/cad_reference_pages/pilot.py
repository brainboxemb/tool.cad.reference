"""Non-publishing experiment: shared Markdown objects and small Hugo entry pages."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

from .projection import source_sha, conventional_url, prepare_static, store_document
from .payload import report_payload
from .theme import read_format, routes


def prepare_scope(source, stage, objects, *, asset_root):
    """Project metadata into Hugo; preserve full Markdown bytes in one shared store."""
    prepare_static(source, stage)
    expected = routes(source / "content")
    for route, path in expected.items():
        obj = store_document(path, objects)
        front, _ = json.JSONDecoder().raw_decode(path.read_text(encoding="utf-8"))
        relative = path.relative_to(source)
        if front["url"] != conventional_url(relative):
            raise ValueError(f"Non-conventional pilot route: {relative}: {front['url']}")
        front.update(pilotObject=asset_root + "_documents/" + obj.name,
                     pilotSource=relative.as_posix(),
                     pilotAssetRoot=asset_root + "_pilot/")
        target = stage / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(front, ensure_ascii=False) + "\n\n", encoding="utf-8")
    return expected


def build_pilot(build, out, *, template, parser, license_file, base_url):
    """Render a disposable local site only; never modify build or publication refs."""
    if out.exists() and any(out.iterdir()):
        raise ValueError("Pilot output must be empty")
    if out.resolve().is_relative_to(build.resolve()) or build.resolve().is_relative_to(out.resolve()):
        raise ValueError("Pilot output and build must be separate")
    for lane in ("main", "dev"):
        read_format(build / lane)
        source_sha(build / lane)
    root = urlsplit(base_url).path.rstrip("/") + "/"
    if not root.startswith("/") or root.startswith("//"):
        raise ValueError("Expected an absolute site path")
    out.mkdir(parents=True, exist_ok=True)
    objects = out / "_documents"
    with tempfile.TemporaryDirectory(prefix="reference-pilot-") as directory:
        work = Path(directory)
        for lane in ("main", "dev"):
            source = build / lane
            stage, rendered = work / lane, work / (lane + "-public")
            shutil.copytree(template, stage)
            expected = prepare_scope(source, stage, objects, asset_root=root)
            if lane == "main":
                assets = stage / "static/_pilot"
                for name in ("viewer.mjs", "viewer.css", "markdown.mjs", "native.mjs"):
                    shutil.copyfile(template / "viewer" / name, assets / name)
                shutil.copyfile(parser, assets / "markdown-it.mjs")
                shutil.copyfile(license_file, assets / "markdown-it.LICENSE")
            url = base_url.rstrip("/") + "/" + ("dev/" if lane == "dev" else "")
            subprocess.run(["hugo", "--source", str(stage), "--destination", str(rendered),
                            "--baseURL", url, "--minify"], check=True)
            for route in expected:
                page = rendered / route
                if not page.is_file() or "data-pilot-object=" not in page.read_text(encoding="utf-8"):
                    raise RuntimeError(f"Missing pilot entry: {lane}/{route}")
            for path in (stage / "static").rglob("*"):
                if path.is_file():
                    dest = rendered / path.relative_to(stage / "static")
                    if not dest.is_file() or path.read_bytes() != dest.read_bytes():
                        raise RuntimeError(f"Static evidence changed: {path}")
            target = out if lane == "main" else out / "dev"
            shutil.copytree(rendered, target, dirs_exist_ok=True)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Shared Markdown objects: {len(list(objects.glob('*.md')))}")
    return report_payload(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--parser", type=Path, required=True)
    parser.add_argument("--license", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    args = parser.parse_args()
    build_pilot(args.build, args.out, template=args.template, parser=args.parser,
                license_file=args.license, base_url=args.base_url)


if __name__ == "__main__":
    main()
