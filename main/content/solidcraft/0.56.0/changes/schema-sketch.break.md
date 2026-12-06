{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.break — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.break.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.break.md)

[Current command](../commands/sketch.break.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/at/description ` | `` "A point on the piece to split out, in mm. Each side ends at the nearest crossing\nor point constrained onto the curve. Used when `points` is not given." `` | `` "A point on the piece to split out, in mm. Each side ends at the nearest crossing\nor point constrained onto the curve. A drawn 3D line or arc splits at its point over\nthis place instead. Used when `points` is not given." `` |

Native metadata comparison only; runtime compatibility is not verified.
