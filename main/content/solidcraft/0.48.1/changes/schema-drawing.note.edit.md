{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.note.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.note.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.note.edit.md)

[Current command](../commands/drawing.note.edit.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/NoteSet/properties/align ` | **Not present** | `` {"description": "Which end of its text sits at its place: `left`, `centre` or `right`.", "enum": ["left", "centre", "center", "right"], "type": "string"} `` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
