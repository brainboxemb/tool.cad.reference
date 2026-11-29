{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "file.export_urdf — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-file.export_urdf.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/file.export_urdf.md)

[Current command](../commands/file.export_urdf.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/images ` | **Not present** | `` {"default": null, "description": "Also write each picture shown on the model (Canvas or Decal) as a textured COLLADA quad\nand its image, in one more `<visual>` of its part's link. Default: false.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
