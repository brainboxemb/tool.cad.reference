{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.detach_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.detach_point.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.detach_point.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "Detach a sketch curve from a shared or coincident point, placing its detached endpoint at an\noptional 2D offset so the curve can be dragged independently.",
    "properties": {
      "constraint": {
        "description": "Optional specific `Coincident` constraint id to delete when detaching a fallback point.",
        "type": [
          "string",
          "null"
        ]
      },
      "curve": {
        "description": "The curve to detach.",
        "type": "string"
      },
      "distance": {
        "description": "Optional scalar distance (mm) to nudge the detached endpoint inward along the real curve\n(capped at half the curve's exact arc length). Used when `offset` is omitted.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "offset": {
        "$ref": "#/$defs/Point2",
        "description": "Optional 2D nudge [dx, dy] in sketch coordinates (mm) for the detached endpoint."
      },
      "point": {
        "description": "The shared or coincident point id (`p3`, `l1.end`, `origin`).",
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
        "description": "The sketch. Default: the one being edited."
      }
    },
    "required": [
      "curve",
      "point"
    ],
    "title": "DetachPointParams",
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
    "description": "What `sketch.detach_point` returns.",
    "properties": {
      "detached_coincident": {
        "description": "Any fallback `Coincident` constraint ids removed while detaching.",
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
      "point": {
        "description": "The point id now on that end/centre of `curve`.",
        "type": "string"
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
      "point",
      "sketch"
    ],
    "title": "DetachPointResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
