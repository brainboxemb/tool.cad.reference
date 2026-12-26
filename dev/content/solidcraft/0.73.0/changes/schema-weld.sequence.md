{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.sequence — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.sequence.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.sequence.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set, clear or read the design's weld sequence (#24180 W55).",
    "properties": {
      "clear": {
        "default": null,
        "description": "True: remove the sequence. Without order or clear it is only read.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "order": {
        "default": null,
        "description": "Weld identities (from weld.create), each once, first made first. Welds left out have no\nplace in the sequence; an empty list removes it.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 1000,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "title": "WeldSequenceParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "WeldSequenceStep": {
        "description": "One weld's place in the sequence.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Weld identity.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "step": {
            "description": "1 for the weld made first.",
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "weld": {
            "description": "What the weld is shown as: its label, else W<number>.",
            "type": "string"
          }
        },
        "required": [
          "step",
          "id",
          "weld"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The design's weld sequence after the command, in order.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sequence": {
        "items": {
          "$ref": "#/$defs/WeldSequenceStep"
        },
        "type": "array"
      }
    },
    "required": [
      "sequence"
    ],
    "title": "WeldSequence",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
