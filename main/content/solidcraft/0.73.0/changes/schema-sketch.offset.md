{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.offset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.offset.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.offset.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/free_ends ` | **Not present** | ` {"default": null, "description": "Let both ends of an open offset of lines and arcs slide along the offset\nwithout changing its distance. Default: false.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
