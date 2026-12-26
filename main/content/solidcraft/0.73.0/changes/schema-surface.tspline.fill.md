{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.fill — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.tspline.fill.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.fill.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FillCorner": {
        "additionalProperties": false,
        "description": "A mark on a fill's rim.",
        "properties": {
          "as": {
            "description": "What the mark makes of its place.",
            "enum": [
              "corner",
              "straight"
            ],
            "type": "string"
          },
          "at": {
            "$ref": "#/$defs/Point3",
            "description": "A world point on a rim edge (mm): the mark goes at the edge's point nearest it."
          }
        },
        "required": [
          "at",
          "as"
        ],
        "type": "object"
      },
      "FillEdgeOrder": {
        "additionalProperties": false,
        "description": "An edge of a fill's rim with its own continuity.",
        "properties": {
          "edge": {
            "$ref": "#/$defs/Point3",
            "description": "A world point on the edge (mm): one of the rim's edges."
          },
          "order": {
            "description": "How the fill meets the faces beside that edge alone.",
            "enum": [
              "g0",
              "g1",
              "g2"
            ],
            "type": "string"
          }
        },
        "required": [
          "edge",
          "order"
        ],
        "type": "object"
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
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Fill an opening with a T-spline Surface.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body whose edges they are (default: the body with an edge at the points).",
        "type": [
          "string",
          "null"
        ]
      },
      "body_name": {
        "default": null,
        "description": "The new body's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "body_names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Names for the new bodies, in order."
      },
      "corners": {
        "description": "Marks on the rim's edges, each made a vertex of the layout: `corner` (a corner of the layout;\nwhere the rim runs on smoothly, a turn of the grid: four on a round hole give a symmetric\nO-grid) or `straight` (a corner of the rim made straight).",
        "items": {
          "$ref": "#/$defs/FillCorner"
        },
        "maxItems": 10000,
        "type": [
          "array",
          "null"
        ]
      },
      "degree": {
        "default": null,
        "description": "The cage's degree: 3 (default, smooth) or 1 (flat squares, touch only).",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "edges": {
        "description": "World points on the edges round the opening, one or more per edge, in any order: each picks\nthe edge it lies on, kept by its persistent name. The edges must close loops round one\nopening of one body (open edges of a sheet, or a solid's edges round a pocket or a hole):\nits rim and any holes in it, told apart by how the loops nest.",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "join": {
        "default": null,
        "description": "Sew the fill into the body (default true): a lid on a solid's pocket fills the pocket. False\nkeeps the fill a body of its own.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "order": {
        "default": null,
        "description": "How the fill meets the faces beside the rim (default g1, tangent; g0 for a linear cage).",
        "enum": [
          "g0",
          "g1",
          "g2",
          null
        ]
      },
      "orders": {
        "description": "Edges of the rim with their own continuity; the fill eases from one to the next over about\none cage square.",
        "items": {
          "$ref": "#/$defs/FillEdgeOrder"
        },
        "maxItems": 10000,
        "type": [
          "array",
          "null"
        ]
      },
      "participants": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
      },
      "spans": {
        "default": null,
        "description": "The cage squares along each side of a region, 2 to 16 (default 2): more follow the rim\nmore closely and give more points to shape. The layout may raise it where it needs more.",
        "format": "uint",
        "maximum": 16,
        "minimum": 2,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "edges"
    ],
    "title": "FillParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FeatureNotice": {
        "description": "Something a feature's result tells the user without stopping them, with an action to take.",
        "properties": {
          "action": {
            "$ref": "#/$defs/NoticeAction",
            "description": "The command that changes the feature as the notice offers."
          },
          "contact": {
            "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "description": "The text to show.",
            "type": "string"
          }
        },
        "required": [
          "message",
          "contact",
          "action"
        ],
        "type": "object"
      },
      "NoticeAction": {
        "description": "A command a notice offers to run.",
        "properties": {
          "command": {
            "description": "The command's id.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "label": {
            "description": "The action's label.",
            "type": "string"
          },
          "params": {
            "description": "Its parameters."
          }
        },
        "required": [
          "label",
          "command",
          "params"
        ],
        "type": "object"
      },
      "PickedEdge": {
        "description": "Where one edge pick of a fillet or chamfer landed.",
        "properties": {
          "body": {
            "description": "The body the edge is on.",
            "type": "string"
          },
          "distance": {
            "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "edge": {
            "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "pick": {
            "description": "The point picked.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        },
        "required": [
          "pick",
          "body",
          "edge",
          "index",
          "distance"
        ],
        "type": "object"
      },
      "TsplineFillHold": {
        "description": "A corner of the rim where the walls lean so the fill only touches right at the corner.",
        "properties": {
          "at": {
            "description": "The corner, in world coordinates (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "holds": {
            "description": "What holds at the corner point itself: g0, g1 or g2. The fill's order holds from the\ncorner's cage square on.",
            "type": "string"
          }
        },
        "required": [
          "at",
          "holds"
        ],
        "type": "object"
      },
      "TsplineFillLayout": {
        "description": "How a fill laid its cage out.",
        "properties": {
          "charts": {
            "description": "The cage's regions (charts).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "corners": {
            "description": "The rim's corners, in world coordinates (mm), in loop order.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "degenerate_corners": {
            "description": "The corners where the fill only touches right at the corner.",
            "items": {
              "$ref": "#/$defs/TsplineFillHold"
            },
            "type": "array"
          },
          "family": {
            "description": "The kind of layout: `o_grid` (no corner), `corner_ring` (one), `lens` (two), `one_chart`\n(four), `fan` (so many corners round one star point), `cut` (cut into pieces), `ring` (a\nring of regions round one hole) or `pieces` (two pieces round more holes).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "passed_reflex": {
            "description": "The rim's reflex vertices passed inside a region's side, in world coordinates (mm).",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "split_points": {
            "description": "Every split point, a turn a mark made among them, in world coordinates (mm), in loop order.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "split_vertices": {
            "description": "The split points that lie on a vertex of the rim, in world coordinates (mm).",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "splits": {
            "description": "The number of split points: where two regions meet on the rim.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "stars": {
            "description": "The star points, where 3, or 5 and more, regions meet.",
            "items": {
              "$ref": "#/$defs/TsplineFillStar"
            },
            "type": "array"
          }
        },
        "required": [
          "family",
          "charts",
          "stars",
          "corners",
          "splits",
          "split_vertices",
          "split_points",
          "passed_reflex",
          "degenerate_corners"
        ],
        "type": "object"
      },
      "TsplineFillSeam": {
        "description": "How a side of a fill meets the rim.",
        "properties": {
          "angle_deg": {
            "description": "The largest angle measured between the normals across the rim, in degrees.",
            "format": "double",
            "type": "number"
          },
          "chart": {
            "description": "The chart of the side's name.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "exact": {
            "description": "Whether every edge is met exactly at its order; otherwise the values below are measured.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gap": {
            "description": "The largest gap measured between the fill and the rim (mm).",
            "format": "double",
            "type": "number"
          },
          "side": {
            "description": "The side, of that chart: s0, s1, t0 or t1.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side",
          "exact",
          "gap",
          "angle_deg"
        ],
        "type": "object"
      },
      "TsplineFillStar": {
        "description": "A star point of a fill's cage.",
        "properties": {
          "at": {
            "description": "The control point's place, in world coordinates (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "valence": {
            "description": "The number of regions round it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "at",
          "valence"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `surface.tspline.fill` returns: [`FeatureResult`]'s fields, plus the layout and how each\nside meets the rim.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "error": {
        "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
        "type": [
          "string",
          "null"
        ]
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "layout": {
        "$ref": "#/$defs/TsplineFillLayout",
        "description": "How the cage was laid out."
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "note": {
        "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
        "type": [
          "string",
          "null"
        ]
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "picks": {
        "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
        "items": {
          "$ref": "#/$defs/PickedEdge"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "seams": {
        "description": "How each side of the fill meets the rim.",
        "items": {
          "$ref": "#/$defs/TsplineFillSeam"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms",
      "layout",
      "seams"
    ],
    "title": "TsplineFillResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
