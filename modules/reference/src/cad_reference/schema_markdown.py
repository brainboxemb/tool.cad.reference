"""Human-readable schema projection; exact native contracts remain authoritative."""
import json
import re
from .markdown import text, code, fence, native_fence, table


def type_text(schema):
    if not isinstance(schema, dict):
        return "any" if schema is True else "never" if schema is False else "not specified"
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if "const" in schema:
        return json.dumps(schema["const"], ensure_ascii=False)
    for key in ("anyOf", "oneOf", "allOf"):
        if key in schema:
            return (" & " if key == "allOf" else " | ").join(type_text(child) for child in schema[key])
    kind = schema.get("type")
    if kind == "array":
        return "array<" + type_text(schema.get("items", {})) + ">"
    if isinstance(kind, list):
        return " | ".join(kind)
    return kind or ("enum" if "enum" in schema else "not specified")


def local_references(schema, title):
    """Only direct local definition pointers get links; never infer shared types."""
    if not isinstance(schema, dict):
        return {}
    prefix = title.lower().replace(" ", "-") + "-type-"
    refs = {}
    seen = set()
    for keyword in ("$defs", "definitions"):
        for name in sorted(schema.get(keyword, {})):
            # Use ordinary Markdown heading slugs for GitHub and Goldmark.
            if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                continue
            anchor = prefix + name.lower()
            if anchor in seen:
                return {}  # ambiguous heading names: retain plain type names
            seen.add(anchor)
            pointer = "#/" + keyword + "/" + name.replace("~", "~0").replace("/", "~1")
            refs[pointer] = anchor
    return refs


def type_markdown(schema, refs):
    if isinstance(schema, dict):
        pointer = schema.get("$ref")
        if pointer in refs:
            return "[" + code(type_text(schema)) + "](#" + refs[pointer] + ")"
        for keyword in ("anyOf", "oneOf", "allOf"):
            if keyword in schema:
                separator = " & " if keyword == "allOf" else r" \| "
                return separator.join(type_markdown(child, refs) for child in schema[keyword])
        if schema.get("type") == "array" and isinstance(schema.get("items"), dict):
            return code("array") + " of (" + type_markdown(schema["items"], refs) + ")"
    return code(type_text(schema))


def constraint_notes(schema):
    if not isinstance(schema, dict):
        return []
    notes = []
    for key in ("default", "enum", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "minLength", "maxLength", "minItems", "maxItems", "format", "pattern"):
        if key in schema:
            notes.append(f"{key}: " + code(json.dumps(schema[key], ensure_ascii=False)))
    return notes


def description(schema):
    if not isinstance(schema, dict):
        return ""
    prose = text(schema.get("description", ""))
    notes = constraint_notes(schema)
    if not notes:
        return prose
    return (prose + (" " if prose.endswith((".", "!", "?")) else "; ") if prose else "") + "; ".join(notes)


def field_table(schema, refs=None):
    if not isinstance(schema, dict) or not isinstance(schema.get("properties"), dict):
        return []
    required = set(schema.get("required", []))
    rows = []
    for name, field in sorted(schema["properties"].items(), key=lambda row: (row[0] not in required, row[0])):
        prose = text(field.get("description", "")) if isinstance(field, dict) else ""
        rows.append((code(name), type_markdown(field, refs or {}), "Yes" if name in required else "No",
                     prose, "; ".join(constraint_notes(field))))
    return table(("Field", "Type", "Required here", "Description", "Constraints"), rows) if rows else []


def composed_field_tables(schema, refs=None):
    """Render object-only schema compositions with the normal field-table layout."""
    if not isinstance(schema, dict):
        return []
    for keyword in ("anyOf", "oneOf", "allOf"):
        variants = schema.get(keyword)
        if not isinstance(variants, list) or not variants:
            continue
        tables = [field_table(variant, refs or {}) for variant in variants]
        if not all(tables):
            return []
        lines = [
            "This schema is composed with " + code(keyword) + ". Each object variant is shown separately; "
            "the exact JSON Schema below remains authoritative.",
            "",
        ]
        for index, (variant, rows) in enumerate(zip(variants, tables), 1):
            lines.extend(["### " + keyword + " variant " + str(index), ""])
            if description(variant):
                lines.extend([description(variant), ""])
            lines.extend(rows)
            lines.append("")
        return lines
    return []


def children(schema):
    if not isinstance(schema, dict):
        return
    required = set(schema.get("required", []))
    for name, child in sorted(schema.get("properties", {}).items()):
        yield name, child, name in required
    items = schema.get("items")
    if isinstance(items, list):
        for i, child in enumerate(items, 1):
            yield f"Item {i}", child, False
    elif items is not None:
        yield "Array item", items, False
    for i, child in enumerate(schema.get("prefixItems", []), 1):
        yield f"Item {i}", child, False
    for keyword in ("anyOf", "oneOf", "allOf"):
        for i, child in enumerate(schema.get(keyword, []), 1):
            yield f"{keyword} {i}", child, False


def structure(schema, depth=0, refs=None):
    nodes = list(children(schema))
    if not nodes:
        return []
    prefix = "    " * depth
    if depth >= 4:
        return [prefix + "- Further nesting: see exact JSON Schema."]
    result = []
    for name, child, required in nodes:
        line = prefix + "- " + code(name) + " — " + type_markdown(child, refs or {})
        if required:
            line += " (required in this object)"
        if description(child):
            line += ": " + description(child)
        result.append(line)
        result.extend(structure(child, depth + 1, refs))
    return result


def schema_markdown(schema, title, *, native_source=None, native_pointer=()):
    lines = [f"## {title}", ""]
    if schema is None:
        return lines + ["Upstream returned null: no typed schema is published for this field.", ""]
    if isinstance(schema, dict):
        if schema.get("description"):
            lines.extend([text(schema["description"]), ""])
        refs = local_references(schema, title)
        fields = field_table(schema, refs)
        composed = composed_field_tables(schema, refs)
        if fields or composed:
            lines.extend(["Required refers to presence in the current object, not whether the value may be null. "
                          "Defaults are native schema declarations, not inferred runtime behavior.", ""])
        lines.extend(fields or composed or structure(schema, refs=refs))
        lines.append("")
        nested = [(name, structure(child, refs=refs)) for name, child in sorted(schema.get("properties", {}).items())]
        for name, rows in nested:
            if rows:
                lines.extend(["### Structure: " + code(name), "", *rows, ""])
        definitions = [(name, child) for keyword in ("$defs", "definitions") for name, child in sorted(schema.get(keyword, {}).items())]
        if definitions:
            lines.extend(["### Referenced types", ""])
            for name, child in definitions:
                lines.extend(["#### " + title + " type " + text(name), "", type_markdown(child, refs), "", description(child), ""])
                lines.extend(field_table(child, refs) or structure(child, refs=refs))
                lines.append("")
        if schema.get("examples"):
            lines.extend(["### Upstream examples (not replay-verified)", "", fence(schema["examples"]), ""])
    exact = native_fence(schema, native_source, native_pointer) if native_source is not None else fence(schema)
    lines.extend(["### Exact " + title, "", exact, "",
                  "Required flags describe the current object only. The exact JSON Schema remains authoritative.", ""])
    return lines
