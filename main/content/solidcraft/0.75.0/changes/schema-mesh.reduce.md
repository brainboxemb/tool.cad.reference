{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "mesh.reduce — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-mesh.reduce.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/mesh.reduce.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/replace_source ` | **Not present** | ` {"default": null, "description": "The reduced mesh takes the source body's place and name, the source left in the timeline only.\nDefault: false, a separate copy beside the source.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
