{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.gdt.choices.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.choices.md)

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
    "description": "What a pick of `controls` (or frame `frame`'s) may take, for `characteristic`.",
    "properties": {
      "characteristic": {
        "$ref": "#/$defs/GdtCharacteristic"
      },
      "pick": {
        "$ref": "#/$defs/PickKind",
        "description": "`surface` (an edge or a face) or `size` (a size dimension)."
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
        "description": "The datum letters on the drawing, by id.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "needs_datum": {
        "type": "boolean"
      },
      "next_letter": {
        "description": "The letter a new datum feature gets.",
        "type": [
          "string",
          "null"
        ]
      },
      "options": {
        "description": "diameter, maximum/least material, projected and datums, each with why it is closed.",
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
