{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-annotation.choices.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.choices.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "GdtCharacteristic": {
        "description": "The geometric characteristic a frame controls",
        "enum": [
          "straightness",
          "flatness",
          "roundness",
          "cylindricity",
          "line_profile",
          "surface_profile",
          "parallelism",
          "perpendicularity",
          "angularity",
          "position",
          "concentricity",
          "symmetry",
          "circular_runout",
          "total_runout"
        ],
        "type": "string"
      },
      "PickKind": {
        "enum": [
          "surface",
          "size"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `annotation.choices` takes.",
    "properties": {
      "characteristic": {
        "$ref": "#/$defs/GdtCharacteristic"
      },
      "component": {
        "default": 0,
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "pick": {
        "$ref": "#/$defs/PickKind"
      }
    },
    "required": [
      "pick",
      "characteristic"
    ],
    "title": "ChoicesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ChoiceResult": {
        "description": "One choice and why it is closed, when it is.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "why_not": {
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
    "description": "What `annotation.choices` returns: `drawing.gdt.choices`' reply for a component.",
    "properties": {
      "characteristics": {
        "items": {
          "$ref": "#/$defs/ChoiceResult"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "letters": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "needs_datum": {
        "type": "boolean"
      },
      "next_letter": {
        "type": [
          "string",
          "null"
        ]
      },
      "options": {
        "items": {
          "$ref": "#/$defs/ChoiceResult"
        },
        "type": "array"
      },
      "standard": {
        "type": "string"
      }
    },
    "required": [
      "standard",
      "characteristics",
      "options",
      "needs_datum",
      "letters"
    ],
    "title": "ChoicesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
