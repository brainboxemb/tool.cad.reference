{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.spline3d.control_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-sketch.spline3d.control_point.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.spline3d.control_point.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ControlPoints": {
        "description": "World control points [x, y, z] in mm, 3 to 500, each coordinate a number or an expression over the design's parameters.",
        "items": {
          "$ref": "#/$defs/PointExpr3"
        },
        "maxItems": 500,
        "minItems": 3,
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
    "description": "Draw a smooth cubic 3D curve shaped by world control points: it starts on the first, ends on\nthe last and is pulled towards the ones between without passing through them. Needs 3D Sketch\non for the sketch (`sketch.options` with `sketch_3d: true`). One undo step.",
    "properties": {
      "points": {
        "$ref": "#/$defs/ControlPoints",
        "description": "The world control points [x, y, z] in mm, 3 to 500. The curve passes through the first\nand the last only."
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
        "description": "The sketch to draw in: its feature id or its name. Default: the one being edited."
      }
    },
    "required": [
      "points"
    ],
    "title": "ControlSpline3dParams",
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
