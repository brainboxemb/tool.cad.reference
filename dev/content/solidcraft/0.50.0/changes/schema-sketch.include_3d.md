{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.include_3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.include_3d.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sketch.include_3d.md)

[Current command](../commands/sketch.include_3d.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/strict_occurrence_references ` | **Not present** | ` {"default": false, "description": "Require a path for repeated sketch sources and refuse another placement of the receiving\ncomponent or a part inside it. Default: false, keep main's ordinary link for these inputs.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
