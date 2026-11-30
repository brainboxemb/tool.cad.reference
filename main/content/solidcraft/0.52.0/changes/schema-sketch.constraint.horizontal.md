{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.constraint.horizontal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.constraint.horizontal.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.constraint.horizontal.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AlignPoint": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "properties": {
              "midpoint": {
                "type": "string"
              }
            },
            "required": [
              "midpoint"
            ],
            "type": "object"
          }
        ],
        "description": "A sketch point by its id, or a line's middle {\"midpoint\": line_id} (it reuses the point a Midpoint constraint ties there, or makes one)."
      },
      "SketchKey": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "A sketch's feature id (a whole number, 0 or more) or its name."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "anyOf": [
      {
        "required": [
          "line"
        ]
      },
      {
        "required": [
          "points"
        ]
      }
    ],
    "description": "Make a line horizontal (`sketch.constraint.horizontal`) or vertical\n(`sketch.constraint.vertical`), or two points level (same height) or plumb (one above the\nother), by `line` or by `points`: as `sketch.constraint.horizontal_vertical`, with the\ndirection set by the command instead of by `mode`.",
    "properties": {
      "if_redundant": {
        "default": null,
        "description": "`refuse` (in any case) refuses the call when the sketch already determines the new\nconstraint, instead of keeping it as a redundant one (any other text keeps it). Read\nonly when the constraint turns out redundant.",
        "type": [
          "string",
          "null"
        ]
      },
      "line": {
        "description": "A line's id. Read when `points` is not a list; ignored when it is.",
        "type": "string"
      },
      "points": {
        "description": "Exactly two points: ids, or a line's middle as `{midpoint: line_id}`. When it is a list,\n`line` is ignored; anything else is ignored, as if the key were left out.",
        "items": {
          "$ref": "#/$defs/AlignPoint"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "sketch": {
        "anyOf": [
          {
            "$ref": "#/$defs/SketchKey"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch (default: the one being edited)."
      }
    },
    "title": "AxisAlignParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.constraint.horizontal_vertical`, `horizontal`, `vertical`, `parallel`, `perpendicular`, `collinear`,\n`concentric` and `midpoint` return.",
    "properties": {
      "constraint": {
        "description": "The new constraint's id.",
        "type": "string"
      },
      "determined_by": {
        "description": "With `redundant`: the constraints that determine it, as \"id (Name)\".",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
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
      "redundant": {
        "description": "`true` when other constraints already determined it: it is kept, shown as redundant (not\nwhen `if_redundant` is `refuse`, which refuses the call instead). Absent otherwise.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "constraint",
      "sketch"
    ],
    "title": "ConstraintResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
