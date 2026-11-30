{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "doc.open — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-doc.open.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/doc.open.md)

[Current command](../commands/doc.open.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/holes ` | **Not present** | ` {"description": "For a KiCad board only (ignored for other files): which drilled holes come in. Default:\nmounting.", "enum": ["none", "mounting", "pads", "all"], "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
