{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.spline.control_knots — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.spline.control_knots.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.spline.control_knots.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "Point2": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y"
            ],
            "type": "object"
          }
        ],
        "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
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
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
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
      },
      "SnapPoint": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point2"
          },
          {
            "description": "[x, y] where a coordinate may be an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: a point that follows the parameters and is fixed; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the point.",
            "items": {
              "$ref": "#/$defs/LengthExpr"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          {
            "description": "An existing point's id such as \"l1.end\" or \"p3\", or a snap such as \"mid:l1\".",
            "type": "string"
          },
          {
            "description": "An existing point by id.",
            "properties": {
              "ref": {
                "type": "string"
              }
            },
            "required": [
              "ref"
            ],
            "type": "object"
          },
          {
            "description": "A point by place.",
            "properties": {
              "at": {
                "$ref": "#/$defs/Point2"
              }
            },
            "required": [
              "at"
            ],
            "type": "object"
          },
          {
            "description": "A model vertex [x, y, z] in mm, projected into the sketch.",
            "properties": {
              "vertex": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "vertex"
            ],
            "type": "object"
          },
          {
            "description": "A point on a model edge [x, y, z] in mm, projected into the sketch.",
            "properties": {
              "on_edge": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "on_edge"
            ],
            "type": "object"
          }
        ],
        "description": "A sketch point: [x, y] in mm (a coordinate may be an expression), an existing point's id (\"l1.end\"), {ref} or {at}, a snap as text (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", \"vertex:x,y,z\"), or a model {vertex} or {on_edge}."
      },
      "SplinePoints": {
        "description": "The spline's points, 2 to 500, each [x, y], a point id or a snap; consecutive points must differ.",
        "items": {
          "$ref": "#/$defs/SnapPoint"
        },
        "maxItems": 500,
        "minItems": 2,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw a control point spline with its own knots and weights (`sketch.spline.control_knots`): the\nclamped B-spline of `degree` over its points, with exactly the knots it is given (#19524).",
    "properties": {
      "construction": {
        "default": null,
        "description": "Make it construction geometry. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "degree": {
        "description": "The degree: 1 to 9.",
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "knots": {
        "description": "The clamped knot vector: points + degree + 1 non-decreasing numbers, the first and last\ndegree + 1 equal to the domain's ends, no interior knot repeated more than degree times.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      },
      "points": {
        "$ref": "#/$defs/SplinePoints",
        "description": "The control points."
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
        "description": "The sketch (default: the one being edited)."
      },
      "weights": {
        "description": "One positive weight per point; none: all 1. A weighted spline must have degree 2 (a\nrational quadratic, exact as conics).",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "degree",
      "knots",
      "points"
    ],
    "title": "ControlKnotsSplineParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What the creation commands return: what they made and the sketch's solve.",
    "properties": {
      "constraints": {
        "description": "The ids of the constraints made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created": {
        "description": "What it added: `{points, curves, constraints, dimensions}`."
      },
      "curves": {
        "description": "The ids of the curves made.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
    "title": "DrawResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
