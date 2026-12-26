{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "design_notes.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-design_notes.list.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the design's notes. No parameters.",
    "title": "DesignNotesListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DesignNoteEntry": {
        "description": "One Assistant turn that changed the design.",
        "properties": {
          "added": {
            "description": "Features the turn added, edited and deleted, by id.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "agent": {
            "description": "The agent's name; empty when it gave none.",
            "type": "string"
          },
          "at": {
            "description": "When the turn ended: milliseconds since 1970-01-01 00:00 UTC.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "deleted": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "edited": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "parameters": {
            "description": "User parameters the turn changed.",
            "items": {
              "$ref": "#/$defs/DesignNoteParameter"
            },
            "type": "array"
          },
          "request": {
            "description": "What was asked, as typed (at most 500 characters).",
            "type": "string"
          },
          "text": {
            "description": "What was decided and why; empty when nothing was written.",
            "type": "string"
          }
        },
        "required": [
          "id",
          "at",
          "agent",
          "request",
          "text",
          "added",
          "edited",
          "deleted",
          "parameters"
        ],
        "type": "object"
      },
      "DesignNoteParameter": {
        "description": "A parameter's expression and unit before (`from`: none when the turn added it) and after (`to`:\nnone when the turn removed it).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "from": {
            "type": [
              "string",
              "null"
            ]
          },
          "from_unit": {
            "type": [
              "string",
              "null"
            ]
          },
          "name": {
            "type": "string"
          },
          "to": {
            "type": [
              "string",
              "null"
            ]
          },
          "to_unit": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "name"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Whether the design records notes, and the entries it keeps, oldest first.",
    "properties": {
      "entries": {
        "items": {
          "$ref": "#/$defs/DesignNoteEntry"
        },
        "type": "array"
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
    "title": "DesignNotesList",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
