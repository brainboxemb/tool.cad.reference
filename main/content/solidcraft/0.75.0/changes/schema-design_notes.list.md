{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "design_notes.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-design_notes.list.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/design_notes.list.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/DesignNoteEntry/description ` | ` "One Assistant turn that changed the design." ` | ` "One Assistant turn that changed the design, or a note written by hand." ` |
| ` /$defs/DesignNoteEntry/properties/about ` | **Not present** | ` {"description": "Features the note is about without having changed them, by id.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |
| ` /$defs/DesignNoteEntry/properties/agent/description ` | ` "The agent's name; empty when it gave none." ` | ` "The agent's name; empty when it gave none, and for a note written by hand." ` |
| ` /$defs/DesignNoteEntry/required ` | ` ["id", "at", "agent", "request", "text", "added", "edited", "deleted", "parameters"] ` | ` ["id", "at", "agent", "request", "text", "added", "edited", "deleted", "about", "parameters"] ` |

Native metadata comparison only; runtime compatibility is not verified.
