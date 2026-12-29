"""Build native Markdown documents and small Hugo navigation data from prepared evidence."""
import json
import re
from pathlib import Path

from .history import build_history
from .release_overview import release_overview
from .changes_markdown import comparison_pages
from .markdown import fence, link, read, table, text, write_page
from .schema_markdown import schema_markdown
from .parameter_markdown import parameter_reference, schema_status
from cad_reference_mitcad.snapshot import schema_for


def title(backend):
    return {"solidcraft": "SolidCraft", "mitcad": "Mitcad"}.get(backend, backend)


def native_link(relative, file):
    # Source links work in the build branch. Hugo's link hook maps them to static URLs.
    import posixpath
    return posixpath.relpath(file.as_posix(), (Path("content") / relative.parent).as_posix())


def source_notes(backend):
    """Explain native discovery and its relationship to upstream documentation."""
    heading = ["## Where does this information come from?", ""]
    limits = [
        "CAD Reference is an independent, versioned view of native metadata. "
        "It keeps captured JSON and source provenance, generates readable Markdown, and compares captured releases. "
        "The original backend is the source of the API, not Forge or an AI-generated specification.",
        "",
        "The upstream online documentation may describe a newer release than this reference. "
        "Use the selected version's capture provenance and recorded upstream commit for reproducible work. "
        "Metadata and documentation do not establish that a geometry operation works.",
        "",
    ]
    if backend == "solidcraft":
        return heading + [
            "The command list and parameter summaries come directly from the released SolidCraft CLI. "
            "We run `solidcraft-cli commands` and capture the input/output JSON Schemas with `engine.describe` for each command. "
            "The native registry and typed contracts are independently re-read and compared for equality.",
            "",
            "**Find the information in SolidCraft itself:**",
            "",
            "- " + link("Official command reference", "https://docs.solidcraft.io/reference/commands.html") + " — generated command catalog and practical guides.",
            "- " + link("Command engine documentation", "https://docs.solidcraft.io/dev/commands.html") + " — registry and typed contracts.",
            "- " + link("Official source repository", "https://github.com/tangency-labs/solidcraft") + " — source and release history.",
            "",
            "**Read-only lookup example** (with the matching CLI installed):",
            "",
            fence("solidcraft-cli --version\nsolidcraft-cli commands", "sh"),
            "",
            "Save the following as `describe.json`:",
            "",
            fence({"commands": [{"command": "engine.describe", "params": {"command": "solid.box"}}]}),
            "",
            fence("solidcraft-cli run describe.json --param-check strict --results", "sh"),
            "",
            "A native null input/output schema means that no typed schema is exposed for that field. "
            "It is not a fabricated schema or a claim that the command is unsupported.",
            "",
        ] + limits
    if backend == "mitcad":
        return heading + [
            "The reference comes from the released Mitcad headless MCP server, not from scraping the website. "
            "We read the native command reference resource, enumerate tools and vocabulary, "
            "and request each command, query and feature via `model_reference`, following pagination. "
            "Two independent read-only sessions must return equal data.",
            "",
            "**Find the information in Mitcad itself:**",
            "",
            "- " + link("Official website", "https://mitcad.org/") + " — product and project entrypoint.",
            "- " + link("Official MCP documentation", "https://github.com/mitcad/Mitcad/blob/main/docs/mcp.md") + " — reference lookup and server usage.",
            "- " + link("Official source repository", "https://github.com/mitcad/Mitcad") + " — native model API documentation and releases.",
            "",
            "**Read-only lookup example** (start the matching CLI and connect an MCP client):",
            "",
            fence("mitcad-cli --version\nmitcad-cli mcp --workspace /tmp", "sh"),
            "",
            "Use the native resource `mitcad://reference/commands`, or call the MCP tool "
            "`model_reference` with these arguments:",
            "",
            fence({"command": "add_feature", "extended": True}),
            "",
            "For a feature definition, query the feature separately:",
            "",
            fence({"feature": "box", "extended": True}),
            "",
            "Model commands, queries, feature definitions and MCP transport tools are distinct. "
            "Native lookup errors are retained as gaps; a feature may have reference text and examples without a standalone schema. "
            "The scope is the headless server, not the GUI, and examples are not replay-verified.",
            "",
        ] + limits
    raise ValueError(f"Unknown reference backend: {backend}")


def upstream_source(backend, commit):
    """Link only an explicit full upstream SHA recorded in captured provenance."""
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        return []
    repo = {"solidcraft": "tangency-labs/solidcraft", "mitcad": "mitcad/Mitcad"}[backend]
    return [link("Recorded upstream source (" + commit[:8] + ")", f"https://github.com/{repo}/tree/{commit}"), ""]


def schema_history(rows, version, key, *, latest_only=False):
    result = []
    for row in reversed(rows):
        v = row["version"]
        label = v + (" (current)" if v == version else "")
        if not latest_only and row["present"] and v != version:
            label = link(label, f"../../{v}/commands/{key}.md")
        state = ", ".join(f"{field}: {value}" for field, value in row["schema"].items())
        result.append((label, text(row["registry"]), text(state or ("unchanged" if row["schema_compared"] else "not compared"))))
    return ["## Version history", "", *table(("Version", "Registry", "Typed schema"), result),
            "Metadata changes are not a compatibility guarantee.", ""]


def solidcraft_content(out, content, item, history, *, latest_only=False):
    version = item["version"]
    prefix = Path("solidcraft") / version
    base = out / prefix
    relative = prefix / "_index.md"
    ids = read(base / "index.json")
    groups = {}
    gaps = []
    source = base / "SOURCE.md"
    match = (re.search(r"^- Upstream commit: `([0-9a-f]{40})`$", source.read_text(encoding="utf-8"), re.MULTILINE)
             if source.is_file() else None)
    commit = match.group(1) if match else None
    for key in ids:
        record = read(base / "commands" / f"{key}.json")
        group = key.split(".", 1)[0]
        groups.setdefault(group, []).append(record)
        doc = prefix / "commands" / f"{key}.md"
        raw = prefix / "commands" / f"{key}.json"
        describe = prefix / "describe" / f"{key}.json"
        sources = [link("Registry JSON", native_link(doc, raw))]
        lines = []
        captured = None
        if (out / describe).is_file():
            matches = [row for row in read(out / describe) if row.get("id") == key]
            if len(matches) != 1:
                raise ValueError(f"Incorrect describe evidence: {key}")
            sources.append(link("Exact engine.describe JSON", native_link(doc, describe)))
            captured = matches[0]
        schema = captured.get("input") if captured is not None else None
        if not isinstance(schema, dict) or not schema.get("description"):
            lines.extend([text(record.get("label", key)), ""])
        statuses = tuple(schema_status(captured, field) for field in ("input", "output"))
        if any(status != "Available" for status in statuses):
            gaps.append((link(key, f"commands/{key}.md"), *statuses))
            lines.extend(["**Typed schema status:** Input — " + statuses[0]
                          + "; Output — " + statuses[1] + ".", "",
                          *upstream_source("solidcraft", commit)])
        for field in ("input", "output"):
            heading = f"{field.title()} JSON Schema"
            if captured is not None and field in captured:
                lines.extend(schema_markdown(captured[field], heading))
            else:
                reason = ("Typed schema not captured for this version and command."
                          if captured is None else "The captured response does not contain this schema field.")
                lines.extend(["## " + heading, "", reason, ""])
            if field == "input" and schema is None:
                lines.extend(parameter_reference(record.get("params")))
        lines[:0] = [" · ".join(sources), ""]
        lines.extend(["## Registry metadata", "", "Native parameter summary:", "", fence(str(record.get("params", "")), "text"), "", fence(record), "", *schema_history(history.get(key, []), version, key, latest_only=latest_only)])
        write_page(content, doc, key, lines, referenceBackend="solidcraft", referenceVersion=version, referenceCategory=group, referenceKind="command")
    lines = [f"{len(ids)} registered commands.", "", link("Full registry JSON", native_link(relative, prefix / "commands.json")), "",
             link("Source evidence", native_link(relative, prefix / "SOURCE.md")), ""]
    lines.extend(upstream_source("solidcraft", commit))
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
                                                  typed=field.startswith("schema"), previous_published=not latest_only)])
        write_page(content, prefix / "changes.md", f"SolidCraft {version} changes", changes, referenceBackend="solidcraft", referenceVersion=version, referenceKind="changes")
    lines.extend([f"## Schema gaps ({len(gaps)} commands)", "",
                  "Native null means the backend returned no typed schema. Field absent means the captured "
                  "response omitted the field; not captured means no describe record is available. "
                  "None of these states establishes whether a command works.", ""])
    if gaps:
        lines.extend(table(("Command", "Input schema", "Output schema"), gaps))
    else:
        lines.extend(["All registered commands have captured input and output schemas.", ""])
    lines.extend(["## Command registry", ""])
    for group, records in sorted(groups.items()):
        lines.extend(["### " + group, "", *table(("Command ID", "Label", "Parameter summary"), [
            (link(row["id"], f'commands/{row["id"]}.md'), text(row.get("label", "")), text(row.get("params", "")))
            for row in records])])
    write_page(content, relative, f"SolidCraft {version}", lines, referenceBackend="solidcraft", referenceVersion=version, referenceKind="catalog")
    return [{"name": group, "count": len(rows)} for group, rows in sorted(groups.items())]


def upstream_example_lines(example, native):
    """Render a separate native example only when the reference text lacks it."""
    if example is None or example == "":
        return []
    if isinstance(example, str):
        if example in native:
            return []
    else:
        # Newer Mitcad records expose JSON objects instead of example strings.
        # Compare parsed JSON code blocks so formatting and key order do not
        # cause an identical structured example to be printed twice.
        for block in re.findall(r"^\x60{3}json[ \t]*\n(.*?)^\x60{3}[ \t]*$", native, re.MULTILINE | re.DOTALL):
            try:
                existing = json.loads(block)
            except json.JSONDecodeError:
                continue
            if type(existing) is type(example) and existing == example:
                return []
    return ["## Upstream example (not replay-verified)", "", fence(example), ""]


def mitcad_content(out, content, item, *, latest_only=False):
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
    lines.extend(upstream_source("mitcad", manifest.get("upstream_commit")))
    if "native_compared_to" in item:
        old = item["native_compared_to"]
        lines.extend([f"**Native changes from {old}**", "",
                      link("Exact native JSON diff", native_link(relative, prefix / f"native-changes-from-{old}.json")), "",
                      *table(("Category", "Added", "Removed", "Changed"), [
                          (text(kind), str(delta["added"]), str(delta["removed"]), str(delta["changed"]))
                          for kind, delta in sorted(item["native_changes"].items())
                      ])])
        if latest_only:
            diff_name = f"native-changes-from-{old}.json"
            delta = read(base / diff_name)
            change_lines = [f"Native metadata changes: {old} → {version}.", "",
                            "Includes documentation changes; runtime compatibility is not verified.", "",
                            link("Exact native JSON diff", native_link(prefix / "changes.md", prefix / diff_name)), ""]
            for kind, changes in sorted(delta.items()):
                change_lines.extend(["## " + kind.title(), ""])
                for state in ("added", "removed", "changed"):
                    keys = sorted(changes[state])
                    change_lines.extend([f"### {kind.title()}: {state} ({len(keys)})", ""])
                    change_lines.extend(["- " + (link(key, f"{kind}/{key}.md")
                                                 if state != "removed" else text(key))
                                         for key in keys] or ["None."])
                    change_lines.append("")
            write_page(content, prefix / "changes.md", f"Mitcad {version} changes", change_lines,
                       referenceBackend="mitcad", referenceVersion=version, referenceKind="changes")
            lines.extend([link("Version changes", "changes.md"), ""])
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
                body.extend(upstream_example_lines(value[0].get("example"), native))
                body.extend(["## Native reference text", "", native, ""])
            write_page(content, doc, key, body, referenceBackend="mitcad", referenceVersion=version, referenceCategory=category, referenceKind="command")
            lines.append("- " + link(key, f"{category}/{key}.md") + (" — native lookup gap" if key in gaps else ""))
        lines.append("")
    write_page(content, relative, f"Mitcad {version}", lines, referenceBackend="mitcad", referenceVersion=version, referenceKind="catalog")
    return [{"name": category, "count": len(names)} for category, names in sorted(index.items())]


def research_pages(source, out, content, backend, releases, *, latest_only=False):
    """Publish version-prefixed research notes using the existing Markdown renderer."""
    links = []
    for path in sorted((source / backend / "research").glob("*.md")):
        match = re.fullmatch(r"([0-9]+\.[0-9]+\.[0-9]+)-[a-z0-9-]+\.md", path.name)
        if not match:
            continue
        version = match.group(1)
        if version not in releases:
            if latest_only:
                continue
            raise ValueError(f"Research version has no reference catalog: {path}")
        heading, _, body = path.read_text(encoding="utf-8").partition("\n")
        if not heading.startswith("# "):
            raise ValueError(f"Research note needs a title: {path}")
        relative = Path(backend) / "research" / path.name

        def evidence_link(match):
            target = Path(backend) / match.group(1)
            if ".." in target.parts or not (out / target).is_file():
                raise ValueError(f"Missing or invalid research evidence: {target}")
            return "](" + native_link(relative, target) + ")"

        # Rebase source-relative version links; keep all prose and other links.
        body = re.sub(r"\]\(\.\./versions/([a-zA-Z0-9_./-]+)\)", evidence_link, body)
        write_page(content, relative, heading[2:], body.splitlines(),
                   referenceBackend=backend, referenceVersion=version, referenceKind="research")
        links.append("- " + link(heading[2:], "research/" + path.name))
    if not links:
        return []
    return ["## Engineering reference", "",
            "Version-scoped research notes. Read each note's scope and limitations; "
            "native API declarations are not runtime verification.", "", *links, ""]


def generate_content(out, source, *, latest_only=False):
    index = read(out / "index.json")
    content = out / "content"
    navigation = {}
    home = ["Versioned engineering reference for SolidCraft and Mitcad.", "", link("Machine index", "../index.json"), ""]
    if latest_only:
        home.extend(["Only the latest captured reference per backend is published, with changes from the preceding capture. Historical snapshots remain in the source repository.", "",
                     link("Historical source snapshots", "https://github.com/brainboxemb/tool.cad.reference/tree/main/reference"), ""])
    for backend, versions in index.items():
        categories = {}
        releases = []
        history = build_history(out / backend, versions) if backend == "solidcraft" else {}
        selected = versions
        if latest_only:
            selected = [next(item for item in reversed(versions)
                             if item.get("registry") or item.get("native_reference"))]
        for item in reversed(selected):
            version = item["version"]
            if item.get("native_reference"):
                categories[version] = mitcad_content(out, content, item, latest_only=latest_only)
            elif item.get("registry"):
                categories[version] = solidcraft_content(out, content, item, history, latest_only=latest_only)
            else:
                continue
            releases.append(version)
        navigation[backend] = {"versions": releases, "categories": categories}
        write_page(content, Path(backend) / "_index.md", title(backend),
                   release_overview(backend, selected, categories, latest_only=latest_only) + research_pages(source, out, content, backend, releases, latest_only=latest_only)
                   + source_notes(backend), referenceKind="overview")
        home.extend(["## " + link(title(backend), f"{backend}/_index.md"), "",
                     *release_overview(backend, selected, categories, prefix=f"{backend}/", latest_only=latest_only)])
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
