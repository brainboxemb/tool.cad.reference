{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.rectangle.edge_center — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.rectangle.edge_center.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/sketch.rectangle.edge_center.md)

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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw a rectangle from the middle of one edge and a corner of the opposite edge (#4798). The\nedge can run in any direction; the middle stays at the middle of its edge.",
    "properties": {
      "anchor": {
        "$ref": "#/$defs/SnapPoint",
        "description": "The middle of the first edge. An existing point's id, or a snap such as `\"mid:l1\"` (the\nmiddle of line `l1`, whose direction the edge then takes unless `direction` or `line` is\ngiven)."
      },
      "connect": {
        "default": null,
        "description": "Make a new point that lands exactly on an existing point (the origin too) coincident with\nit. Default: true.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "construction": {
        "default": null,
        "description": "Draw construction geometry, which is not part of a profile. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "corner": {
        "$ref": "#/$defs/Point2",
        "description": "A corner of the opposite edge, in mm. Its distance from the first edge is the width; its\noffset along the first edge is half the edge's length."
      },
      "direction": {
        "$ref": "#/$defs/Point2",
        "description": "The direction the first edge runs, `[dx, dy]`, any length but not zero. Wins over `line`."
      },
      "line": {
        "default": null,
        "description": "A line the first edge runs parallel to, by id. Used when `direction` is not given. One of\n`direction`, `line` or a `\"mid:<line>\"` anchor is needed.",
        "type": [
          "string",
          "null"
        ]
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
        "description": "The sketch to draw in: its feature id or name. Default: the one being edited."
      }
    },
    "required": [
      "anchor",
      "corner"
    ],
    "title": "RectEdgeCenterParams",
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
      },
      "EdgeCenterRectCorners": {
        "description": "An edge-centre rectangle's corners, as point ids, named from the first edge.",
        "properties": {
          "anchor_end": {
            "description": "The first edge's end.",
            "type": [
              "string",
              "null"
            ]
          },
          "anchor_start": {
            "description": "The first edge's start.",
            "type": [
              "string",
              "null"
            ]
          },
          "far_end": {
            "description": "The end of the opposite edge across from `anchor_end`.",
            "type": [
              "string",
              "null"
            ]
          },
          "far_start": {
            "description": "The end of the opposite edge across from `anchor_start`.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "anchor_start",
          "anchor_end",
          "far_end",
          "far_start"
        ],
        "type": "object"
      },
      "EdgeCenterRectSides": {
        "description": "An edge-centre rectangle's sides, as line ids. It may be turned at any angle, so they are\nnamed from the first edge, not by place.",
        "properties": {
          "anchor": {
            "description": "The first edge, whose middle is the anchor.",
            "type": [
              "string",
              "null"
            ]
          },
          "far": {
            "description": "The edge opposite the first.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "side_a": {
            "description": "The side from the first edge's end to the opposite edge.",
            "type": [
              "string",
              "null"
            ]
          },
          "side_b": {
            "description": "The side from the opposite edge back to the first edge's start.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "anchor",
          "side_a",
          "far",
          "side_b"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.rectangle.edge_center` returns.",
    "properties": {
      "constraints": {
        "description": "The ids of the constraints added: horizontal and vertical sides (perpendicular and parallel\nones for a turned rectangle), the anchor held at the middle of the first edge, and a\ncoincident for a corner that landed on an existing point.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "corners": {
        "$ref": "#/$defs/EdgeCenterRectCorners",
        "description": "The corners, named from the first edge."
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
        "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
      },
      "curves": {
        "description": "The ids of the four sides: the first edge, then on round the rectangle.",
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
      "sides": {
        "$ref": "#/$defs/EdgeCenterRectSides",
        "description": "The sides, named from the first edge."
      },
      "sketch": {
        "description": "The sketch's solve: `{solved, dof}`."
      }
    },
    "required": [
      "curves",
      "constraints",
      "sketch",
      "sides",
      "corners"
    ],
    "title": "EdgeCenterRectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
