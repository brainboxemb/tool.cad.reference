"""Measure an optional content-addressed native delivery contract without publishing."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from .projection import source_sha
from .payload import measure_payload
from .theme import read_format


BACKENDS = ("solidcraft", "mitcad")


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True,
                               separators=(",", ":")) + "\n", encoding="utf-8")


def backend_files(scope):
    """Enumerate immutable backend/version files, independently of presentation."""
    for backend in BACKENDS:
        base = scope / backend
        if not base.is_dir():
            continue
        for version in sorted(base.iterdir()):
            if not version.is_dir() or not re.fullmatch(r"\d+\.\d+\.\d+", version.name):
                raise ValueError(f"Unexpected native version path: {version}")
            for path in sorted(version.rglob("*")):
                if path.is_symlink():
                    raise ValueError(f"Symlink is not native evidence: {path}")
                if path.is_file():
                    yield backend, version.name, path


def object_path(path, digest):
    suffix = path.suffix.lower()
    if suffix not in {".json", ".md", ".txt"}:
        suffix = ".txt" if path.name == "LICENSE" else ".bin"
    return f"_native/objects/{digest[:2]}/{digest}{suffix}"


def build_native_store(build, out, *, candidate=None):
    """Write shared blobs and lane/version manifests, preserving every source byte.

    This is a separate alternative API, not an alias for old Pages JSON URLs.
    """
    if out.exists() and any(out.iterdir()):
        raise ValueError("Native store output must be empty")
    if out.resolve().is_relative_to(build.resolve()) or build.resolve().is_relative_to(out.resolve()):
        raise ValueError("Native store and build must be separate")
    for lane in ("main", "dev"):
        read_format(build / lane)
        source_sha(build / lane)
    out.mkdir(parents=True, exist_ok=True)
    original_bytes = original_files = 0
    for lane in ("main", "dev"):
        scope = build / lane
        lane_out = out if lane == "main" else out / "dev"
        manifests = {}
        for backend, version, path in backend_files(scope):
            relative = path.relative_to(scope).as_posix()
            raw = path.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            name = object_path(path, digest)
            target = out / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                target.write_bytes(raw)
            elif target.read_bytes() != raw:
                raise ValueError(f"Native object collision: {name}")
            manifest = manifests.setdefault((backend, version), {})
            key = path.relative_to(scope / backend / version).as_posix()
            manifest[key] = {"object": name, "sha256": digest, "bytes": len(raw)}
            original_bytes += len(raw)
            original_files += 1
            if candidate is not None:
                candidate_scope = candidate if lane == "main" else candidate / "dev"
                if (candidate_scope / relative).read_bytes() != raw:
                    raise ValueError(f"Candidate native bytes changed: {lane}/{relative}")
        index = {"format": 1, "source_commit": source_sha(scope),
                 "object_root": "./" if lane == "main" else "../", "versions": {}}
        for (backend, version), manifest in sorted(manifests.items()):
            name = f"_native-manifests/{backend}/{version}.json"
            write_json(lane_out / name, {"format": 1, "backend": backend,
                                         "version": version, "files": manifest})
            index["versions"].setdefault(backend, {})[version] = name
        write_json(lane_out / "_native-index.json", index)
        verify_native_store(scope, out, lane_out)
    inventory = measure_payload(out)
    result = {"original_native_bytes": original_bytes, "original_native_files": original_files,
              "native_store_bytes": inventory["total_bytes"], "native_store_files": inventory["total_files"],
              "unique_objects": sum(1 for path in (out / "_native/objects").rglob("*") if path.is_file())}
    if candidate is not None:
        current = measure_payload(candidate)
        result["candidate_with_native_store_projection"] = {
            "bytes": current["total_bytes"] - original_bytes + result["native_store_bytes"],
            "files": current["total_files"] - original_files + result["native_store_files"],
            "note": "Alternative manifest API, not a deployed site or old-URL compatibility."
        }
    return result


def native_routes(lane_out):
    """Return logical lane paths and shared object paths from verified manifests."""
    index = json.loads((lane_out / "_native-index.json").read_text(encoding="utf-8"))
    routes = {}
    for backend, versions in index["versions"].items():
        for version, name in versions.items():
            manifest = json.loads((lane_out / name).read_text(encoding="utf-8"))
            for path, record in manifest["files"].items():
                routes[f"{backend}/{version}/{path}"] = record["object"]
    return routes


def verify_native_store(scope, root, lane_out):
    """Check all manifest paths resolve byte-for-byte, with no missing or extra records."""
    index = json.loads((lane_out / "_native-index.json").read_text(encoding="utf-8"))
    if index["source_commit"] != source_sha(scope):
        raise ValueError("Native manifest source revision mismatch")
    expected = {(backend, version, path.relative_to(scope / backend / version).as_posix()): path
                for backend, version, path in backend_files(scope)}
    for backend, versions in index["versions"].items():
        for version, name in versions.items():
            manifest = json.loads((lane_out / name).read_text(encoding="utf-8"))
            if manifest["backend"] != backend or manifest["version"] != version:
                raise ValueError("Native manifest identity mismatch")
            for key, record in manifest["files"].items():
                path = expected.pop((backend, version, key), None)
                if path is None:
                    raise ValueError(f"Unexpected native manifest record: {backend}/{version}/{key}")
                raw = path.read_bytes()
                if record["bytes"] != len(raw) or record["sha256"] != hashlib.sha256(raw).hexdigest():
                    raise ValueError(f"Native manifest digest mismatch: {path}")
                if record["object"] != object_path(path, record["sha256"]):
                    raise ValueError(f"Native manifest object path mismatch: {path}")
                if (root / record["object"]).read_bytes() != raw:
                    raise ValueError(f"Native object bytes changed: {path}")
    if expected:
        raise ValueError(f"Native manifest missing {len(expected)} paths")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--candidate", type=Path)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    result = build_native_store(args.build, args.out, candidate=args.candidate)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
