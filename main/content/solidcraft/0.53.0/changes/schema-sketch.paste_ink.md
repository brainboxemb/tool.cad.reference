{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.paste_ink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.paste_ink.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.paste_ink.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CopiedInk": {
        "additionalProperties": false,
        "description": "A copied stroke in world coordinates, independent of its source sketch.",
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
            "type": "number"
          },
          "points": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 500,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "points",
          "diameter"
        ],
        "type": "object"
      },
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ]
      },
      "strokes": {
        "items": {
          "$ref": "#/$defs/CopiedInk"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "strokes"
    ],
    "title": "PasteInkParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "sketch": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "strokes": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "sketch",
      "strokes"
    ],
    "title": "PasteInkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
