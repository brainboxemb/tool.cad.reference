{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.spline.fit_tolerance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.spline.fit_tolerance.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/sketch.spline.fit_tolerance.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ContourPoints": {
        "description": "The contour's points, 2 to 10000, in order along it, each [x, y].",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 10000,
        "minItems": 2,
        "type": "array"
      },
      "EquationTolerance": {
        "description": "How far (mm) the curve may stray from its formulas: 0.0001 to 10. Default 0.01.",
        "maximum": 10.0,
        "minimum": 0.0001,
        "type": "number"
      },
      "Periodic": {
        "description": "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 or 5, at least degree + 1 points). Default: false.",
        "type": "boolean"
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
    "description": "Fit one spline to a contour of many points within a tolerance (#20048), passing through as\nfew of the points as the tolerance needs.",
    "properties": {
      "construction": {
        "default": null,
        "description": "Make it construction geometry. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "periodic": {
        "$ref": "#/$defs/Periodic",
        "description": "Close the contour smoothly. Default: false."
      },
      "points": {
        "$ref": "#/$defs/ContourPoints",
        "description": "The contour's points, in order along it."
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
      "tolerance": {
        "anyOf": [
          {
            "$ref": "#/$defs/EquationTolerance"
          },
          {
            "type": "null"
          }
        ],
        "description": "How far (mm) any given point may stray from the spline. Default: 0.01."
      }
    },
    "required": [
      "points"
    ],
    "title": "ToleranceSplineParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.spline.fit_tolerance` returns.",
    "properties": {
      "closed": {
        "description": "The contour closes smoothly where it ends.",
        "type": "boolean"
      },
      "created": {
        "description": "What it added: `{points, curves, constraints, dimensions}`."
      },
      "curve": {
        "description": "The new curve's id.",
        "type": "string"
      },
      "curves": {
        "description": "The new curve's id, as a list (as other drawing commands return it).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "deviation": {
        "description": "The largest distance (mm) found between the spline and the given points.",
        "format": "double",
        "type": "number"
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
      "points": {
        "description": "How many of the given points the spline goes through (a closed contour's start counted\nonce).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "curves",
      "curve",
      "points",
      "closed",
      "deviation",
      "sketch"
    ],
    "title": "ToleranceSplineResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
