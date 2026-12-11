"""Project exact adjacent-version diffs into navigable Markdown.

No compatibility inference or data transformation. Large values are shown in
fenced JSON rather than expanding the catalog; missing is distinct from null.
"""
import json
from pathlib import Path

from .markdown import code, fence, link, table, text, write_page


def value_cell(value):
    if not value["present"]:
        return "**Not present**"
    return code(json.dumps(value["value"], ensure_ascii=False, sort_keys=True))


def change_rows(rows, old, new):
    """Keep long payloads out of table cells, with complete values below."""
    summary, details = [], []
    for index, (path, change) in enumerate(rows, 1):
        left, right = change["before"], change["after"]
        large = any(v["present"] and len(json.dumps(v["value"], ensure_ascii=False)) > 240 for v in (left, right))
        if large:
            summary.append((code(path), f"See value pair {index}", f"See value pair {index}"))
            details.extend([f"#### Value pair {index}: " + code(path), ""])
            for label, value in ((old, left), (new, right)):
                details.extend([f"**{label}**", "", fence(value["value"]) if value["present"] and not isinstance(value["value"], str) else
                                fence(json.dumps(value["value"], ensure_ascii=False)) if value["present"] else "Not present.", ""])
        else:
            summary.append((code(path), value_cell(left), value_cell(right)))
    return table(("Field or JSON Pointer", old, new), summary) + details


def detail_body(key, category, delta, old, new, typed, *, previous_published=True):
    lines = [f"**{category.title()}** · {old} → {new}", "",
             link("Back to version changes", "../changes.md"), ""]
    if category != "added":
        lines.extend([link("Previous command", f"../../{old}/commands/{key}.md") if previous_published
                      else f"Previous command: {old} (historical snapshot; not published as HTML).", ""])
    if category != "removed":
        lines.extend([link("Current command", f"../commands/{key}.md"), ""])
    if category != "changed":
        lines.extend(["## Native metadata", "", fence(delta), ""])
    elif typed:
        for field, info in sorted(delta.items()):
            lines.extend([f"## {field.title()}: {info['state']}", "",
                          *change_rows([(row["path"] or "(root)", row) for row in info["paths"]], old, new)])
    else:
        lines.extend(["## Registry fields", "", *change_rows(sorted(delta.items()), old, new)])
    return lines + ["Native metadata comparison only; runtime compatibility is not verified.", ""]


def comparison_pages(content, prefix, old, new, delta, *, typed, previous_published=True):
    """One compact index per release and one detail page per changed record."""
    kind = "schema" if typed else "registry"
    label = "Typed schema" if typed else "Registry"
    lines = [f"## {label} changes from {old}", "",
             f"{len(delta['added'])} added · {len(delta['removed'])} removed · "
             f"{len(delta['changed'])} changed · {delta['unchanged']} unchanged.", ""]
    for category in ("added", "removed", "changed"):
        records = delta[category]
        lines.extend([f"### {label}: {category} ({len(records)})", ""])
        if not records:
            lines.extend(["None.", ""])
            continue
        rows = []
        for key, record in sorted(records.items()):
            filename = f"{kind}-{key}.md"
            relative = prefix / "changes" / filename
            summary = "New native record" if category == "added" else "Removed native record"
            if category == "changed":
                summary = ", ".join(f"{field}: {info['state']} ({len(info['paths'])} paths)" for field, info in sorted(record.items())) if typed else ", ".join(sorted(record))
            rows.append((link(key, f"changes/{filename}"), text(summary)))
            write_page(content, relative, f"{key} — {label.lower()} changes",
                       detail_body(key, category, record, old, new, typed, previous_published=previous_published),
                       referenceBackend=prefix.parts[0], referenceVersion=new, referenceKind="change-detail")
        lines.extend(table(("Command", "Change summary"), rows))
    return lines
