{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.scale_ink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.scale_ink.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.scale_ink.md)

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
    "description": "Uniform scale about the center of the selected strokes.",
    "properties": {
      "factor": {
        "format": "double",
        "maximum": 100,
        "minimum": 0.01,
        "type": "number"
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
      "strokes",
      "factor"
    ],
    "title": "ScaleInkParams",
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
