{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.edit_ink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.edit_ink.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.edit_ink.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "InkStroke": {
        "additionalProperties": false,
        "properties": {
          "sketch": {
            "$ref": "#/$defs/SketchTarget"
          },
          "wire": {
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "wire"
        ],
        "type": "object"
      },
      "SketchTarget": {
        "anyOf": [
          {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "A sketch's feature id (a number, never a name) or its name."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set the width, sRGB color, or both on the selected strokes.",
    "properties": {
      "color": {
        "items": {
          "format": "uint8",
          "maximum": 255,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "diameter": {
        "format": "double",
        "maximum": 1000000000.0,
        "minimum": 1e-09,
        "type": [
          "number",
          "null"
        ]
      },
      "strokes": {
        "items": {
          "$ref": "#/$defs/InkStroke"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "strokes"
    ],
    "title": "EditInkParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "strokes": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "strokes"
    ],
    "title": "InkEditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
