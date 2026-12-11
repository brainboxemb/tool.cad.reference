{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "frame.end_plate.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-frame.end_plate.inspect.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/frame.end_plate.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/InspectEnd/description ` | ` "One end of the type: its number and the end plate's body (none while the end is skipped)." ` | ` "One end of the type: its number, the end plate's body (none while the end is skipped) and\nthe face plate's (none without one)." ` |
| ` /$defs/InspectEnd/properties/face_body ` | **Not present** | ` {"type": ["string", "null"]} ` |
| ` /$defs/InspectEnd/required ` | ` ["number", "body"] ` | ` ["number", "body", "face_body"] ` |

Native metadata comparison only; runtime compatibility is not verified.
