{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.rectangle.rounded — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.rectangle.rounded.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.rectangle.rounded.md)

[Current command](../commands/sketch.rectangle.rounded.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/equal ` | **Not present** | ` {"default": null, "description": "Make the initial rectangle square and keep adjacent sides equal. Default: false.\nThe larger pointer extent sets the square size, retaining its quadrant.", "type": ["boolean", "null"]} ` |
| ` /properties/p1/description ` | `` "The opposite corner. It must differ from `p0` in both x and y." `` | `` "The opposite corner. It must differ from `p0` in both x and y, or in at least one\ncoordinate when `equal` is true." `` |

Native metadata comparison only; runtime compatibility is not verified.
