{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.set.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.set.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/line_weights ` | See value pair 1 | See value pair 1 |
| ` /properties/show_units ` | **Not present** | `` {"description": "Whether a dimension writes the unit after its length, as `80 mm`.", "type": "boolean"} `` |

#### Value pair 1: ` /properties/line_weights `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Line weights by layer (`visible`, `hidden`, `tangent`, `centre`, `dimension`,\n`section_line`, `hatching`, `section_outline`, `sketch`): each a width in millimetres from 0.05 to 2.11, or text\nwith `mm`, `in` or `\"`; `null` for a layer follows the line group."
}
```

Native metadata comparison only; runtime compatibility is not verified.
