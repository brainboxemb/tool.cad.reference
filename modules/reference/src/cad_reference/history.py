"""Version history from captured registries and adjacent verified schema comparisons."""
from collections import defaultdict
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
