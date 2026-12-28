{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "mesh.convert — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-mesh.convert.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/mesh.convert.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/replace_source ` | **Not present** | `` {"default": null, "description": "The solid takes the mesh body's place and name. False keeps the mesh and adds the solid\nbeside it, as `<mesh> Solid`. Default: true.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
