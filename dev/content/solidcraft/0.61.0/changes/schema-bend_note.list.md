{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "bend_note.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-bend_note.list.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/bend_note.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the design's bend notes (takes nothing).",
    "title": "BendNoteListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BendNoteItem": {
        "description": "One bend note as `bend_note.list` gives it.",
        "properties": {
          "anchor": {
            "description": "Where it points: the middle of the bend on its face, `[x, y, z]` mm; left out unless ok.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "at": {
            "description": "The label's offset, left out at the default place.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "body": {
            "type": "string"
          },
          "component": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "face": {
            "description": "The bend's inner face, by persistent name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hidden": {
            "type": "boolean"
          },
          "id": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "plane": {
            "format": "uint64",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "status": {
            "description": "ok, lost, ambiguous, suppressed, failed or unmeasurable.",
            "type": "string"
          },
          "text": {
            "description": "The bend's note, read from the bend now (`B1 UP 90° R1`); left out unless ok.",
            "type": [
              "string",
              "null"
            ]
          },
          "why": {
            "description": "Why, when it isn't ok.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "component",
          "body",
          "face",
          "status",
          "hidden"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of `bend_note.list`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "notes": {
        "items": {
          "$ref": "#/$defs/BendNoteItem"
        },
        "type": "array"
      }
    },
    "required": [
      "notes"
    ],
    "title": "BendNotesList",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
