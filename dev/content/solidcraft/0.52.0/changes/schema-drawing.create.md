{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "drawing.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-drawing.create.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/drawing.create.md)

[Current command](../commands/drawing.create.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/source/description ` | ` "Another design file to draw instead of this design, which may then be empty: a design\nfile's path, at most 4096 bytes." ` | ` "Another design file to draw instead of this design, which may then be empty: a design\nfile's path, at most 4096 bytes. A template with a parts list requires the current design." ` |

Native metadata comparison only; runtime compatibility is not verified.
