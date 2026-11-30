{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "appearance.assign — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-appearance.assign.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/appearance.assign.md)

[Current command](../commands/appearance.assign.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/FaceSpots/description ` | ` "Points in mm, one on each face: [x, y, z], or {\"point\": [x, y, z], \"body\": name} to say which body." ` | ` "One entry per face: a point on it in mm, [x, y, z] or {\"point\": [x, y, z], \"body\": name} to say which body, or its name from model.faces." ` |
| ` /$defs/FaceSpots/items/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"properties": {"body": {"type": "string"}, "point": {"$ref": "#/$defs/Point3"}}, "required": ["point"], "type": "object"}] ` | ` [{"$ref": "#/$defs/Point3"}, {"properties": {"body": {"type": "string"}, "point": {"$ref": "#/$defs/Point3"}}, "required": ["point"], "type": "object"}, {"maxLength": 512, "minLength": 1, "type": "string"}] ` |
| ` /properties/faces/description ` | ` "Faces, by a point on each, at most 10000." ` | `` "Faces, by a point on each or by name (as `model.faces` lists it), at most 10000." `` |

Native metadata comparison only; runtime compatibility is not verified.
