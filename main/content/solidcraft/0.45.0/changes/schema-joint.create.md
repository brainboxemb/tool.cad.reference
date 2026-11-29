{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-joint.create.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.create.md)

[Current command](../commands/joint.create.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/offset_x ` | **Not present** | ` {"$ref": "#/$defs/JointValue", "description": "The lateral offset along a's frame x, in mm or an expression evaluated once. Default: 0."} ` |
| ` /properties/offset_y ` | **Not present** | ` {"$ref": "#/$defs/JointValue", "description": "The lateral offset along a's frame y, in mm or an expression evaluated once. Default: 0."} ` |

Native metadata comparison only; runtime compatibility is not verified.
