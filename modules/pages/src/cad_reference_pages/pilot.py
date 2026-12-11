"""Non-publishing experiment: shared Markdown objects and small Hugo entry pages."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

from .assemble import source_sha
from .payload import report_payload
from .theme import read_format, routes


def conventional_url(relative):
    """The generator's public URL convention; validate it before using it in JS."""
    if not relative.parts or relative.parts[0] != "content" or relative.suffix != ".md":
        raise ValueError(f"Invalid document path: {relative}")
    document = Path(*relative.parts[1:])
    if document.name == "_index.md":
        directory = document.parent.as_posix()
        return "/" if directory == "." else "/" + directory + "/"
    return "/" + document.with_suffix(".html").as_posix()


def prepare_static(source, stage, *, skip=()):
    """Copy existing native evidence unchanged; content and Hugo data are separate."""
    read_format(source)
    source_sha(source)
    static = stage / "static"
    static.mkdir(parents=True)
    for path in source.iterdir():
        if path.name in {"content", "data"} or path.name in skip:
            continue
        if path.name in {"_pilot", "_documents", "_viewer", "_packs", "_native", "_native-manifests", "_native-index.json", "dev"}:
            raise ValueError(f"Reserved pilot path: {path.name}")
        target = static / path.name
        if path.is_dir():
            shutil.copytree(path, target)
        else:
            shutil.copyfile(path, target)
    (static / "_pilot").mkdir()
    return static


def store_bytes(raw, objects):
    digest = hashlib.sha256(raw).hexdigest()
    objects.mkdir(parents=True, exist_ok=True)
    obj = objects / (digest + ".md")
    if not obj.exists():
        obj.write_bytes(raw)
    elif obj.read_bytes() != raw:
        raise ValueError(f"Content address collision: {digest}")
    return obj


def store_document(path, objects):
    return store_bytes(path.read_bytes(), objects)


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
