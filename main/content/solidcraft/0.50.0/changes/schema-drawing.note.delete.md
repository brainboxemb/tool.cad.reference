{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.note.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.note.delete.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.note.delete.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingNoteId": {
        "description": "A note's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.note.delete` takes.",
    "properties": {
      "note": {
        "$ref": "#/$defs/DrawingNoteId"
      }
    },
    "required": [
      "note"
    ],
    "title": "DeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.note.delete` returns.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "note": {
        "type": "string"
      }
    },
    "required": [
      "note"
    ],
    "title": "DeleteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
