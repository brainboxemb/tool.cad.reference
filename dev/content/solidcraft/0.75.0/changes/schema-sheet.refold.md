{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "sheet.refold — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-sheet.refold.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/sheet.refold.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/body/description ` | ` "The sheet metal body. Default: the last folded sheet (unfold) or the last unfolded one\n(refold)." ` | `` "The sheet metal body. Default: the one sheet with a flat panel at `fixed`, else the only one\nthat isn't flat yet (unfold), or that is (refold). Needed where more than one fits." `` |

Native metadata comparison only; runtime compatibility is not verified.
