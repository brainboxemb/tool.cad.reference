"""Compact release summaries derived from the generated index and catalog counts."""
from .markdown import link, table, text


def comparison_label(changes):
    return f"+{changes['added']} / −{changes['removed']} / {changes['changed']} changed"


def solidcraft_comparison(item, prefix, *, typed, baseline):
    field = "schema_compared_to" if typed else "compared_to"
    counts = "schema_changes" if typed else "changes"
    if field not in item:
        return "Baseline" if baseline else "Not compared"
    return link(f"{item[field]}: {comparison_label(item[counts])}",
                f"{prefix}{item['version']}/changes.md")


def release_overview(backend, versions, categories, *, prefix="", latest_only=False):
    """Build the same compact overview for home and backend-relative routes."""
    rows = []
    first = next((item["version"] for item in versions
                  if item.get("registry") or item.get("native_reference")), None)
    if backend == "solidcraft":
        headers = ("Version", "Commands", "Schemas (in / out)", "Registry changes from", "Typed changes from")
        for item in reversed(versions):
            version = item["version"]
            if not item.get("registry"):
                rows.append((text(version), "Historical evidence only", "—", "—", "—"))
                continue
            coverage = item.get("describe")
            rows.append((
                link(version, f"{prefix}{version}/_index.md"),
                str(sum(group["count"] for group in categories[version])),
                f"{coverage['input_schema_count']} / {coverage['output_schema_count']}" if coverage else "Not captured",
                solidcraft_comparison(item, prefix, typed=False, baseline=version == first),
                solidcraft_comparison(item, prefix, typed=True, baseline=version == first),
            ))
        note = "Changes compare captured native metadata, not verified compatibility. Baseline means no earlier captured release."
    elif backend == "mitcad":
        headers = ("Version", "Commands / schemas", "Queries", "Features", "MCP tools", "Native changes")
        for item in reversed(versions):
            version = item["version"]
            if not item.get("native_reference"):
                rows.append((text(version), "Historical evidence only", "—", "—", "—", "—"))
                continue
            manifest = item["source"]
            counts = {group["name"]: group["count"] for group in categories[version]}
            old = item.get("native_compared_to")
            # Link to the catalog, which exposes the existing exact native diff and category totals.
            if old:
                totals = {key: sum(delta[key] for delta in item["native_changes"].values())
                          for key in ("added", "removed", "changed")}
                comparison = link(f"{old}: {comparison_label(totals)}", f"{prefix}{version}/" + ("changes.md" if latest_only else "_index.md"))
            else:
                comparison = "Baseline" if version == first else "Not compared"
            rows.append((
                link(version, f"{prefix}{version}/_index.md"),
                f"{counts['commands']} / {manifest['command_schema_count']}",
                str(counts["queries"]), str(counts["features"]), str(counts["tools"]), comparison,
            ))
        note = "Native headless MCP coverage; changes count commands, queries, features and MCP tools together, including documentation changes. Baseline means no earlier captured release."
    else:
        raise ValueError(f"Unknown reference backend: {backend}")
    return [*table(headers, rows), note, ""]
