{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "joint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-joint.edit.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/joint.edit.md)

[Current command](../commands/joint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/name/description ` | ` "The joint's new name." ` | ` "The joint's new name, at most 128 characters once surrounding spaces are cut (the joint's\nown name is taken whatever its length). Blank text changes nothing." ` |
| ` /properties/offset_x ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The lateral offset along a's frame x, in mm or a length expression evaluated once."} ` |
| ` /properties/offset_y ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "The lateral offset along a's frame y, in mm or a length expression evaluated once."} ` |

Native metadata comparison only; runtime compatibility is not verified.
