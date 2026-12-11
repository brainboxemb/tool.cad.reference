{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sheet.bend_notes.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sheet.bend_notes.add.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.bend_notes.add.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a note on every bend of a sheet-metal body, as one undo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The sheet-metal body (default: the last one).",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "BendNotesAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `sheet.bend_notes.add`.",
    "properties": {
      "body": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "notes": {
        "description": "The new notes' ids, in the bend table's order. A bend that already has a note gets none.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      }
    },
    "required": [
      "body",
      "notes"
    ],
    "title": "BendNotesAdded",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
