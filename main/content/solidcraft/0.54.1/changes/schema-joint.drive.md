{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "joint.drive — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-joint.drive.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/joint.drive.md)

[Current command](../commands/joint.drive.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "A value asked for beyond its joint's limits is held at the limit: one warning for each such\nvalue, saying how far past which limit it was. Left out when there is none.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
