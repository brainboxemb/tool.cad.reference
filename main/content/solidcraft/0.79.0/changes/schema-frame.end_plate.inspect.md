{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "frame.end_plate.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-frame.end_plate.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/InspectEnd/properties/turn ` | **Not present** | ` {"description": "How far its plates are turned, in degrees (0: not).", "format": "double", "type": "number"} ` |
| ` /$defs/InspectEnd/required ` | ` ["number", "body", "face_body"] ` | ` ["number", "body", "face_body", "turn"] ` |

Native metadata comparison only; runtime compatibility is not verified.
