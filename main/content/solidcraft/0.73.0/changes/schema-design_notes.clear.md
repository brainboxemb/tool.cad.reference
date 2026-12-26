{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "design_notes.clear — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-design_notes.clear.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.clear.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete every entry of the design's notes. No parameters.",
    "title": "DesignNotesClearParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `design_notes.clear` deleted, and whether the design still records notes.",
    "properties": {
      "deleted": {
        "description": "How many entries were deleted.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "type": "boolean"
      }
    },
    "required": [
      "deleted",
      "on"
    ],
    "title": "DesignNotesCleared",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
