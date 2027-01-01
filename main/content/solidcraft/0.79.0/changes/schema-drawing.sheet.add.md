{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.sheet.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.sheet.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.add.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/line_weights ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/line_weights `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "Its own line weights by layer (`visible`, `hidden`, `tangent`, `centre`, `dimension`,\n`section_line`, `hatching`, `section_outline`, `sketch`), over the drawing's: each a width in millimetres from\n0.05 to 2.11, text with `mm`, `in` or `\"`, or `null` to follow the drawing's; `null` for all."
}
```

Native metadata comparison only; runtime compatibility is not verified.
