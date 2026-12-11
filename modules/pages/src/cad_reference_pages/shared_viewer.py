"""Shared Hextra shells and content-addressed reference documents."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import urlsplit

from .payload import report_payload
from .projection import source_sha, conventional_url, prepare_static, store_bytes
from .native_blocks import compact_document
from .document_packs import pack_documents
from .native_store import BACKENDS, build_native_store, native_routes, verify_native_store
from .theme import read_format, routes


DYNAMIC_KINDS = {"command", "change-detail", "native-reference"}


def shell_route(front):
    """A shell owns one navigation context, not one document."""
    fields = [front.get("referenceBackend"), front.get("referenceVersion"),
              front.get("referenceKind")]
    if any(not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", value)
           or value in {".", ".."} for value in fields):
        raise ValueError(f"Invalid shell context: {fields}")
    return "_viewer/" + "/".join(fields) + "/"


def write_metadata(path, front):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(front, ensure_ascii=False) + "\n\n", encoding="utf-8")


def native_reference_document(path, source, front):
    """Project only a verified pointer to the already published full native Markdown."""
    relative = f"mitcad/{front['referenceVersion']}/reference.md"
    if (front.get("referenceBackend") != "mitcad" or
            not re.fullmatch(r"\d+\.\d+\.\d+", front["referenceVersion"]) or
            front.get("nativeReferenceSource") != relative):
        raise ValueError(f"Invalid native reference source: {path}")
    original = (source / relative).read_bytes()
    generated = path.read_text(encoding="utf-8")
    _, end = json.JSONDecoder().raw_decode(generated)
    if generated[end:] != "\n\n" + original.decode("utf-8").rstrip() + "\n":
        raise ValueError(f"Native reference Markdown differs from captured source: {path}")
    metadata = dict(front, pilotReference={"source": relative, "bytes": len(original),
                                         "sha256": hashlib.sha256(original).hexdigest()})
    return json.dumps(metadata, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n\n"


def prepare_shared_scope(source, stage, objects, *, asset_root, scope_root, defer_native=False, packed=False, fallback_base=None, manifest_routes=None):
    """Keep overview/catalog/research pages static; share command/detail shells."""
    prepare_static(source, stage, skip=BACKENDS if manifest_routes is not None else ())
    shutil.copytree(source / "data", stage / "data")
    if manifest_routes is not None:
        mapping = {path: asset_root + obj for path, obj in manifest_routes.items()}
        (stage / "data/native_routes.json").write_text(json.dumps(mapping, sort_keys=True), encoding="utf-8")
    expected = routes(source / "content")
    shells = {}
    dynamic = set()
    for route, path in expected.items():
        relative = path.relative_to(source)
        front, _ = json.JSONDecoder().raw_decode(path.read_text(encoding="utf-8"))
        if front["url"] != conventional_url(relative):
            raise ValueError(f"Non-conventional pilot route: {relative}")
        if route.startswith("_viewer/"):
            raise ValueError(f"Reserved shell route: {route}")
        target = stage / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if front.get("referenceKind") not in DYNAMIC_KINDS:
            shutil.copyfile(path, target)
            continue
        dynamic.add(route)
        if front["referenceKind"] == "native-reference":
            raw, compact = native_reference_document(path, source, front), True
        else:
            raw, compact = compact_document(path, source) if defer_native else (path.read_bytes(), False)
        obj = store_bytes(raw, objects)
        shell = shell_route(front)
        if shell not in shells:
            metadata = {key: value for key, value in front.items()
                        if key in {"referenceBackend", "referenceVersion", "referenceKind"}}
            metadata.update(title="CAD Reference", type="reference", url="/" + shell,
                            pilotShell=True, pilotAssetRoot=scope_root + "_pilot/",
                            pilotDocumentRoot=asset_root + ("_packs/" if packed else "_documents/"),
                            pilotPacked=packed, pilotDocuments=[],
                            pilotNativeRoot=asset_root if manifest_routes is not None else None)
            shells[shell] = metadata
        shells[shell]["pilotDocuments"].append(obj.stem)
        front.update(type="pilot-entry",
                     pilotObject=obj.stem if packed else asset_root + "_documents/" + obj.name,
                     pilotCompact=compact, pilotPacked=packed,
                     pilotFallback=(fallback_base.rstrip("/") + "/" +
                                    ("dev/" if scope_root != asset_root else "main/") + relative.as_posix())
                                   if fallback_base else None,
                     pilotShellUrl=scope_root + shell + "?object=" + obj.stem,
                     pilotAssetRoot=scope_root + "_pilot/")
        write_metadata(target, front)
    for route, metadata in shells.items():
        # Content lookup names are separate from public shell URLs.
        key = hashlib.sha256(route.encode("utf-8")).hexdigest()
        write_metadata(stage / "content/pilot-shells" / (key + ".md"), metadata)
    return expected, dynamic, shells


def build_shared_viewer(build, out, *, template, parser, license_file, base_url, defer_native=False,
                       dev_template=None, packed=False, fallback_base=None, manifest_native=False):
    """Assemble a complete site without writing any Git refs."""
    if out.exists() and any(out.iterdir()):
        raise ValueError("Pilot output must be empty")
    if out.resolve().is_relative_to(build.resolve()) or build.resolve().is_relative_to(out.resolve()):
        raise ValueError("Pilot output and build must be separate")
    if fallback_base and not re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/blob/[a-f0-9]{40}", fallback_base):
        raise ValueError("Markdown fallback must identify an immutable build commit")
    dev_template = dev_template or template
    read_format(template)
    read_format(dev_template)
    root = urlsplit(base_url).path.rstrip("/") + "/"
    if not root.startswith("/") or root.startswith("//"):
        raise ValueError("Expected an absolute site path")
    for lane in ("main", "dev"):
        read_format(build / lane)
        source_sha(build / lane)
    out.mkdir(parents=True, exist_ok=True)
    counts = {}
    if manifest_native:
        print("Native manifest variant (old native URLs not retained):",
              json.dumps(build_native_store(build, out), sort_keys=True))
    with tempfile.TemporaryDirectory(prefix="reference-hextra-pilot-") as directory:
        work = Path(directory)
        objects = work / "objects" if packed else out / "_documents"
        objects.mkdir(parents=True, exist_ok=True)
        for lane in ("main", "dev"):
            stage, rendered = work / lane, work / (lane + "-public")
            lane_template = template if lane == "main" else dev_template
            shutil.copytree(lane_template, stage)
            scope_suffix = "dev/" if lane == "dev" else ""
            lane_out = out if lane == "main" else out / "dev"
            mapping = native_routes(lane_out) if manifest_native else None
            expected, dynamic, shells = prepare_shared_scope(
                build / lane, stage, objects, asset_root=root, scope_root=root + scope_suffix,
                defer_native=defer_native, packed=packed, fallback_base=fallback_base,
                manifest_routes=mapping)
            # Keep each lane's renderer pinned to its own source template.
            assets = stage / "static/_pilot"
            for name in ("markdown.mjs", "entry.mjs", "hextra.mjs", "native.mjs"):
                shutil.copyfile(lane_template / "viewer" / name, assets / name)
            shutil.copyfile(parser, assets / "markdown-it.mjs")
            shutil.copyfile(license_file, assets / "markdown-it.LICENSE")
            url = base_url.rstrip("/") + "/" + scope_suffix
            subprocess.run(["hugo", "--source", str(stage), "--destination", str(rendered),
                            "--baseURL", url, "--minify"], check=True)
            sizes = {"entry_bytes": 0, "shell_bytes": 0, "static_page_bytes": 0}
            for route in expected:
                page = rendered / route
                html = page.read_text(encoding="utf-8")
                if route in dynamic:
                    sizes["entry_bytes"] += page.stat().st_size
                    if "data-pilot-object=" not in html or page.stat().st_size > 4096:
                        raise RuntimeError(f"Entry is not compact: {lane}/{route}")
                else:
                    sizes["static_page_bytes"] += page.stat().st_size
                    if 'class="reference-body ' not in html:
                        raise RuntimeError(f"Static reference page missing: {lane}/{route}")
            for route in shells:
                page = rendered / route / "index.html"
                sizes["shell_bytes"] += page.stat().st_size
                html = page.read_text(encoding="utf-8")
                if "data-pilot-shell=" not in html:
                    raise RuntimeError(f"Missing Hextra shell: {lane}/{route}")
            for path in (stage / "static").rglob("*"):
                if path.is_file():
                    dest = rendered / path.relative_to(stage / "static")
                    if not dest.is_file() or path.read_bytes() != dest.read_bytes():
                        raise RuntimeError(f"Static evidence changed: {path}")
            shutil.copytree(rendered, lane_out, dirs_exist_ok=True)
            if manifest_native:
                verify_native_store(build / lane, out, lane_out)
                if any((lane_out / relative).is_file() for relative in mapping):
                    raise RuntimeError("Manifest variant unexpectedly retained native aliases")
            counts[lane] = {"entries": len(dynamic), "shells": len(shells),
                            "static_pages": len(expected) - len(dynamic), **sizes}
        print(f"Shared Markdown objects: {len(list(objects.glob('*.md')))}")
        if packed:
            print("Packed Markdown:", json.dumps(pack_documents(objects, out / "_packs"), sort_keys=True))
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print("Hextra pilot layout:", json.dumps(counts, sort_keys=True))
    return report_payload(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--dev-template", type=Path)
    parser.add_argument("--parser", type=Path, required=True)
    parser.add_argument("--license", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--manifest-native", action="store_true",
                        help="Experimental native manifest URLs; incompatible with old native paths")
    parser.add_argument("--fallback-base", help="Immutable GitHub build commit URL for full Markdown fallback")
    parser.add_argument("--packed", action="store_true", help="Experimental shared Markdown packs")
    parser.add_argument("--defer-native", action="store_true", help="Load verified native JSON ranges on demand")
    args = parser.parse_args()
    build_shared_viewer(args.build, args.out, template=args.template, parser=args.parser,
                       license_file=args.license, base_url=args.base_url, defer_native=args.defer_native,
                       dev_template=args.dev_template, packed=args.packed, fallback_base=args.fallback_base,
                       manifest_native=args.manifest_native)


if __name__ == "__main__":
    main()
