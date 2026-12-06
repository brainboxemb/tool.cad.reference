{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "route.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-route.check.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/route.check.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "JointRef": {
        "description": "A joint's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "JointValue": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "type": "string"
          }
        ],
        "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
      },
      "PartRef": {
        "description": "An occurrence's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "RouteAnchorParam": {
        "additionalProperties": false,
        "description": "One anchor of a route: a point on a part, as Motion Trace's `occurrence` and `point`.",
        "properties": {
          "occurrence": {
            "anyOf": [
              {
                "type": [
                  "number",
                  "string"
                ]
              },
              {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              }
            ],
            "description": "The part the point is on: an occurrence's id (a number) or name (0 or \"root\": the root), at its first placement, or an occurrence path of ids (one instance inside sub-assemblies, at most 64)."
          },
          "point": {
            "anyOf": [
              {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              {
                "properties": {
                  "x": {
                    "type": "number"
                  },
                  "y": {
                    "type": "number"
                  },
                  "z": {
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
            "description": "The traced point, in world coordinates (mm) where the parts are placed now: [x, y, z] or {x, y, z}, smaller than 1e7 mm from the origin."
          },
          "radius": {
            "default": null,
            "description": "The smallest bend radius this anchor's bend allows, in mm (above 0). Default: `radius`.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "round": {
            "default": false,
            "description": "Whether the cable may round past this corner at its radius, instead of passing through\nit. Only a corner between two spans can be rounded: the first and last anchors are the\ncable's ends. Default: the cable passes through.",
            "type": "boolean"
          }
        },
        "required": [
          "occurrence",
          "point"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Check a cable, hose or wire route along a motion, on a copy: the design is not changed.",
    "properties": {
      "against": {
        "description": "With `od`: the parts the tube is checked against, each with everything below it. Give it\nwith `od`, or leave both out.",
        "items": {
          "$ref": "#/$defs/PartRef"
        },
        "type": "array"
      },
      "anchors": {
        "description": "The route's anchors, in order along it: 2 to 64.",
        "items": {
          "$ref": "#/$defs/RouteAnchorParam"
        },
        "type": "array"
      },
      "budget_s": {
        "default": null,
        "description": "With `od`: seconds the clearance check runs for, at most a day. Past them it stops with\nwhat it found, and the reply says where. Default: a work budget.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "cut_length": {
        "default": null,
        "description": "The length the cable is cut to, in mm (above 0). With it, the spare length at every pose\nis reported, and the deepest slack loop a span forms with it.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "from": {
        "$ref": "#/$defs/JointValue",
        "description": "With `joint`: the value the motion starts at."
      },
      "index": {
        "default": null,
        "description": "With `joint`: which of its values is driven (0 for a revolute's angle), below the joint's\nvalue count. Default: 0.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "joint": {
        "$ref": "#/$defs/JointRef",
        "description": "The joint to drive, with `from` and `to`."
      },
      "od": {
        "default": null,
        "description": "The cable's outside diameter, in mm (above 0). With it, the tube around the route is\nchecked against the parts `against` lists. The parts the route's anchors sit on usually\nstay out of that list: the cable passes through their glands.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "radius": {
        "default": null,
        "description": "The smallest bend radius every anchor without its own allows, in mm (above 0).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "samples": {
        "description": "How many points the motion is sampled at: 2 to 500 (a fraction rounds). Default: the study's steps + 1, or 100 for a joint.",
        "maximum": 500.0,
        "minimum": 2,
        "type": "number"
      },
      "study": {
        "description": "The motion study, by id (a number) or name. A number is looked up as an id first, text as a name first.",
        "type": [
          "number",
          "string"
        ]
      },
      "to": {
        "$ref": "#/$defs/JointValue",
        "description": "With `joint`: the value the motion ends at."
      }
    },
    "required": [
      "anchors"
    ],
    "title": "RouteCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ContactStop": {
        "description": "Where contact stopped the joints: two parts touched.",
        "properties": {
          "a": {
            "description": "The two parts, by name.",
            "type": "string"
          },
          "b": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "How far the joints got towards the values asked for, from 0 to 1.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "a",
          "b",
          "fraction"
        ],
        "type": "object"
      },
      "LoopStop": {
        "description": "Where a closed loop of joints could no longer close.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "How far the joints got towards the values asked for, from 0 to 1.",
            "format": "double",
            "type": "number"
          },
          "joint": {
            "description": "The joint whose loop opens first, by name.",
            "type": "string"
          }
        },
        "required": [
          "joint",
          "fraction"
        ],
        "type": "object"
      },
      "RouteClearance": {
        "description": "Sampled clearance between the straight-span tube and the chosen parts. With `od` given the\nreport is always present. Without a measurement it omits the gap, pose, part and point.",
        "properties": {
          "at": {
            "description": "The nearest point on that part, world, in mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": [
              "array",
              "null"
            ]
          },
          "at_sample": {
            "description": "The pose of the smallest gap.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "min_mm": {
            "description": "The smallest sampled surface gap in mm, less the tube and part chord tolerances and\nclamped to zero. A positive gap does not rule out a clash between samples, at a rounded\nbend or slack loop, or when one closed surface lies entirely inside the other.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "part": {
            "description": "The part the tube came nearest to, by name.",
            "type": [
              "string",
              "null"
            ]
          },
          "stopped_at": {
            "description": "The first sample skipped due to the work or time budget, if the budget ran out.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "RouteLength": {
        "description": "The route's length over the motion.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_mm": {
            "description": "The largest length the route needs, in mm.",
            "format": "double",
            "type": "number"
          },
          "min_mm": {
            "description": "The smallest length the route needs, in mm.",
            "format": "double",
            "type": "number"
          },
          "swing_mm": {
            "description": "How much the needed length changes over the motion, in mm: max − min, what every cycle\nflexes the cable by.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "min_mm",
          "max_mm",
          "swing_mm"
        ],
        "type": "object"
      },
      "RoutePose": {
        "description": "A pose of the motion, by its sample, with the route's length there.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "length_mm": {
            "description": "The route's length there, in mm.",
            "format": "double",
            "type": "number"
          },
          "sample": {
            "description": "The sample, 0 first.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "sample",
          "length_mm"
        ],
        "type": "object"
      },
      "RouteRounded": {
        "description": "The corners `round` marks, at every pose the motion reached: whether their tangent arcs\nfit on the spans, and the centreline length with them rounded. The samples cover the\nposes the motion reached: one that stopped short ends at the pose where it stopped, which\nis not necessarily the pose asked for.",
        "properties": {
          "corners": {
            "description": "The anchors marked `round`, by their place in `anchors`.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "length": {
            "anyOf": [
              {
                "$ref": "#/$defs/RouteLength"
              },
              {
                "type": "null"
              }
            ],
            "description": "The rounded length's envelope, present only when the arcs fit at every pose reached."
          },
          "samples": {
            "description": "One entry per pose the motion reached, in order.",
            "items": {
              "$ref": "#/$defs/RouteRoundedSample"
            },
            "type": "array"
          }
        },
        "required": [
          "corners",
          "samples"
        ],
        "type": "object"
      },
      "RouteRoundedSample": {
        "description": "One pose's rounding of the corners `round` marks.",
        "oneOf": [
          {
            "description": "The arcs fit. `length_mm` is the centreline length with the corners rounded, at the\nradii given: not the cable's required cut length, and not a promise that the whole\ncable meets its bend limit where a corner is left unrounded.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "length_mm": {
                "description": "The centreline length with the rounded corners, in mm.",
                "format": "double",
                "type": "number"
              },
              "result": {
                "const": "fits",
                "type": "string"
              },
              "sample": {
                "description": "The pose, as `lengths_mm` numbers them.",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "result",
              "sample",
              "length_mm"
            ],
            "type": "object"
          },
          {
            "description": "A span is short of the straight the arcs take from its two ends.",
            "properties": {
              "deficit_mm": {
                "description": "How much the span is short, in mm.",
                "format": "double",
                "type": "number"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "result": {
                "const": "short_span",
                "type": "string"
              },
              "sample": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "span": {
                "description": "The span: the anchors `span` and `span` + 1.",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "result",
              "sample",
              "span",
              "deficit_mm"
            ],
            "type": "object"
          },
          {
            "description": "A corner cannot be rounded at all.",
            "properties": {
              "corner": {
                "description": "The anchor, by its place in `anchors`.",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "reason": {
                "$ref": "#/$defs/RouteUnrounded"
              },
              "result": {
                "const": "unrounded_corner",
                "type": "string"
              },
              "sample": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "result",
              "sample",
              "corner",
              "reason"
            ],
            "type": "object"
          },
          {
            "description": "The numbers cannot settle a span: its straight is within their tolerance of what the\narcs need, so the arcs may just fit, or be short by less than that.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "result": {
                "const": "unresolved_span",
                "type": "string"
              },
              "sample": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "span": {
                "description": "The span: the anchors `span` and `span` + 1.",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "within_mm": {
                "description": "How close the span's straight is to what the arcs need, at most: the tolerance\nthe numbers settle the span at — the lengths' rounding, plus the arcs' own\nerror where a turn near a fold-back magnifies it — in mm.",
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "result",
              "sample",
              "span",
              "within_mm"
            ],
            "type": "object"
          },
          {
            "description": "The numbers cannot settle a corner's turn.",
            "properties": {
              "corner": {
                "description": "The anchor, by its place in `anchors`.",
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "reason": {
                "$ref": "#/$defs/RouteUnresolved"
              },
              "result": {
                "const": "unresolved_corner",
                "type": "string"
              },
              "sample": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "result",
              "sample",
              "corner",
              "reason"
            ],
            "type": "object"
          }
        ]
      },
      "RouteSlackLoop": {
        "description": "The deepest slack loop the spare length of a `cut_length` cable can form.",
        "properties": {
          "at_sample": {
            "description": "The pose the loop is deepest at.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "depth_mm": {
            "description": "How far the loop reaches from the span's line, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "span": {
            "description": "The span the loop is deepest on: the anchors `span` and `span` + 1.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "span",
          "at_sample",
          "depth_mm"
        ],
        "type": "object"
      },
      "RouteTurn": {
        "description": "The turn at one anchor the route bends through.",
        "properties": {
          "anchor": {
            "description": "The anchor, by its place in `anchors` (0 first).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "arc_mm": {
            "description": "The length of the bend's arc at `radius_mm`, in mm, or `null` with it.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "at_sample": {
            "description": "The sample where that largest turn is.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "bulge_mm": {
            "description": "The bend's sagitta: how far the arc dips from the chord joining its ends, in mm — how\nmuch the bend cuts inside the polyline corner — or `null` with it.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_deg": {
            "description": "The largest turn the route makes at the anchor over the motion, in degrees: the change of\ntravel direction, 0 for a route that runs straight through, 180 for one that folds back.",
            "format": "double",
            "type": "number"
          },
          "radius_mm": {
            "description": "The bend radius the anchor allows, in mm, or `null`: none was given.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "anchor",
          "max_deg",
          "at_sample"
        ],
        "type": "object"
      },
      "RouteUnresolved": {
        "description": "Why a corner's turn cannot be settled.",
        "oneOf": [
          {
            "const": "reversal",
            "description": "The turn is too close to a fold-back for the numbers to read.",
            "type": "string"
          },
          {
            "const": "coincident",
            "description": "The anchors are too close, at the pose's size, to tell a short span from none.",
            "type": "string"
          }
        ]
      },
      "RouteUnrounded": {
        "description": "Why a corner cannot be rounded.",
        "oneOf": [
          {
            "const": "fold_back",
            "description": "The route folds straight back at the anchor: no arc rounds a reversal.",
            "type": "string"
          },
          {
            "const": "coincident",
            "description": "The anchor sits on its neighbour: there is no span to round.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `route.check` returns.",
    "properties": {
      "anchors": {
        "description": "How many anchors the route lists.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/RouteClearance"
          },
          {
            "type": "null"
          }
        ],
        "description": "With `od`: the tube's clearance to the parts `against` lists."
      },
      "excess_mm": {
        "description": "With `cut_length`: the spare length at every sample, in mm (negative: the cable cannot\nreach that far).",
        "items": {
          "format": "double",
          "type": "number"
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
      "length": {
        "$ref": "#/$defs/RouteLength",
        "description": "The route's length envelope over the motion."
      },
      "lengths_mm": {
        "description": "The route's length at every sample, in mm.",
        "items": {
          "format": "double",
          "type": "number"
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
      "rounded": {
        "anyOf": [
          {
            "$ref": "#/$defs/RouteRounded"
          },
          {
            "type": "null"
          }
        ],
        "description": "With a `round` anchor: the corners it marks, at every pose the motion reached —\nwhether their arcs fit on the spans, and the centreline length with them rounded. The\npolyline report above is unchanged."
      },
      "samples": {
        "description": "How many samples were taken.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "shortest": {
        "$ref": "#/$defs/RoutePose",
        "description": "The pose where the route is shortest."
      },
      "slack_loop": {
        "anyOf": [
          {
            "$ref": "#/$defs/RouteSlackLoop"
          },
          {
            "type": "null"
          }
        ],
        "description": "With `cut_length`: the deepest slack loop any span forms at any pose, every span checked\nas if it held all the spare length (the worst case), or `null`: no spare length anywhere."
      },
      "stopped_at": {
        "description": "The sample where the motion stopped short, or `null`: the check ends there.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "stopped_by_contact": {
        "anyOf": [
          {
            "$ref": "#/$defs/ContactStop"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where contact stopped the joints, or `null`."
      },
      "stopped_by_loop": {
        "anyOf": [
          {
            "$ref": "#/$defs/LoopStop"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where a loop stopped the joints, or `null`."
      },
      "turns": {
        "description": "The turn at each anchor the route bends through: every anchor but the first and last.",
        "items": {
          "$ref": "#/$defs/RouteTurn"
        },
        "type": "array"
      },
      "worst": {
        "$ref": "#/$defs/RoutePose",
        "description": "The pose where the route is longest."
      }
    },
    "required": [
      "anchors",
      "samples",
      "lengths_mm",
      "length",
      "worst",
      "shortest",
      "turns",
      "stopped_at",
      "stopped_by_loop",
      "stopped_by_contact"
    ],
    "title": "RouteChecked",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
