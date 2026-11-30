{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.unlink_curve_group — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.unlink_curve_group.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.unlink_curve_group.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "CurveGroupKind": {
        "description": "Which connected curve-relation group `sketch.unlink_curve_group` removes a curve from.",
        "enum": [
          "equal",
          "parallel"
        ],
        "type": "string"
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
    "description": "Remove a curve from its connected `Equal` or `Parallel` constraint group while preserving\nconstraints among any remaining curves in that group.",
    "properties": {
      "curve": {
        "description": "The curve to unlink from the group.",
        "type": "string"
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/CurveGroupKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "Which constraint group kind to unlink (`equal` or `parallel`)."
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
        "description": "The sketch. Default: the one being edited."
      }
    },
    "required": [
      "curve",
      "kind"
    ],
    "title": "UnlinkCurveGroupParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SketchSolve": {
        "description": "The sketch's solve after an edit.",
        "properties": {
          "dof": {
            "description": "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "planar_dof": {
            "description": "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "solved": {
            "description": "Whether the constraints solved, keeping the sketch's orientation.",
            "type": "boolean"
          },
          "wires_solved": {
            "description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "solved",
          "dof"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.unlink_curve_group` returns.",
    "properties": {
      "added": {
        "description": "Any bridging constraint ids added to keep the remaining curves connected.",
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
      "removed": {
        "description": "Constraint ids removed from `curve`.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchSolve"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's solve; null when it was not solved again."
      }
    },
    "required": [
      "removed",
      "sketch"
    ],
    "title": "UnlinkCurveGroupResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
