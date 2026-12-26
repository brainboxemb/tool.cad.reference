{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "design_notes.record — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-design_notes.record.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.record.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Turn recording of design notes on or off, or read whether it is on.",
    "properties": {
      "on": {
        "default": null,
        "description": "True: record an entry at the end of each Assistant turn that changes the design; false:\nstop. Without it the setting is only read.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "DesignNotesRecordParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Whether the design records notes, and how many entries it keeps.",
    "properties": {
      "entries": {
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
      "on",
      "entries"
    ],
    "title": "DesignNotesRecord",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
