{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.move_ink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.move_ink.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.move_ink.md)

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
      "MoveMatrix": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 12,
            "minItems": 12,
            "type": "array"
          },
          {
            "items": {
              "type": "number"
            },
            "maxItems": 16,
            "minItems": 16,
            "type": "array"
          },
          {
            "items": {
              "items": {
                "type": "number"
              },
              "maxItems": 4,
              "minItems": 4,
              "type": "array"
            },
            "maxItems": 4,
            "minItems": 3,
            "type": "array"
          }
        ],
        "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4."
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
    "description": "Move or rotate one or more finished 3D Brush strokes in world coordinates.",
    "properties": {
      "by": {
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
      "matrix": {
        "anyOf": [
          {
            "$ref": "#/$defs/MoveMatrix"
          },
          {
            "type": "null"
          }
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
    "title": "MoveInkParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.move3d` returns.",
    "properties": {
      "curves": {
        "description": "With `point`: the drawn 3D curves the plane geometry through it became.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "index": {
        "description": "With `point`: which fit point of `wire` it is, for moving it again with `wire` and `index`.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "moved": {
        "description": "How many fit points moved: the one asked for and the points joined to it.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      },
      "wire": {
        "description": "With `point`: the drawn curve the moved point is on now (the first of `curves`).",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "moved",
      "sketch"
    ],
    "title": "Move3dResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
