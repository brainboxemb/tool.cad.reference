"""Validate complete captured native Mitcad evidence."""
import json
from .capture import KINDS, validate_names


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def schema_for(pages):
    schemas = [p["schema"] for p in pages if p.get("schema") is not None]
    if not schemas:
        return None
    if any(s != schemas[0] for s in schemas):
        raise ValueError("Inconsistent schema across native reference pages")
    return schemas[0]


def validate_snapshot(source):
    manifest = read(source / "SOURCE.json")
    vocabulary = read(source / "vocabulary.json")
    outline = read(source / "outline.json")
    if manifest["backend"] != "mitcad" or manifest["version"] != source.name:
        raise ValueError("Mitcad snapshot identity mismatch")
    records = {}
    for kind, plural in KINDS.items():
        names = validate_names(vocabulary[plural])
        if names != validate_names(outline[0][plural]) or manifest["counts"][plural] != len(names):
            raise ValueError(f"Incorrect vocabulary coverage: {plural}")
        paths = {p.stem: p for p in (source / plural).glob("*.json")}
        if set(paths) != set(names):
            raise ValueError(f"Missing native records: {plural}")
        records[plural] = {}
        gaps = []
        for key in names:
            pages = read(paths[key])
            if not isinstance(pages, list) or not pages:
                raise ValueError(f"Empty native record: {key}")
            if len(pages) == 1 and isinstance(pages[0].get("error"), str):
                gaps.append(key)
            elif any(p.get(kind) != key or p.get("permitted") is False for p in pages):
                raise ValueError(f"Wrong native entry: {key}")
            if pages[-1].get("truncated") or any(not p.get("truncated") for p in pages[:-1]):
                raise ValueError(f"Incomplete pagination: {key}")
            records[plural][key] = {"id": key, "pages": pages}
        if gaps != sorted(manifest["lookup_gaps"][plural]):
            raise ValueError(f"Native lookup gap manifest mismatch: {plural}")
    tools = read(source / "tools.json")["tools"]
    names = validate_names([tool["name"] for tool in tools])
    if len(names) != manifest["tool_count"]:
        raise ValueError("MCP tool count mismatch")
    records["tools"] = {tool["name"]: {"id": tool["name"], "tool": tool} for tool in tools}
    if sum(schema_for(row["pages"]) is not None for row in records["commands"].values()) != manifest["command_schema_count"]:
        raise ValueError("Command schema count mismatch")
    return manifest, records

