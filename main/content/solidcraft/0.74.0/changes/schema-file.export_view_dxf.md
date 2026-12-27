{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "file.export_view_dxf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-file.export_view_dxf.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/file.export_view_dxf.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/tangent_edges ` | **Not present** | ` {"default": true, "description": "Whether to draw the edges where two faces run smoothly into each other, as a flat face into\na fillet. One that is also the outline is always drawn. Default: true.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
