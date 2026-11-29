"""Readable, deliberately non-authoritative projections of native JSON Schema."""
from html import escape
import json


def code(value):
    return "<code>" + escape(str(value)) + "</code>"


def json_text(value):
    return escape(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True))


def type_text(schema):
    if not isinstance(schema, dict):
        return "any" if schema is True else "never" if schema is False else "not specified"
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if "const" in schema:
        return json.dumps(schema["const"], ensure_ascii=False)
    for key in ("anyOf", "oneOf", "allOf"):
        if key in schema:
            separator = " & " if key == "allOf" else " | "
            return separator.join(type_text(child) for child in schema[key])
    kind = schema.get("type")
    if kind == "array":
        return "array<" + type_text(schema.get("items", {})) + ">"
    if isinstance(kind, list):
        return " | ".join(kind)
    if kind:
        return kind
    if "enum" in schema:
        return "enum"
    return "not specified"


def nested_fields(schema, depth=0):
    """Bounded view of explicit object, array and combinator nodes; never dereference cycles."""
    if not isinstance(schema, dict):
        return ""
    complex_node = any(k in schema for k in ("properties", "items", "prefixItems", "anyOf", "oneOf", "allOf"))
    if not complex_node:
        return ""
    if depth >= 4:
        return '<p class="schema-note">Further nesting is available in the exact JSON Schema.</p>'
    parts = ['<ul class="schema-tree">']
    required = set(schema.get("required", []))

    def item(label, child, flag=""):
        data = child if isinstance(child, dict) else {}
        description = escape(str(data.get("description", ""))).replace("\n", "<br>")
        notes = []
        if "default" in data:
            notes.append("Default: " + code(json.dumps(data["default"], ensure_ascii=False)))
        if "enum" in data:
            notes.append("Values: " + ", ".join(code(json.dumps(v, ensure_ascii=False)) for v in data["enum"]))
        parts.append(f'<li>{code(label)} <span class="nested-type">{code(type_text(child))}</span> {flag}')
        if description:
            parts.append(f'<div class="nested-description">{description}</div>')
        if notes:
            parts.append('<div class="field-notes">' + "<br>".join(notes) + "</div>")
        parts.append(nested_fields(child, depth + 1))
        parts.append("</li>")

    for name, child in sorted(schema.get("properties", {}).items(), key=lambda row: (row[0] not in required, row[0])):
        flag = '<span class="nested-required">Required in this object</span>' if name in required else ""
        item(name, child, flag)
    if "items" in schema:
        children = schema["items"]
        if isinstance(children, list):
            for i, child in enumerate(children, 1):
                item(f"Item {i}", child)
        else:
            item("Array item", children)
    for i, child in enumerate(schema.get("prefixItems", []), 1):
        item(f"Item {i}", child)
    for keyword in ("anyOf", "oneOf", "allOf"):
        for i, child in enumerate(schema.get(keyword, []), 1):
            item(f"{keyword} {i}", child)
    parts.append("</ul>")
    return "".join(parts)


def property_table(schema):
    if not isinstance(schema, dict) or not isinstance(schema.get("properties"), dict):
        return ""
    required = set(schema.get("required", []))
    parts = ['<div class="table-scroll"><table class="field-table"><thead><tr><th>Field</th><th>Type</th><th>Description / constraints</th></tr></thead><tbody>']
    for name, field in sorted(schema["properties"].items(), key=lambda item: (item[0] not in required, item[0])):
        data = field if isinstance(field, dict) else {}
        description = escape(str(data.get("description", ""))).replace("\n", "<br>")
        notes = []
        if "default" in data:
            notes.append("Default: " + code(json.dumps(data["default"], ensure_ascii=False)))
        if "enum" in data:
            notes.append("Values: " + ", ".join(code(json.dumps(v, ensure_ascii=False)) for v in data["enum"]))
        for key in ("minimum", "maximum", "minLength", "maxLength", "minItems", "maxItems", "format"):
            if key in data:
                notes.append(escape(key) + ": " + code(data[key]))
        badge = '<span class="required-badge">Required</span>' if name in required else '<span class="optional-badge">Not required here</span>'
        # Conditional obligations and unprojected keywords remain in the exact schema.
        parts.append(f'<tr><td>{code(name)}<br>{badge}</td><td>{code(type_text(field))}</td><td>{description}')
        if notes:
            parts.append('<div class="field-notes">' + "<br>".join(notes) + "</div>")
        nested = nested_fields(field)
        if nested:
            parts.append('<details class="nested-schema"><summary>Structure</summary>' + nested + "</details>")
        parts.append("</td></tr>")
    parts.append("</tbody></table></div>")
    return "".join(parts)


def schema_section(schema, title, *, anchor=None, show_description=True):
    anchor = anchor or title.lower().replace(" ", "-")
    parts = [f'<section class="api-section" id="{escape(anchor)}"><h2>{escape(title)}</h2>']
    if schema is None:
        return "".join(parts) + "<p>Upstream returned null: no typed schema is published for this field.</p></section>"
    if isinstance(schema, dict):
        if show_description and schema.get("description"):
            parts.append("<p>" + escape(schema["description"]).replace("\n", "<br>") + "</p>")
        table = property_table(schema)
        parts.append(table or nested_fields(schema))
        defs = schema.get("$defs", schema.get("definitions", {}))
        if defs:
            parts.append('<details class="api-disclosure"><summary>Referenced types (' + str(len(defs)) + ')</summary>')
            for name, definition in sorted(defs.items()):
                parts.append(f'<h3>{code(name)}</h3><p>{code(type_text(definition))}</p>')
                if isinstance(definition, dict):
                    parts.append("<p>" + escape(str(definition.get("description", ""))) + "</p>")
                    if "enum" in definition:
                        parts.append("<p>" + ", ".join(code(json.dumps(v, ensure_ascii=False)) for v in definition["enum"]) + "</p>")
                    parts.append(property_table(definition) or nested_fields(definition))
            parts.append("</details>")
        if schema.get("examples"):
            parts.append('<h3>Upstream examples</h3><p><small>Native documentation examples, not replay-verified.</small></p>')
            parts.append("<pre>" + json_text(schema["examples"]) + "</pre>")
    parts.append('<details class="api-disclosure raw-schema"><summary>Exact ' + escape(title) + ' (JSON)</summary><pre>' + json_text(schema) + "</pre></details>")
    parts.append("<p class=\"schema-note\"><small>Field tables are a navigation aid. Required flags refer only to the current object and do not describe conditional requirements; the exact JSON Schema remains authoritative.</small></p></section>")
    return "".join(parts)
