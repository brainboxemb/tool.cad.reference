"""Capture the native typed command contracts, without inventing missing schemas."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from cad_reference_solidcraft.capture import capture_runtime, normalized_registry, _runtime_command_results, write_describe_snapshot


def parse_batch(payload, ids):
    if not isinstance(payload, list) or len(payload) != len(ids):
        raise ValueError("Unexpected engine.describe result count")
    result = {}
    for row in payload:
        if not isinstance(row, dict) or row.get("id") not in ids or row["id"] in result:
            raise ValueError("Missing, unexpected or duplicate describe ID")
        for field in ("input", "output"):
            if field not in row or not (row[field] is None or isinstance(row[field], (dict, bool))):
                raise ValueError(f"{row['id']}: invalid {field} schema")
        result[row["id"]] = row
    if set(result) != set(ids):
        raise ValueError("Incomplete describe batch")
    return result


def collect(image, ids, batch_size=40):
    if batch_size < 1:
        raise ValueError("batch size must be positive")
    result = {}
    for start in range(0, len(ids), batch_size):
        batch = ids[start:start + batch_size]
        payload = _runtime_command_results(image, [{"command": "engine.describe", "params": {"command": key}} for key in batch])
        result.update(parse_batch(payload, batch))
        print(f"Captured {len(result)}/{len(ids)} contracts", flush=True)
    return result


def capture(version_dir, image, version, batch_size=40):
    source = version_dir / "commands.json"
    registry = normalized_registry(json.loads(source.read_text(encoding="utf-8")))
    actual_version, actual_registry = capture_runtime(image)
    if not re.search(r'(?<![\w.])' + re.escape(version) + r'(?![\w.\-+])', actual_version):
        raise RuntimeError(f"Unexpected runtime: {actual_version}")
    if actual_registry != registry:
        raise RuntimeError("Runtime registry differs from accepted evidence")
    ids = [row["id"] for row in registry]
    if any(not re.fullmatch(r"[A-Za-z0-9_.-]+", key) or key in {".", ".."} for key in ids):
        raise ValueError("Unsafe command ID")
    records = collect(image, ids, batch_size)
    # Verify a second read, including the original targeted captures.
    if collect(image, ids, batch_size) != records:
        raise RuntimeError("Describe results differ between repeated captures")
    dest = version_dir / "describe"
    manifest = {
        "backend": "solidcraft", "version": version, "runtime_image": image,
        "cli_version": actual_version, "registry_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "command_count": len(records),
        "input_schema_count": sum(row["input"] is not None for row in records.values()),
        "output_schema_count": sum(row["output"] is not None for row in records.values()),
        "capture_method": "engine.describe; strict parameter check; two matching reads",
    }
    # Check all existing files before writing any additions.
    for path in dest.glob("*.json"):
        if path.stem not in records or json.loads(path.read_text(encoding="utf-8")) != [records[path.stem]]:
            raise RuntimeError(f"Existing targeted evidence differs: {path}")
    metadata = version_dir / "DESCRIBE_SOURCE.json"
    if metadata.exists() and json.loads(metadata.read_text(encoding="utf-8")) != manifest:
        raise RuntimeError("Existing manifest differs")
    for key, row in records.items():
        path = dest / f"{key}.json"
        if not path.exists():
            write_describe_snapshot(path, [row])
    if not metadata.exists():
        write_describe_snapshot(metadata, manifest)
    print(json.dumps(manifest, indent=2), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", required=True)
    p.add_argument("--image", required=True)
    p.add_argument("--version-dir", type=Path, required=True)
    p.add_argument("--batch-size", type=int, default=40)
    a = p.parse_args()
    capture(a.version_dir, a.image, a.version, a.batch_size)
