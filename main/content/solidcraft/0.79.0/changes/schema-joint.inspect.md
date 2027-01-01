{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/InspectedJoint/properties/reverse ` | **Not present** | ` {"description": "Whether larger values of a revolute joint turn b clockwise about a's z. Left out when not.", "type": "boolean"} ` |
| ` /$defs/Snap/properties/past_chamfer ` | **Not present** | ` {"default": false, "description": "Reach the flat end over widening internal cones from the cylindrical wall.", "type": "boolean"} ` |
| ` /$defs/Snap/properties/slot_faces ` | **Not present** | ` {"description": "With point, follow the middle of one straight slot. Name the face around the opening, then both round walls.", "items": {"maxLength": 16384, "minLength": 1, "type": "string"}, "maxItems": 3, "minItems": 3, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
