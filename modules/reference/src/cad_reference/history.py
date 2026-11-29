"""Version history from captured registries and adjacent verified schema comparisons."""
from collections import defaultdict
from html import escape
import json


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def build_history(root, versions):
    history = defaultdict(list)
    previous = None
    for item in versions:
        version = item["version"]
        if not item.get("registry"):
            previous = None
            continue
        base = root / version
        ids = set(read(base / "index.json"))
        registry = read(base / f'changes-from-{item["compared_to"]}.json') if "compared_to" in item else None
        schemas = read(base / f'schema-changes-from-{item["schema_compared_to"]}.json') if "schema_compared_to" in item else None
        for key in sorted(ids | (previous or set())):
            present = key in ids
            if registry is None:
                state = "baseline"
            elif key in registry["added"]:
                state = "added"
            elif key in registry["removed"]:
                state = "removed"
            elif key in registry["changed"]:
                state = "metadata changed"
            else:
                state = "unchanged"
            fields = {}
            if schemas is not None and key in schemas["changed"]:
                fields = {field: value["state"] for field, value in schemas["changed"][key].items()}
            history[key].append({"version": version, "present": present, "registry": state,
                                 "schema": fields, "schema_compared": schemas is not None and present and key in (previous or set())})
        previous = ids
    return dict(history)


def history_html(rows, current, key):
    parts = ["<h2>Version history</h2><p>Adjacent captured releases; metadata changes are not a compatibility guarantee.</p>",
             "<table><thead><tr><th>Version</th><th>Registry</th><th>Typed schema</th></tr></thead><tbody>"]
    for row in reversed(rows):
        version = escape(row["version"])
        title = version + (" (current)" if row["version"] == current else "")
        if row["present"] and row["version"] != current:
            title = f'<a href="../../{version}/commands/{escape(key)}.html">{title}</a>'
        schema = ", ".join(f"{field}: {state}" for field, state in row["schema"].items())
        if not schema:
            schema = "unchanged" if row["schema_compared"] else "not compared"
        parts.append(f'<tr><td>{title}</td><td>{escape(row["registry"])}</td><td>{escape(schema)}</td></tr>')
    parts.append("</tbody></table>")
    return "".join(parts)
