{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-joint.origin.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/joint.origin.md)

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/export_frame ` | **Not present** | ` {"description": "Robot exports write the origin as a frame of its own: an empty link on a fixed joint.\nDefault false.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
