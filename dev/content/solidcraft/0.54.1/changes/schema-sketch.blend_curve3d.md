{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.blend_curve3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.blend_curve3d.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/sketch.blend_curve3d.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "Join an end of one 3D curve to an end of another with one curve that is tangent to both where\nit meets them. The ends are those of curves drawn in the 3D sketch (3D Line, 3D Arc, 3D\nSpline, 3D Control Point Spline) or of model edges included in it with `sketch.include_3d`.\nThe new curve is a 3D control point spline of four control points. Needs 3D Sketch on for the\nsketch (`sketch.options` with `sketch_3d: true`). One undo step.",
    "properties": {
      "a": {
        "description": "The end the new curve starts on: a 3D curve's id and `.start` or `.end`, such as `w1.end`.",
        "maxLength": 518,
        "pattern": "^.+\\.(start|end)$",
        "type": "string"
      },
      "b": {
        "description": "The end the new curve ends on, named the same way, such as `w2.start`.",
        "maxLength": 518,
        "pattern": "^.+\\.(start|end)$",
        "type": "string"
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
        "description": "The sketch the curves are in: its feature id or its name. Default: the one being edited."
      }
    },
    "required": [
      "a",
      "b"
    ],
    "title": "BlendCurve3dParams",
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
    "description": "What `sketch.line3d`, `sketch.spline3d`, `sketch.spline3d.control_point`, `sketch.arc3d` and\n`sketch.blend_curve3d` return.",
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
