"""Compare complete command records by stable ID, not text line positions."""
from __future__ import annotations

import json
from pathlib import Path


def load_registry(path: Path) -> dict:
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"{path}: expected non-empty registry array")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not row["id"]:
            raise ValueError(f"{path}: invalid command record")
        if row["id"] in result:
            raise ValueError(f"{path}: duplicate command {row['id']}")
        result[row["id"]] = row
    return result


def compare(before: dict, after: dict) -> dict:
    """Return full added/removed records and old/new values of changed fields.

    Missing fields are distinct from explicit null; lists retain their order.
    """
    added = sorted(after.keys() - before.keys())
    removed = sorted(before.keys() - after.keys())
    changed = {}
    for key in sorted(before.keys() & after.keys()):
        old, new = before[key], after[key]
        fields = {}
        for field in sorted(old.keys() | new.keys()):
            left = {"present": field in old, "value": old.get(field)}
            right = {"present": field in new, "value": new.get(field)}
            if json.dumps(left, sort_keys=True) != json.dumps(right, sort_keys=True):
                fields[field] = {"before": left, "after": right}
        if fields:
            changed[key] = fields
    return {
        "added": {key: after[key] for key in added},
        "removed": {key: before[key] for key in removed},
        "changed": changed,
        "unchanged": len(before.keys() & after.keys()) - len(changed),
    }


def render_diff(result: dict, old: str, new: str) -> str:
    lines = [f"# {old} → {new}", "", "Registry comparison; not a runtime compatibility guarantee.", ""]
    for category in ("added", "removed", "changed"):
        records = result[category]
        lines.extend([f"## {category.title()} ({len(records)})", ""])
        for key, record in records.items():
            suffix = ": " + ", ".join(record) if category == "changed" else ""
            lines.append(f"- `{key}`{suffix}")
        if not records:
            lines.append("None.")
        lines.append("")
    lines.append(f"Unchanged: {result['unchanged']}. See JSON for exact before/after values.")
    return "\n".join(lines) + "\n"
