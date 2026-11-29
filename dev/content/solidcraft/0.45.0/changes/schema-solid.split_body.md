{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.split_body.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.split_body.md)

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/tool_plane ` | **Not present** | `` {"default": null, "description": "With `tool`: use only the face's infinite plane, which follows the face. The face must\nremain planar. Default: false, use its extended surface and its sheet.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
