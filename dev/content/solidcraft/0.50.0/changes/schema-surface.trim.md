{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.trim.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/surface.trim.md)

[Current command](../commands/surface.trim.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/tool/description ` | ` "A face to cut with, its surface extended." ` | `` "The whole bounded cutting sheet (`body`), or one extended face (`body` and `point`)." `` |
| ` /properties/tool/required ` | ` ["body", "point"] ` | ` ["body"] ` |

Native metadata comparison only; runtime compatibility is not verified.
