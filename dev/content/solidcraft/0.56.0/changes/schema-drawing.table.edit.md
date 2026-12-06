{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.table.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.table.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.table.edit.md)

[Current command](../commands/drawing.table.edit.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ListSet/properties/press_in_hardware ` | **Not present** | ` {"description": "A row for each kind of press-in hardware in the parts listed, with how many (default true on a new list; a list saved\nwithout it has none).", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
