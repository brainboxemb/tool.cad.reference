{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sheet.flange — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-sheet.flange.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.flange.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | ` "Edge: the sheet metal body. Default: the sheet with an edge nearest the first point." ` | ` "Edge: the sheet metal body. Default: the active component's sheet with an edge nearest the\nfirst point, else one of a component inside it. Needed where two are as near." ` |

Native metadata comparison only; runtime compatibility is not verified.
