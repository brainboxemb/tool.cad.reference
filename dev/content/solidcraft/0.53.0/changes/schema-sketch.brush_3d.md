{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.brush_3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.brush_3d.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.brush_3d.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawnPoints": {
        "description": "World points [x, y, z] in mm, 2 to 500, each coordinate a number or an expression over the design's parameters.",
        "items": {
          "$ref": "#/$defs/PointExpr3"
        },
        "maxItems": 500,
        "minItems": 2,
        "type": "array"
      },
      "LengthExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
      },
      "PointExpr3": {
        "anyOf": [
          {
            "items": {
              "$ref": "#/$defs/LengthExpr"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "$ref": "#/$defs/LengthExpr"
              },
              "y": {
                "$ref": "#/$defs/LengthExpr"
              },
              "z": {
                "$ref": "#/$defs/LengthExpr"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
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
    "description": "Add one freehand stroke as a 3D spline, enabling 3D Sketch on the target. One undo step.",
    "properties": {
      "color": {
        "default": null,
        "description": "Opaque sRGB color as three bytes. Defaults to the theme's sketch color.",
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
        "default": null,
        "description": "Brush diameter in millimetres. Defaults to 1 mm.",
        "format": "double",
        "maximum": 1000000000.0,
        "minimum": 1e-09,
        "type": [
          "number",
          "null"
        ]
      },
      "points": {
        "$ref": "#/$defs/DrawnPoints",
        "description": "The sampled world points [x, y, z] in mm, 2 to 500."
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchTarget"
          },
          {
            "type": "null"
          }
        ],
        "description": "Feature id or name of the sketch. Default: the one being edited."
      }
    },
    "required": [
      "points"
    ],
    "title": "Brush3dParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Created": {
        "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.line3d`, `sketch.spline3d`, `sketch.spline3d.control_point` and `sketch.arc3d`\nreturn.",
    "properties": {
      "constraints": {
        "description": "The constraints made (#10608): the Coincident joints to the drawn 3D ends it meets, and a Fix\nthat holds each point placed by expressions where they put it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created": {
        "anyOf": [
          {
            "$ref": "#/$defs/Created"
          },
          {
            "type": "null"
          }
        ],
        "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`, and\n`wires` when there are any."
      },
      "curves": {
        "description": "The ids of the curves drawn: one per segment for a line, one for a spline or an arc.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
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
      }
    },
    "required": [
      "curves",
      "constraints",
      "sketch"
    ],
    "title": "Curves3dResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
