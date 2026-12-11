{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "bend_note.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-bend_note.delete.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/bend_note.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete a bend note: its placement only, never the bend.",
    "properties": {
      "id": {
        "description": "The note's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "id"
    ],
    "title": "BendNoteDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `bend_note.delete`.",
    "properties": {
      "deleted": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted"
    ],
    "title": "BendNoteDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
