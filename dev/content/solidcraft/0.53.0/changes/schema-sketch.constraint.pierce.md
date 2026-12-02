{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.constraint.pierce — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.constraint.pierce.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.constraint.pierce.md)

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
    "description": "Hold a point of the sketch being edited where a curve of an earlier sketch crosses this\nsketch's plane (a Pierce constraint). The point follows the curve when that sketch changes.",
    "properties": {
      "curve": {
        "additionalProperties": false,
        "description": "The pierced curve: `{sketch, curve}`, an earlier sketch (its id or name) and the id of one\nof its curves.",
        "properties": {
          "curve": {
            "type": "string"
          },
          "sketch": {
            "anyOf": [
              {
                "minimum": 0,
                "type": "integer"
              },
              {
                "type": "string"
              }
            ]
          }
        },
        "required": [
          "sketch",
          "curve"
        ],
        "type": "object"
      },
      "if_redundant": {
        "default": null,
        "description": "`refuse` (any case) refuses the constraint when the others already determine it. Anything\nelse keeps it, shown dimmed as redundant. Read only then.",
        "type": [
          "string",
          "null"
        ]
      },
      "point": {
        "description": "The point of this sketch (its id, or `<curve>.start` / `.end` / `.center`).",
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
        "description": "The sketch (default: the one being edited)."
      }
    },
    "required": [
      "point",
      "curve"
    ],
    "title": "PierceParams",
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
