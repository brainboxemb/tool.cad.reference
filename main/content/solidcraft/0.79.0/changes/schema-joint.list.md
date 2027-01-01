{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.list.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.list.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/ListedJoint/properties/reverse ` | **Not present** | ` {"description": "Whether larger values of a revolute joint turn b clockwise about a's z. Left out when not.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
