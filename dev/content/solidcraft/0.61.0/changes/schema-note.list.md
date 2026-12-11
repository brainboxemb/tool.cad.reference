{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "note.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-note.list.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/note.list.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/NoteItem/properties/component ` | **Not present** | ` {"description": "The component it belongs to (0 = the root).", "format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/NoteItem/properties/plane ` | **Not present** | ` {"description": "The annotation plane it lies on, when it has one.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/NoteItem/required ` | ` ["id", "anchor", "text", "hidden"] ` | ` ["id", "anchor", "text", "hidden", "component"] ` |

Native metadata comparison only; runtime compatibility is not verified.
