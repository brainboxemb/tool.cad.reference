{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.rectangle.three_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.rectangle.three_point.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.rectangle.three_point.md)

[Current command](../commands/sketch.rectangle.three_point.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/equal ` | **Not present** | `` {"default": null, "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe first edge keeps its length and direction; `p2` chooses the side of that edge.", "type": ["boolean", "null"]} `` |
| ` /properties/p2/description ` | ` "A point on the opposite edge: its distance from the first edge is the rectangle's width.\nNot on the first edge's line." ` | `` "A point on the opposite edge: its distance from the first edge is the rectangle's width.\nNot on the first edge's line, unless `equal` is true (then a point on the line selects\nthe left side, looking from `p0` to `p1`)." `` |

Native metadata comparison only; runtime compatibility is not verified.
