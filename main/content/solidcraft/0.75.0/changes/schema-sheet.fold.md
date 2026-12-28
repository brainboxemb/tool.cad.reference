{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sheet.fold — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-sheet.fold.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.fold.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | ` "The sheet metal body. Default: the sheet with an edge nearest the line's middle." ` | `` "The sheet metal body. Default: the sheet with a flat face the line lies on; of several, the\none `fixed` is on, else the one that alone holds more than half of the line. Needed where\nthat leaves two." `` |

Native metadata comparison only; runtime compatibility is not verified.
