"""Compare exact native input/output schemas, with explicit capture coverage."""
import hashlib
from html import escape
import json

from cad_reference_solidcraft.describe import parse_batch


def load_complete(directory, registry):
    """Fail closed for a claimed complete capture that is incomplete or inconsistent."""
    manifest = json.loads((directory / "DESCRIBE_SOURCE.json").read_text(encoding="utf-8"))
    digest = hashlib.sha256((directory / "commands.json").read_bytes()).hexdigest()
    paths = {p.stem: p for p in (directory / "describe").glob("*.json")}
    if manifest["registry_sha256"] != digest or set(paths) != set(registry):
        raise ValueError(f"Incomplete or mismatched describe evidence: {directory}")
    rows = {key: parse_batch(json.loads(path.read_text(encoding="utf-8")), [key])[key] for key, path in paths.items()}
    for field in ("input", "output"):
        if manifest[f"{field}_schema_count"] != sum(row[field] is not None for row in rows.values()):
            raise ValueError(f"Incorrect {field} coverage: {directory}")
    if manifest["command_count"] != len(rows):
        raise ValueError(f"Incorrect command coverage: {directory}")
    return {key: {field: row[field] for field in ("input", "output")} for key, row in rows.items()}


def same(a, b):
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def path_changes(before, after, path=""):
    """Use JSON Pointer paths; arrays are compared as ordered whole values."""
    if same(before, after):
        return []
    if isinstance(before, dict) and isinstance(after, dict):
        result = []
        for key in sorted(before.keys() | after.keys()):
            p = path + "/" + key.replace("~", "~0").replace("/", "~1")
            if key not in before or key not in after:
                result.append({"path": p, "before": {"present": key in before, "value": before.get(key)}, "after": {"present": key in after, "value": after.get(key)}})
            else:
                result.extend(path_changes(before[key], after[key], p))
        return result
    return [{"path": path, "before": {"present": True, "value": before}, "after": {"present": True, "value": after}}]


def compare_schemas(before, after):
    """Both maps must cover their complete registries; null is real native evidence."""
    changed = {}
    for key in sorted(before.keys() & after.keys()):
        fields = {}
        for field in ("input", "output"):
            old, new = before[key][field], after[key][field]
            if not same(old, new):
                state = "introduced" if old is None else "withdrawn" if new is None else "modified"
                fields[field] = {"state": state, "paths": path_changes(old, new)}
        if fields:
            changed[key] = fields
    return {
        "added": {k: after[k] for k in sorted(after.keys() - before.keys())},
        "removed": {k: before[k] for k in sorted(before.keys() - after.keys())},
        "changed": changed,
        "unchanged": len(before.keys() & after.keys()) - len(changed),
    }


def render_schema_diff(delta, old, new):
    lines = [f"# Typed schema changes: {old} → {new}", "", "Exact input/output schema metadata; not a compatibility classification.", ""]
    for category in ("added", "removed", "changed"):
        lines += [f"## {category.title()} ({len(delta[category])})", ""]
        for key, fields in delta[category].items():
            lines.append(f"- `{key}`")
            if category == "changed":
                for field, info in fields.items():
                    lines.append(f"  - {field}: {info['state']} ({len(info['paths'])} changed paths)")
        lines.append("")
    lines.append(f"Unchanged: {delta['unchanged']}. See JSON for exact before/after values and JSON Pointer paths.")
    return "\n".join(lines) + "\n"


def schema_diff_html(delta, old):
    version = escape(old)
    parts = [f'<h2>Typed schema changes from {version}</h2><p><a href="schema-changes-from-{version}.json">Exact JSON diff</a> · <a href="schema-changes-from-{version}.md">Markdown summary</a>. Metadata changes are not necessarily breaking changes.</p>']
    for category in ("added", "removed", "changed"):
        records = delta[category]
        parts.append(f'<details><summary>Schema records {category} ({len(records)})</summary><ul>')
        for key, fields in records.items():
            href = f'../{version}/commands/{escape(key)}.html' if category == "removed" else f'commands/{escape(key)}.html'
            parts.append(f'<li><a href="{href}"><code>{escape(key)}</code></a>')
            if category == "changed":
                for field, info in fields.items():
                    parts.append(f'<details><summary>{escape(field)}: {escape(info["state"])} ({len(info["paths"])} paths)</summary>')
                    for change in info["paths"]:
                        parts.append(f'<p><code>{escape(change["path"] or "(root)")}</code></p><pre>{escape(json.dumps({"before":change["before"],"after":change["after"]}, indent=2, ensure_ascii=False))}</pre>')
                    parts.append("</details>")
            parts.append("</li>")
        parts.append("</ul></details>")
    return "".join(parts)
