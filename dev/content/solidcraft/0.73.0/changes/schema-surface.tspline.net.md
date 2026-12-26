{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.net — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.tspline.net.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.net.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read the control net of a T-spline Surface.",
    "properties": {
      "feature": {
        "$ref": "#/$defs/IdOrName",
        "description": "The T-spline Surface feature, by id or name."
      }
    },
    "required": [
      "feature"
    ],
    "title": "NetParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TsplineAttached": {
        "description": "An attached side of the cage.",
        "properties": {
          "chart": {
            "description": "The chart of the side's name: its run's lowest chart, 0 on a cage of one chart.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "order": {
            "description": "How it meets its chain: g0, g1 or g2.",
            "type": "string"
          },
          "side": {
            "description": "The side, of that chart: s0, s1, t0 or t1.",
            "type": "string"
          },
          "to": {
            "description": "What it runs along: `edges` (a body's) or `curves` (sketch curves, at g0 only).",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side",
          "order",
          "to"
        ],
        "type": "object"
      },
      "TsplineBand": {
        "description": "An attached side's continuity band, as the net lists it.",
        "properties": {
          "chart": {
            "description": "The chart of the side's name, as `attached` names it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "The fraction of the first cell of the thin band asked for (surface.tspline.band); null for\nSpread (the cage's own reach), which a side takes unless a thin band is asked for.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "inner": {
            "description": "A thin band's inner edge on the sheet, in world coordinates (mm), along the side: the strip\nlies between it and the side. Empty where `width_mm` is null.",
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
          "radius_mm": {
            "description": "A thin band's tightest radius as built (mm); null where it is flat, and where `width_mm`\nis null.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "side": {
            "description": "The side, of that chart.",
            "type": "string"
          },
          "width_mm": {
            "description": "A thin band's least and most width as built, from the side to its inner edge (mm); null for\nSpread, where the grid has no room for the band (the side is then built Spread), and where the\nsheet does not build.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "chart",
          "side",
          "fraction",
          "width_mm",
          "radius_mm",
          "inner"
        ],
        "type": "object"
      },
      "TsplineChainEdge": {
        "description": "An edge of an attached side's chain of edges.",
        "properties": {
          "at": {
            "description": "The middle of the edge, in world coordinates (mm): what `surface.tspline.edge_order` takes\nas `edge`.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "chart": {
            "description": "The chart of the name of the side whose chain holds the edge, as `attached` names it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "order": {
            "description": "How the side meets the faces beside the edge: g0, g1 or g2.",
            "type": "string"
          },
          "own": {
            "description": "Whether the edge has its own order, not the side's: the side is eased from one order to\nthe next over about one cage square past the vertex between them.",
            "type": "boolean"
          },
          "side": {
            "description": "The side whose chain holds the edge, of that chart.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side",
          "at",
          "order",
          "own"
        ],
        "type": "object"
      },
      "TsplineFillContinuity": {
        "description": "How a fill or a replacement meets the edges it was made on, as saved.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "of": {
            "description": "What it was made on: `opening` or `face`.",
            "type": "string"
          },
          "order": {
            "description": "The order of every edge without its own (`chain_edges[].own`): g0, g1, g2, or `as_face` for a\nreplacement that meets each edge as the old face did.",
            "type": "string"
          }
        },
        "required": [
          "of",
          "order"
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
      "TsplineFillMark": {
        "description": "A mark on a fill's rim, as the net lists it.",
        "properties": {
          "as": {
            "description": "What it makes of its place: corner or straight.",
            "type": "string"
          },
          "at": {
            "description": "Where it is, in world coordinates (mm).",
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
          }
        },
        "required": [
          "at",
          "as"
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
      },
      "TsplineFlip": {
        "description": "The face an attached edge with two faces continues, for the cage editor's flip widget.",
        "properties": {
          "at": {
            "description": "The middle of the edge, in world coordinates (mm): where the widget sits.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "chart": {
            "description": "The chart of the name of the side whose chain holds the edge, as `attached` names it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "faces": {
            "description": "A point on the face continued and one on the other face, in world coordinates (mm): what\n`surface.tspline.continue` takes as `face` to keep or flip it.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "into": {
            "description": "The unit direction from `at` into the face continued, in world coordinates.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "pinned": {
            "description": "Whether the choice is pinned rather than automatic.",
            "type": "boolean"
          },
          "side": {
            "description": "The side whose chain holds the edge, of that chart.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side",
          "at",
          "into",
          "faces",
          "pinned"
        ],
        "type": "object"
      },
      "TsplineSheetSide": {
        "description": "A side of the sheet as attach names it and saves it: a run of chart sides between two corners\nof the sheet, by its lowest chart and that chart's side.",
        "properties": {
          "chart": {
            "description": "The run's lowest chart: 0 on a cage of one chart.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "side": {
            "description": "Its side there: s0, s1, t0 or t1.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side"
        ],
        "type": "object"
      },
      "TsplineSide": {
        "description": "A side of the sheet: a chart side not joined to another.",
        "properties": {
          "chart": {
            "description": "The chart.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "points": {
            "description": "The cage points along it, its parameter rising, as indices into the net's `points`.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "run": {
            "anyOf": [
              {
                "$ref": "#/$defs/TsplineSheetSide"
              },
              {
                "type": "null"
              }
            ],
            "description": "The side of the sheet it lies on, as attach names it: chart sides with the same `run` are\none side of the sheet, attached as one. On a cage of one chart, its own chart and side.\nNull for a side that does not attach yet (a loop round a ring of charts)."
          },
          "side": {
            "description": "Its side: s0, s1, t0 or t1.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side",
          "run",
          "points"
        ],
        "type": "object"
      },
      "TsplineSquare": {
        "description": "A grid square of the cage.",
        "properties": {
          "at": {
            "description": "The parameter point at its middle, `[s, t]` in its chart's parameters: what\n`surface.tspline.split` and `merge` take, as `{chart, at}`.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "chart": {
            "description": "The chart it is in: 0 unless the cage has several.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "outline": {
            "description": "Its outline, as indices into the net's `points` in order round it.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "point": {
            "description": "The surface's point there, in world coordinates (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "star": {
            "description": "The star point in whose rings it lies (the lowest, when several), as an index into the\nnet's `points`: a square of a cluster, which `surface.tspline.split` and `merge` split and\nmerge as the cluster's rings. Null elsewhere.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "at",
          "point",
          "outline",
          "chart",
          "star"
        ],
        "type": "object"
      },
      "TsplineStar": {
        "description": "A star point of the cage: an inner corner where 3, or 5 and more, charts meet.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "point": {
            "description": "Its index into the net's `points`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "valence": {
            "description": "The number of charts round it: the cage lines that leave it.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "point",
          "valence"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A T-spline Surface's control net, in world coordinates.",
    "properties": {
      "attachable": {
        "description": "The bodies a side may attach to: those in the model just before this feature in the\ntimeline, which is what the sheet is built from (a body made after it is not there yet).\nMesh bodies, which have no exact edges, are left out.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "attachable_sketches": {
        "description": "The sketches whose curves a side may attach to, by feature id: those in the model just\nbefore this feature in the timeline (a sketch made after it is not there yet).",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "attached": {
        "description": "The attached sides; for a fill or a replacement every side, each at the highest order of its\nedges (`chain_edges` gives each edge's).",
        "items": {
          "$ref": "#/$defs/TsplineAttached"
        },
        "type": "array"
      },
      "bands": {
        "description": "Each attached side's continuity band, the sides at Tangent or Curvature: how far its change\nof tangent reaches, and a thin band's width, tightest radius and inner edge as built.",
        "items": {
          "$ref": "#/$defs/TsplineBand"
        },
        "type": "array"
      },
      "chain_edges": {
        "description": "Every edge of the attached sides' chains of edges, once each, with the order the side meets\nit at: its own (`own`, set with `surface.tspline.edge_order`), else the side's. None for\nsides along sketch curves.",
        "items": {
          "$ref": "#/$defs/TsplineChainEdge"
        },
        "type": "array"
      },
      "degree": {
        "description": "The degrees along s and t.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "feature": {
        "description": "The feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "fill_continuity": {
        "anyOf": [
          {
            "$ref": "#/$defs/TsplineFillContinuity"
          },
          {
            "type": "null"
          }
        ],
        "description": "How a fill or a replacement meets its edges, as saved: what `surface.tspline.edge_order`\nchanges on it. Null for any other sheet."
      },
      "fill_layout": {
        "anyOf": [
          {
            "$ref": "#/$defs/TsplineFillLayout"
          },
          {
            "type": "null"
          }
        ],
        "description": "A fill's layout as built (its corners and split points, for the editor's markers); null for\na sheet that is not a fill, and where the fill does not build."
      },
      "fill_marks": {
        "description": "A fill's marks on its rim, as saved: what `surface.tspline.mark` changes. Empty for a sheet\nthat is not a fill.",
        "items": {
          "$ref": "#/$defs/TsplineFillMark"
        },
        "type": "array"
      },
      "fill_rim": {
        "description": "A fill's rim edges in the model before it, each as points on its exact curve from its start\nto its end in world coordinates (mm), close enough that the chords between them stay within\n0.01 mm of the edge: where the editor puts and drags marks (`surface.tspline.mark` places\neach on its exact edge). Empty for a sheet that is not a fill; an edge no longer found is\nleft out.",
        "items": {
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
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "flips": {
        "description": "One widget per attached edge with two faces beside it, at G1 and G2: the face it continues.\nEmpty when the sheet does not build.",
        "items": {
          "$ref": "#/$defs/TsplineFlip"
        },
        "type": "array"
      },
      "frame": {
        "description": "The indices of the frame points: hidden control points beyond the cage's edge, which\nfollow the edge points as their mirror images. Picks never take them.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "lines": {
        "description": "The cage's lines, as pairs of indices into `points`.",
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "locked": {
        "description": "Whether each control point is locked: set by an attached side, so a move or a weight change\nmay not take it.",
        "items": {
          "type": "boolean"
        },
        "type": "array"
      },
      "points": {
        "description": "The control points (mm), in the order the saved feature keeps them. With a side attached,\nwhere the sheet shown has them: fitted to the chains as they are now.",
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
      "sides": {
        "description": "The sides of the sheet, chart by chart in the order s0, s1, t0, t1: a cage of one chart has\nits four.",
        "items": {
          "$ref": "#/$defs/TsplineSide"
        },
        "type": "array"
      },
      "squares": {
        "description": "The grid squares of the cage.",
        "items": {
          "$ref": "#/$defs/TsplineSquare"
        },
        "type": "array"
      },
      "stars": {
        "description": "The star points of the cage: none unless it has several charts.",
        "items": {
          "$ref": "#/$defs/TsplineStar"
        },
        "type": "array"
      },
      "weights": {
        "description": "Each control point's weight, in the order of `points`, frame points included: 1 leaves the\nsurface as the points alone shape it, more pulls it towards the point, less loosens it.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "type": "array"
      }
    },
    "required": [
      "feature",
      "degree",
      "points",
      "frame",
      "lines",
      "squares",
      "stars",
      "sides",
      "locked",
      "weights",
      "attached",
      "flips",
      "chain_edges",
      "attachable",
      "attachable_sketches",
      "bands",
      "fill_layout",
      "fill_continuity",
      "fill_marks",
      "fill_rim"
    ],
    "title": "TsplineNet",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
