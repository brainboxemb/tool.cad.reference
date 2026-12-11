{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.offset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.offset.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.offset.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/construction ` | **Not present** | ` {"default": null, "description": "Make the offset curves construction geometry, which is not part of a profile. Default:\nfalse.", "type": ["boolean", "null"]} ` |
| ` /properties/param ` | **Not present** | `` {"default": null, "description": "The name of the parameter that holds `distance` and drives the offset. Default: a\ngenerated name.", "type": ["string", "null"]} `` |
| ` /properties/param2 ` | **Not present** | `` {"default": null, "description": "The name of the parameter that holds `distance2`, which it needs. Default: a generated\nname.", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
