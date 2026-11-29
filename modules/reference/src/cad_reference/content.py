"""Build native Markdown documents and small Hugo navigation data from prepared evidence."""
import json
from pathlib import Path

from .history import build_history
from .release_overview import release_overview
from .changes_markdown import comparison_pages
from .markdown import fence, link, read, table, text, write_page
from .schema_markdown import schema_markdown
from cad_reference_mitcad.snapshot import schema_for


def title(backend):
    return {"solidcraft": "SolidCraft", "mitcad": "Mitcad"}.get(backend, backend)


def native_link(relative, file):
    # Source links work in the build branch. Hugo's link hook maps them to static URLs.
    import posixpath
    return posixpath.relpath(file.as_posix(), (Path("content") / relative.parent).as_posix())


def schema_history(rows, version, key):
    result = []
    for row in reversed(rows):
        v = row["version"]
        label = v + (" (current)" if v == version else "")
        if row["present"] and v != version:
            label = link(label, f"../../{v}/commands/{key}.md")
        state = ", ".join(f"{field}: {value}" for field, value in row["schema"].items())
        result.append((label, text(row["registry"]), text(state or ("unchanged" if row["schema_compared"] else "not compared"))))
    return ["## Version history", "", *table(("Version", "Registry", "Typed schema"), result),
            "Metadata changes are not a compatibility guarantee.", ""]


def solidcraft_content(out, content, item, history):
    version = item["version"]
    prefix = Path("solidcraft") / version
    base = out / prefix
    relative = prefix / "_index.md"
    ids = read(base / "index.json")
    groups = {}
    for key in ids:
        record = read(base / "commands" / f"{key}.json")
        group = key.split(".", 1)[0]
        groups.setdefault(group, []).append(record)
        doc = prefix / "commands" / f"{key}.md"
        raw = prefix / "commands" / f"{key}.json"
        describe = prefix / "describe" / f"{key}.json"
        sources = [link("Registry JSON", native_link(doc, raw))]
        lines = []
        if (out / describe).is_file():
            matches = [row for row in read(out / describe) if row.get("id") == key]
            if len(matches) != 1:
                raise ValueError(f"Incorrect describe evidence: {key}")
            sources.append(link("Exact engine.describe JSON", native_link(doc, describe)))
            schema = matches[0].get("input")
            if not isinstance(schema, dict) or not schema.get("description"):
                lines.extend([text(record.get("label", key)), ""])
            for field in ("input", "output"):
                if field in matches[0]:
                    lines.extend(schema_markdown(matches[0][field], f"{field.title()} JSON Schema"))
        else:
            lines.extend([text(record.get("label", key)), "", "Typed schema not captured for this version and command.", ""])
        lines[:0] = [" · ".join(sources), ""]
        lines.extend(["## Registry metadata", "", "Native parameter summary:", "", fence(str(record.get("params", "")), "text"), "", fence(record), "", *schema_history(history.get(key, []), version, key)])
        write_page(content, doc, key, lines, referenceBackend="solidcraft", referenceVersion=version, referenceCategory=group, referenceKind="command")
    lines = [f"{len(ids)} registered commands.", "", link("Full registry JSON", native_link(relative, prefix / "commands.json")), "",
             link("Source evidence", native_link(relative, prefix / "SOURCE.md")), ""]
    if "describe" in item:
        coverage = item["describe"]
        lines.extend([f'{coverage["input_schema_count"]} input and {coverage["output_schema_count"]} output schemas.',
                      "", link("Capture provenance", native_link(relative, prefix / "DESCRIBE_SOURCE.json")), ""])
    if "compared_to" in item or "schema_compared_to" in item:
        summaries = []
        for field, counts, label in (("compared_to", "changes", "Registry"),
                                     ("schema_compared_to", "schema_changes", "Typed")):
            if field in item:
                delta = item[counts]
                summaries.append(f"{label} from {item[field]}: +{delta['added']} / −{delta['removed']} / {delta['changed']} changed")
        lines.extend([link("Version changes", "changes.md") + " — " + " · ".join(summaries), ""])
        changes = ["Registry and typed metadata changes are not a compatibility classification.", ""]
        for field, filename in (("compared_to", "changes-from-"), ("schema_compared_to", "schema-changes-from-")):
            if field in item:
                old = item[field]
                name = filename + old
                changes.extend([link(f"Exact {('typed schema' if field.startswith('schema') else 'registry')} JSON diff",
                                     native_link(prefix / "changes.md", prefix / (name + ".json"))), "",
                                *comparison_pages(content, prefix, old, version, read(base / (name + ".json")),
                                                  typed=field.startswith("schema"))])
        write_page(content, prefix / "changes.md", f"SolidCraft {version} changes", changes, referenceBackend="solidcraft", referenceVersion=version, referenceKind="changes")
    lines.extend(["## Command registry", ""])
    for group, records in sorted(groups.items()):
        lines.extend(["### " + group, "", *table(("Command ID", "Label", "Parameter summary"), [
            (link(row["id"], f'commands/{row["id"]}.md'), text(row.get("label", "")), text(row.get("params", "")))
            for row in records])])
    write_page(content, relative, f"SolidCraft {version}", lines, referenceBackend="solidcraft", referenceVersion=version, referenceKind="catalog")
    return [{"name": group, "count": len(rows)} for group, rows in sorted(groups.items())]


def mitcad_content(out, content, item):
    version = item["version"]
    prefix = Path("mitcad") / version
    base = out / prefix
    relative = prefix / "_index.md"
    manifest = item["source"]
    index = read(base / "index.json")
    lines = ["Native headless MCP reference. Metadata does not verify geometry behavior or GUI availability.", "",
             f'{manifest["command_schema_count"]} native command schemas.', "",
             link("Original command reference", native_link(relative, prefix / "reference.md")), "",
             link("Capture provenance", native_link(relative, prefix / "SOURCE.json")), "",
             link("Upstream license", native_link(relative, prefix / "LICENSE")), ""]
    if "native_compared_to" in item:
        old = item["native_compared_to"]
        lines.extend([f"**Native changes from {old}**", "",
                      link("Exact native JSON diff", native_link(relative, prefix / f"native-changes-from-{old}.json")), "",
                      *table(("Category", "Added", "Removed", "Changed"), [
                          (text(kind), str(delta["added"]), str(delta["removed"]), str(delta["changed"]))
                          for kind, delta in sorted(item["native_changes"].items())
                      ])])
    for category, names in sorted(index.items()):
        lines.extend([f"## {category.title()} ({len(names)})", ""])
        gaps = manifest["lookup_gaps"].get(category, [])
        for key in names:
            doc = prefix / category / f"{key}.md"
            raw = prefix / category / f"{key}.json"
            value = read(out / raw)
            body = [f"{category.title()} · headless MCP", "", link("Native JSON", native_link(doc, raw)), ""]
            if key in gaps:
                body.extend(["Listed by the native vocabulary, but its reference lookup returns an error. No schema or description is inferred.", "", fence(value), ""])
            elif category == "tools":
                body.extend([text(value.get("description", "")), ""])
                for field in ("inputSchema", "outputSchema"):
                    if field in value:
                        body.extend(schema_markdown(value[field], "MCP " + field))
            else:
                body.extend([text(value[0].get("path", value[0].get("section", ""))), ""])
                schema = schema_for(value)
                if schema is not None:
                    if category == "commands":
                        body.extend([link("Schema-only JSON", native_link(doc, prefix / "schemas" / f"{key}.json")), ""])
                    body.extend(schema_markdown(schema, "Native command JSON Schema"))
                elif category == "commands":
                    body.extend(["Native command reference has no JSON Schema for this entry.", ""])
                # Upstream Markdown is retained, including its native examples, without duplicating them.
                native = "".join(page.get("text", "") for page in value)
                if value[0].get("example") and value[0]["example"] not in native:
                    body.extend(["## Upstream example (not replay-verified)", "", fence(str(value[0]["example"])), ""])
                body.extend(["## Native reference text", "", native, ""])
            write_page(content, doc, key, body, referenceBackend="mitcad", referenceVersion=version, referenceCategory=category, referenceKind="command")
            lines.append("- " + link(key, f"{category}/{key}.md") + (" — native lookup gap" if key in gaps else ""))
        lines.append("")
    write_page(content, relative, f"Mitcad {version}", lines, referenceBackend="mitcad", referenceVersion=version, referenceKind="catalog")
    return [{"name": category, "count": len(names)} for category, names in sorted(index.items())]


def generate_content(out):
    index = read(out / "index.json")
    content = out / "content"
    navigation = {}
    home = ["Versioned engineering reference for SolidCraft and Mitcad.", "", link("Machine index", "../index.json"), ""]
    for backend, versions in index.items():
        categories = {}
        releases = []
        history = build_history(out / backend, versions) if backend == "solidcraft" else {}
        for item in reversed(versions):
            version = item["version"]
            if item.get("native_reference"):
                categories[version] = mitcad_content(out, content, item)
            elif item.get("registry"):
                categories[version] = solidcraft_content(out, content, item, history)
            else:
                continue
            releases.append(version)
        navigation[backend] = {"versions": releases, "categories": categories}
        write_page(content, Path(backend) / "_index.md", title(backend),
                   release_overview(backend, versions, categories), referenceKind="overview")
        home.extend(["## " + link(title(backend), f"{backend}/_index.md"), "",
                     *release_overview(backend, versions, categories, prefix=f"{backend}/")])
    write_page(content, Path("_index.md"), "CAD reference", home, referenceKind="overview")
    data = out / "data"
    data.mkdir()
    (data / "reference_navigation.json").write_text(json.dumps(navigation, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    routes = {}
    for page in sorted(content.rglob("*.md")):
        front, _ = json.JSONDecoder().raw_decode(page.read_text(encoding="utf-8"))
        routes[page.relative_to(out).as_posix()] = front["url"].lstrip("/")
    (data / "reference_routes.json").write_text(json.dumps(routes, sort_keys=True) + "\n", encoding="utf-8")
    (out / "REFERENCE_FORMAT.json").write_text('{"content": "markdown", "version": 1}\n', encoding="utf-8")
