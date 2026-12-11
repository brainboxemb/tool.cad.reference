"""Measure the generated Pages payload without altering reference evidence."""

import json
from pathlib import Path
import sys


PUBLISHED_SITE_LIMIT_BYTES = 1_000_000_000


def measure_payload(root: Path) -> dict:
    """Count logical published files and uncompressed bytes by lane and type."""
    if not root.is_dir():
        raise ValueError(f"Pages output directory does not exist: {root}")

    lanes = {
        lane: {
            kind: {"files": 0, "bytes": 0}
            for kind in ("html", "json", "other")
        }
        for lane in ("main", "dev")
    }
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        lane = "dev" if path.relative_to(root).parts[0] == "dev" else "main"
        kind = path.suffix.lower().removeprefix(".")
        if kind not in ("html", "json"):
            kind = "other"
        bucket = lanes[lane][kind]
        bucket["files"] += 1
        bucket["bytes"] += path.stat().st_size

    total_files = sum(
        bucket["files"] for types in lanes.values() for bucket in types.values()
    )
    total_bytes = sum(
        bucket["bytes"] for types in lanes.values() for bucket in types.values()
    )
    return {
        "lanes": lanes,
        "total_files": total_files,
        "total_bytes": total_bytes,
        "limit_bytes": PUBLISHED_SITE_LIMIT_BYTES,
        "over_limit": total_bytes > PUBLISHED_SITE_LIMIT_BYTES,
    }


def report_payload(root: Path) -> dict:
    """Report the deployment size; advisory only pending capacity resolution."""
    inventory = measure_payload(root)
    print("Pages payload (uncompressed):")
    print(json.dumps(inventory, indent=2, sort_keys=True))
    if inventory["over_limit"]:
        print(
            "WARNING: Pages payload exceeds the documented 1 GB published "
            "site limit; deployment may fail. See issue #119.",
            file=sys.stderr,
        )
    return inventory

def require_capacity(root: Path) -> dict:
    """Fail before any publication write when the documented site limit is exceeded."""
    inventory = report_payload(root)
    if inventory["over_limit"]:
        raise RuntimeError(
            f"Pages payload {inventory['total_bytes']} exceeds "
            f"{inventory['limit_bytes']} bytes; refusing publication"
        )
    return inventory
