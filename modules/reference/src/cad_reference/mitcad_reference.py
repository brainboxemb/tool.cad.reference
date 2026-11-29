"""Validate and render Mitcad native reference without a SolidCraft-shaped surrogate."""
from html import escape
import json
from pathlib import Path
import shutil

from cad_reference_comparison.registry import compare
from .schema_view import schema_section
from cad_reference_mitcad.capture import KINDS, validate_names, write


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


def build_backend(source, dest):
    versions = sorted((p for p in (source / "versions").iterdir() if p.is_dir()), key=lambda p: tuple(int(x) for x in p.name.split(".")))
    result = []
    previous = None
    for version in versions:
        manifest, records = validate_snapshot(version)
        target = dest / version.name
        shutil.copytree(version, target)
        shutil.copyfile(source / "LICENSE", target / "LICENSE")
        resource = read(version / "resource.json")["contents"][0]["text"]
        (target / "reference.md").write_text(resource, encoding="utf-8")
        index = {kind: sorted(rows) for kind, rows in records.items()}
        write(target / "index.json", index)
        for key, row in records["commands"].items():
            schema = schema_for(row["pages"])
            if schema is not None:
                write(target / "schemas" / f"{key}.json", schema)
        for key, row in records["tools"].items():
            write(target / "tools" / f"{key}.json", row["tool"])
        entry = {"version": version.name, "registry": False, "native_reference": True, "source": manifest}
        if previous is not None:
            old_version, old_records = previous
            delta = {kind: compare(old_records[kind], rows) for kind, rows in records.items()}
            write(target / f"native-changes-from-{old_version}.json", delta)
            entry["native_compared_to"] = old_version
            entry["native_changes"] = {kind: {k: len(diff[k]) for k in ("added", "removed", "changed")} for kind, diff in delta.items()}
        result.append(entry)
        previous = (version.name, records)
    return result


def json_block(value):
    return '<pre>' + escape(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)) + '</pre>'


def native_markdown(text):
    from markdown_it import MarkdownIt
    return MarkdownIt("commonmark", {"html": False}).enable("table").render(text)


def render_version(base, item, page):
    version = item["version"]
    manifest = item["source"]
    index = read(base / "index.json")
    parts = ['<nav><a href="../../">Reference index</a> · <a href="index.json">Machine index</a> · <a href="SOURCE.json">Capture provenance</a></nav>',
             f'<h1>Mitcad {escape(version)}</h1>',
             '<p>Native headless MCP reference. Model commands, queries, feature definitions and transport tools are distinct. Captured metadata does not verify geometry behavior or live GUI availability.</p>',
             f'<p>{manifest["command_schema_count"]} native command schemas. <a href="reference.md">Original command reference (Markdown)</a> · <a href="resource.json">Exact MCP resource (JSON)</a> · <a href="outline.json">Native outline</a> · <a href="LICENSE">Upstream license</a></p>',
             '<label for="filter">Find a native name</label><br><input id="filter" type="search" placeholder="e.g. extrude, box, sketch">']
    for plural, names in index.items():
        parts.append(f'<section class="group" id="category-{escape(plural)}"><h2>{escape(plural.title())} ({len(names)})</h2><ul class="native-catalog">')
        gaps = manifest["lookup_gaps"].get(plural, [])
        for key in names:
            file = base / plural / f"{key}.json"
            value = read(file)
            body = [f'<nav><a href="../">Mitcad {escape(version)}</a> · <a href="{escape(key)}.json">Native JSON</a></nav>',
                    f'<h1>{escape(key)}</h1><p>{escape(plural)} · Mitcad {escape(version)} · headless MCP</p>']
            if plural == "tools":
                body.append(f'<p>{escape(value.get("description", ""))}</p>')
                if "inputSchema" in value:
                    body.append(schema_section(value["inputSchema"], "MCP input schema"))
                if "outputSchema" in value:
                    body.append(schema_section(value["outputSchema"], "MCP output schema"))
            elif key in gaps:
                body.append("<p>Listed by the native vocabulary, but its reference lookup returns an error. No schema or description is inferred.</p>")
                body.append(json_block(value))
            else:
                first = value[0]
                body.append(f'<p>{escape(first.get("path", first.get("section", "")))}</p>')
                schema = schema_for(value)
                if schema is not None:
                    body.append('<div class="api-eyebrow">Native input contract</div>')
                    if plural == "commands":
                        body.append(f'<p><a href="../schemas/{escape(key)}.json">Schema-only JSON</a></p>')
                    body.append(schema_section(schema, "Native command JSON Schema"))
                elif plural == "commands":
                    body.append("<p>Native command reference has no JSON Schema for this entry.</p>")
                if first.get("example"):
                    body.append(f'<h2>Upstream example (not replay-verified)</h2><pre>{escape(str(first["example"]))}</pre>')
                body.append('<h2>Native reference text</h2>')
                # Join text fragments before parsing: pagination can split a table or fence.
                text = "".join(part.get("text", "") for part in value)
                opened = " open" if schema is None else ""
                body.append(f'<details class="api-disclosure"{opened}><summary>Read native documentation</summary><div class="native-markdown">' + native_markdown(text) + "</div></details>")
            file.with_suffix(".html").write_text(page(f"Mitcad {key}", "".join(body)), encoding="utf-8")
            suffix = " — native lookup gap" if key in gaps else ""
            parts.append(f'<li class="entry"><a href="{escape(plural)}/{escape(key)}.html"><code>{escape(key)}</code></a>{suffix}</li>')
        parts.append("</ul></section>")
    if "native_compared_to" in item:
        old = escape(item["native_compared_to"])
        parts.append(f'<h2>Changes from {old}</h2><p><a href="native-changes-from-{old}.json">Exact native-record diff</a> (not a compatibility classification)</p>')
        parts.append(json_block(item["native_changes"]))
    parts.append("""<script>
document.getElementById('filter').addEventListener('input', function() {
  const q = this.value.trim().toLowerCase();
  document.querySelectorAll('.group').forEach(group => {
    let count = 0;
    group.querySelectorAll('.entry').forEach(row => {
      row.hidden = !row.textContent.toLowerCase().includes(q);
      if (!row.hidden) count++;
    });
    group.hidden = count === 0;
  });
});
</script>""")
    (base / "index.html").write_text(page(f"Mitcad {version}", "".join(parts)), encoding="utf-8")
