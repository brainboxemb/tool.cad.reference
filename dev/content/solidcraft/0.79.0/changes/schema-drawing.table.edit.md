{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.table.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.table.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.table.edit.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/TableSet/properties/padding_horizontal_mm ` | **Not present** | ` {"description": "From a cell's text to the lines at its left and right: 0 to 100, 1 when the record gives none.", "format": "double", "type": "number"} ` |
| ` /$defs/TableSet/properties/padding_vertical_mm ` | **Not present** | ` {"description": "From a cell's text to the lines above and below it: 0 to 100, 1 when the record gives none. A row\nits height leaves less for grows.", "format": "double", "type": "number"} ` |

Native metadata comparison only; runtime compatibility is not verified.
