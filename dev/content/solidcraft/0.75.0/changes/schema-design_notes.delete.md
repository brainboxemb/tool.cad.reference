{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "design_notes.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-design_notes.delete.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.delete.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete single notes.",
    "properties": {
      "ids": {
        "description": "The notes' ids, as `design_notes.list` gives them.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "ids"
    ],
    "title": "DesignNotesDeleteParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "How many notes were deleted, and how many the design still keeps.",
    "properties": {
      "deleted": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "entries": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "deleted",
      "entries"
    ],
    "title": "DesignNotesDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
