{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "view.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-view.list.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/view.list.md)

[Current command](../commands/view.list.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ViewEntry/properties/roll ` | **Not present** | ` {"description": "Rotation about the view direction in radians.", "format": "double", "type": "number"} ` |
| ` /$defs/ViewEntry/properties/up ` | **Not present** | ` {"description": "World axis pointing up, serialized as \"z\" or \"y\".", "type": "string"} ` |
| ` /$defs/ViewEntry/required ` | ` ["name", "target", "yaw", "pitch", "distance", "fov"] ` | ` ["name", "target", "yaw", "pitch", "distance", "fov", "roll", "up"] ` |

Native metadata comparison only; runtime compatibility is not verified.
