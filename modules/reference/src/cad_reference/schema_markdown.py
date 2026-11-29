"""Human-readable schema projection; exact native contracts remain authoritative."""
import json
from .markdown import text, code, fence, table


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


def description(schema):
    if not isinstance(schema, dict):
        return ""
    notes = []
    if schema.get("description"):
        notes.append(text(schema["description"]))
    for key in ("default", "enum", "minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "minLength", "maxLength", "minItems", "maxItems", "format", "pattern"):
        if key in schema:
            notes.append(f"{key}: " + code(json.dumps(schema[key], ensure_ascii=False)))
    return "; ".join(notes)


def field_table(schema):
    if not isinstance(schema, dict) or not isinstance(schema.get("properties"), dict):
        return []
    required = set(schema.get("required", []))
    rows = [(code(name), code(type_text(field)), "Yes" if name in required else "No", description(field))
            for name, field in sorted(schema["properties"].items(), key=lambda row: (row[0] not in required, row[0]))]
    return table(("Field", "Type", "Required here", "Description / constraints"), rows) if rows else []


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


def structure(schema, depth=0):
    nodes = list(children(schema))
    if not nodes:
        return []
    prefix = "    " * depth
    if depth >= 4:
        return [prefix + "- Further nesting: see exact JSON Schema."]
    result = []
    for name, child, required in nodes:
        line = prefix + "- " + code(name) + " — " + code(type_text(child))
        if required:
            line += " (required in this object)"
        if description(child):
            line += ": " + description(child)
        result.append(line)
        result.extend(structure(child, depth + 1))
    return result


def schema_markdown(schema, title):
    lines = [f"## {title}", ""]
    if schema is None:
        return lines + ["Upstream returned null: no typed schema is published for this field.", ""]
    if isinstance(schema, dict):
        if schema.get("description"):
            lines.extend([text(schema["description"]), ""])
        fields = field_table(schema)
        lines.extend(fields or structure(schema))
        lines.append("")
        nested = [(name, structure(child)) for name, child in sorted(schema.get("properties", {}).items())]
        for name, rows in nested:
            if rows:
                lines.extend(["### Structure: " + code(name), "", *rows, ""])
        definitions = schema.get("$defs", schema.get("definitions", {}))
        if definitions:
            lines.extend(["### Referenced types", ""])
            for name, child in sorted(definitions.items()):
                lines.extend(["#### " + code(name), "", code(type_text(child)), "", description(child), ""])
                lines.extend(field_table(child) or structure(child))
                lines.append("")
        if schema.get("examples"):
            lines.extend(["### Upstream examples (not replay-verified)", "", fence(schema["examples"]), ""])
    lines.extend(["### Exact " + title, "", fence(schema), "",
                  "Required flags describe the current object only. The exact JSON Schema remains authoritative.", ""])
    return lines
