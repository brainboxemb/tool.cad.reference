{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "form.revolve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-form.revolve.html"
}

**Added** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

[Current command](../commands/form.revolve.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Direction3": {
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
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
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
      "PointExpr3": {
        "anyOf": [
          {
            "items": {
              "$ref": "#/$defs/LengthExpr"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "$ref": "#/$defs/LengthExpr"
              },
              "y": {
                "$ref": "#/$defs/LengthExpr"
              },
              "z": {
                "$ref": "#/$defs/LengthExpr"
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
        "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
      },
      "RevolveAxis": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "edge"
                  ]
                },
                {
                  "required": [
                    "face"
                  ]
                }
              ]
            },
            "properties": {
              "axis": {
                "enum": [
                  "x",
                  "y"
                ]
              },
              "type": {
                "enum": [
                  "sketch_axis"
                ]
              }
            },
            "required": [
              "type",
              "axis"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "edge"
                  ]
                },
                {
                  "required": [
                    "face"
                  ]
                }
              ]
            },
            "properties": {
              "axis": {
                "enum": [
                  "X",
                  "Y",
                  "Z"
                ]
              },
              "type": {
                "enum": [
                  "world"
                ]
              }
            },
            "required": [
              "type",
              "axis"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "anyOf": [
                    {
                      "required": [
                        "edge"
                      ]
                    },
                    {
                      "required": [
                        "face"
                      ]
                    }
                  ]
                },
                {
                  "properties": {
                    "type": {
                      "enum": [
                        "edge",
                        "face",
                        "sketch_axis",
                        "world"
                      ]
                    }
                  },
                  "required": [
                    "type"
                  ]
                }
              ]
            },
            "properties": {
              "curve": {
                "type": "string"
              },
              "sketch": {
                "$ref": "#/$defs/IdOrName"
              }
            },
            "required": [
              "curve"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "anyOf": [
                    {
                      "required": [
                        "edge"
                      ]
                    },
                    {
                      "required": [
                        "face"
                      ]
                    }
                  ]
                },
                {
                  "properties": {
                    "type": {
                      "enum": [
                        "edge",
                        "face",
                        "sketch_axis",
                        "world"
                      ]
                    }
                  },
                  "required": [
                    "type"
                  ]
                }
              ]
            },
            "properties": {
              "dir": {
                "$ref": "#/$defs/Direction3"
              },
              "origin": {
                "$ref": "#/$defs/PointExpr3"
              }
            },
            "required": [
              "dir"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "type"
              ]
            },
            "properties": {
              "face": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "type"
              ]
            },
            "properties": {
              "edge": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "edge",
                  "face"
                ]
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          }
        ],
        "description": "The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); {\"sketch\"?: an id or name, \"curve\": an id} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; {\"type\": \"world\", \"axis\": X, Y or Z}, as timeline.inspect gives one back; {\"origin\"?: [x, y, z] (numbers or length expressions; default: the world origin), \"dir\": [x, y, z]}, which the revolve follows when parameters change; or an edge or face of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), about whose axis it turns, followed as the model changes."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "One profile of sketch curves or CAD edges, open or closed, turned about an axis in its plane.\nAt most 128 curves or edges in one half-plane beside the axis. The profile may meet the axis\nat its ends, or along one whole side when it is closed; a curve that lies on the axis is the\naxis drawn beside the profile and is left out.",
    "properties": {
      "angle": {
        "description": "Degrees, 0.001..360 either way (360). A positive angle turns a profile drawn in a sketch\nout of the sketch plane towards the side the sketch's normal points, whichever way the\naxis points, as `solid.revolve` does; a profile of CAD edges or 3D sketch curves turns\nright-handed about the axis. 360 closes on itself.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "around": {
        "description": "Segments around the axis, 1..256 (16), and at least 3 for a full turn. A profile that\nmeets the axis takes the next multiple of 8 for a full turn, and of two for each started\nquarter of a partial one. Each segment spans less than a half turn, so a profile off the\naxis takes at least 2 from a half turn up. The cage has at most 1875 faces.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "axis": {
        "anyOf": [
          {
            "$ref": "#/$defs/RevolveAxis"
          },
          {
            "type": "null"
          }
        ],
        "description": "The axis to turn about, as `solid.revolve` takes its own, a construction line of the\nsketch included. A profile drawn in a sketch takes an axis in the sketch's plane. A\nprofile of CAD edges or 3D sketch curves has no such plane: it takes an edge or face, a\nconstruction axis, X, Y, Z, `{sketch, curve}` or `{origin, dir}`. Without an axis, the\nopen Form keeps the one it has. `{origin, dir}` and the point of `{edge|face}` are read in\nthe world, as a new feature's geometry is, and kept in the Form's component. The reply's\n`pipe` gives the picks of edges and faces in the world, and a stated line in that\ncomponent, as the design saves it: in a component placed elsewhere, send no axis to keep\nthe Form's rather than sending that line back."
      },
      "body": {
        "type": [
          "string",
          "null"
        ]
      },
      "caps": {
        "description": "Close both ends of a partial turn of a closed profile (true).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "corner_angle": {
        "description": "The change of direction in degrees above which the profile has a sharp corner, and above\nwhich a profile that leaves the axis makes a pointed tip, 1..180 (30).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "curves": {
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "edges": {
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "regenerate": {
        "default": false,
        "type": "boolean"
      },
      "segments": {
        "description": "Segments along the profile, 1..256 (16), and at least 3 for a closed profile and for one\nthat meets the axis at both ends. Closed ends raise an odd number by one.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "sketch": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetric": {
        "description": "Half of the angle to each side of the profile (false).",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "title": "Revolve",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FinishOptions": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "operation": {
            "type": [
              "string",
              "null"
            ]
          },
          "result": {
            "anyOf": [
              {
                "$ref": "#/$defs/ResultKind"
              },
              {
                "type": "null"
              }
            ],
            "description": "What Finish makes. Kept on the Form itself, not among the staged options."
          },
          "tolerance": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "InterpolateReply": {
        "description": "What an Interpolate did: `interpolate` in the reply of `form.prototype.interpolate` and of its\npreview.",
        "properties": {
          "before": {
            "description": "How far the surface was from the worst of the points before (mm).",
            "format": "double",
            "type": "number"
          },
          "deviation": {
            "description": "The largest distance left between the surface and one of the points (mm), at most 1e-6.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "held": {
            "description": "How many of the given points and their partners are frozen: they stay where they were, and\nthe surface is not solved for them.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "largest_move": {
            "description": "The farthest a control point went (mm).",
            "format": "double",
            "type": "number"
          },
          "moved": {
            "description": "How many control points moved.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "points": {
            "description": "How many points the surface now passes through: the given ones and their symmetry\npartners, without the frozen ones.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "points",
          "held",
          "moved",
          "largest_move",
          "before",
          "deviation"
        ],
        "type": "object"
      },
      "PullClearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/PullMeasured"
          },
          {
            "$ref": "#/$defs/PullNotMeasured"
          }
        ],
        "description": "How the evaluated Form stands against the target after a Pull."
      },
      "PullMeasured": {
        "description": "The part of the Form the pull moves, judged over its whole evaluated surface.",
        "properties": {
          "at": {
            "description": "Where that was measured (mm).",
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "largest_raise": {
            "description": "The largest of those raises (mm); 0 with none.",
            "format": "double",
            "type": "number"
          },
          "looks": {
            "description": "The work spent, of the kernel's limit for one pull.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "minimum": {
            "description": "The smallest signed distance from the target's material measured on the part (mm).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "offset": {
            "description": "The offset asked for (mm).",
            "format": "double",
            "type": "number"
          },
          "raised": {
            "description": "How many pulled points were raised beyond their offset.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "reached": {
            "description": "True only where the offset is proved for every point of the part (`kept`).",
            "type": "boolean"
          },
          "reason": {
            "anyOf": [
              {
                "$ref": "#/$defs/PullReason"
              },
              {
                "type": "null"
              }
            ],
            "description": "Why the verdict is `unproven` or `not_measured`."
          },
          "rest": {
            "anyOf": [
              {
                "$ref": "#/$defs/PullStanding"
              },
              {
                "type": "null"
              }
            ],
            "description": "The rest of the Form, judged the same way; null where the pull moves all of it."
          },
          "rounds": {
            "description": "How often the raise search looked at the whole part.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "tolerance": {
            "description": "How much of the offset (mm) may be missing for `kept`.",
            "format": "double",
            "type": "number"
          },
          "tried": {
            "anyOf": [
              {
                "$ref": "#/$defs/PullTried"
              },
              {
                "type": "null"
              }
            ],
            "description": "Raises that were tried and not kept: with them the offset was still measured to be\nmissed, or one of them would have passed through a surface body (then `minimum` is null)."
          },
          "verdict": {
            "$ref": "#/$defs/PullVerdict"
          }
        },
        "required": [
          "verdict",
          "reached",
          "minimum",
          "at",
          "offset",
          "tolerance",
          "rounds",
          "raised",
          "largest_raise",
          "looks",
          "rest"
        ],
        "type": "object"
      },
      "PullNotMeasured": {
        "description": "A Form whose surface between the points is not measured: one with refinement, Match or a\nForm Surface.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "offset": {
            "description": "The offset asked for (mm).",
            "format": "double",
            "type": "number"
          },
          "reached": {
            "type": "boolean"
          },
          "reason": {
            "$ref": "#/$defs/PullReason"
          },
          "verdict": {
            "$ref": "#/$defs/PullVerdict"
          }
        },
        "required": [
          "verdict",
          "reached",
          "reason",
          "offset"
        ],
        "type": "object"
      },
      "PullReason": {
        "description": "Why a verdict is `unproven` or `not_measured`. `work_limit`: the kernel's work limit for one\npull was reached. `target_surface`: a face of the target has a surface the proof does not\nbound, or no boundary (a whole sphere or torus without a loop). `target_tolerance`: the target's own tolerance is too coarse for the offset's\ntolerance. `side`: the side of the target's material could not be decided at a place.\n`sheet`: a surface body without an offset, which has no side to keep to. `failed`: the kernel\nfailed on the Form or the target. `form_kind`: the Form has refinement, Match or is a Form\nSurface.",
        "enum": [
          "work_limit",
          "target_surface",
          "target_tolerance",
          "side",
          "sheet",
          "failed",
          "form_kind"
        ],
        "type": "string"
      },
      "PullReply": {
        "description": "What a Pull did: `pull` in the reply of `form.prototype.pull` and of its preview.",
        "properties": {
          "clearance": {
            "$ref": "#/$defs/PullClearance",
            "description": "How the evaluated Form stands against the target."
          },
          "distance": {
            "description": "The smallest and the largest signed distance of the pulled points from the target's\nmaterial now (mm); null where one of them could not be measured.",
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
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "largest_move": {
            "description": "The farthest a pulled point went (mm).",
            "format": "double",
            "type": "number"
          },
          "offset": {
            "description": "The offset asked for (mm).",
            "format": "double",
            "type": "number"
          },
          "points": {
            "description": "Where each of them is now (mm), in the order of `vertices`.",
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
          "pulled": {
            "description": "How many points were pulled.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "skipped": {
            "description": "How many selected points stay where they were.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "skipped_points": {
            "description": "Each point that stays, with the reason.",
            "items": {
              "$ref": "#/$defs/PullSkipped"
            },
            "type": "array"
          },
          "vertices": {
            "description": "The pulled Form points, by id.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "vertices",
          "points",
          "pulled",
          "skipped",
          "skipped_points",
          "largest_move",
          "offset",
          "distance",
          "clearance"
        ],
        "type": "object"
      },
      "PullSkip": {
        "description": "Why a selected point was not pulled. `unmeasured`: the target could not be measured there.\n`no_direction`: the Form has no normal there to pull along. `no_crossing`: the line meets no\nface of the target. `occluded`: another face of the target lies in front of the picked ones\nalong the line. `out_of_reach`: it would land farther away than `max_distance`.\n`unclassified`: the kernel could not tell the target's inside from its outside there.\n`touching`: the line only touches the target. `no_normal`: the target has no normal at the\npoint lying on it. `offset_unreachable`: no place at the offset was found (a gap too narrow,\na line along a face, or a way that passes through the target before it comes to the\noffset: the place found lies behind a thin part of it). `across_sheet`: the place at the offset lies across a surface body, so the point\nwould change sides. `mirror_plane`: the point lies on the Form's mirror plane and stays on\nit, and its place at the offset is straight off the plane, so the plane lets it go nowhere\n(a point the plane lets go part of its way is pulled that far, and `distance` tells how far\nfrom the target the pulled points are). `locked`: a point of a Form Surface's\nfixed rim. `frozen`: a frozen point, which edits leave where it is; unfreeze it to pull it.",
        "enum": [
          "unmeasured",
          "no_direction",
          "no_crossing",
          "occluded",
          "out_of_reach",
          "unclassified",
          "touching",
          "no_normal",
          "offset_unreachable",
          "across_sheet",
          "mirror_plane",
          "locked",
          "frozen"
        ],
        "type": "string"
      },
      "PullSkipped": {
        "description": "A selected point a Pull left where it was.",
        "properties": {
          "distance": {
            "description": "With `offset_unreachable`: the signed distance from the target's material (mm) where the\npoint came nearest the offset; left out where its way passes through the target before\nit comes to the offset.",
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
          "reason": {
            "$ref": "#/$defs/PullSkip"
          },
          "vertex": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "vertex",
          "reason"
        ],
        "type": "object"
      },
      "PullStanding": {
        "description": "How a part of the Form stands against the target.",
        "properties": {
          "at": {
            "description": "Where that was measured (mm).",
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "minimum": {
            "description": "The smallest signed distance from the target's material measured on the part (mm).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "reached": {
            "description": "True only where the offset is proved for every point of the part (`kept`).",
            "type": "boolean"
          },
          "reason": {
            "anyOf": [
              {
                "$ref": "#/$defs/PullReason"
              },
              {
                "type": "null"
              }
            ],
            "description": "Why the verdict is `unproven` or `not_measured`."
          },
          "verdict": {
            "$ref": "#/$defs/PullVerdict"
          }
        },
        "required": [
          "verdict",
          "reached",
          "minimum",
          "at"
        ],
        "type": "object"
      },
      "PullTried": {
        "description": "Raises a Pull tried and did not keep.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "largest_raise": {
            "description": "The largest of them (mm).",
            "format": "double",
            "type": "number"
          },
          "minimum": {
            "description": "The smallest distance measured with them (mm); null where they were not made, because\none of them would have passed through a surface body.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "minimum",
          "largest_raise"
        ],
        "type": "object"
      },
      "PullVerdict": {
        "description": "`kept` is proved for the whole part, `broken` is measured at `at`; `unproven` is neither;\n`not_measured` where there is nothing to prove against.",
        "enum": [
          "kept",
          "broken",
          "unproven",
          "not_measured"
        ],
        "type": "string"
      },
      "ResultKind": {
        "description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.",
        "enum": [
          "solid",
          "surface"
        ],
        "type": "string"
      },
      "WeldReply": {
        "description": "What a Weld within a distance joined: `weld` in the reply of `form.prototype.topology` and\n`form.prototype.weld`, and of their previews. `points` points became `into` points.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "into": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "points": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "points",
          "into"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "active": {
        "type": "boolean"
      },
      "consumed_features": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "edge_creases": true,
      "editing_feature": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "faces": {
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "finish_options": {
        "anyOf": [
          {
            "$ref": "#/$defs/FinishOptions"
          },
          {
            "type": "null"
          }
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frozen": {
        "description": "Frozen points: logical point IDs that edits leave where they are.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "hierarchy": true,
      "imported": true,
      "interpolate": {
        "anyOf": [
          {
            "$ref": "#/$defs/InterpolateReply"
          },
          {
            "type": "null"
          }
        ],
        "description": "What Interpolate did, in its own reply and in its preview's: how many points the surface\nnow passes through, how far they moved and what is left."
      },
      "isolated": {
        "description": "Only the active Form is shown while sculpting.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "levels": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "loop_seams": {
        "description": "Logical seam edges created by base cage Insert Loop.",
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
        "type": [
          "array",
          "null"
        ]
      },
      "make_circular": {
        "description": "What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved,\nlargest_move, mismatched, deviation."
      },
      "make_symmetric": {
        "description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."
      },
      "match_report": true,
      "matching": true,
      "parameters": true,
      "parts": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "pipe": true,
      "pipe_segments": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "placement": true,
      "points": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "profile": true,
      "pull": {
        "anyOf": [
          {
            "$ref": "#/$defs/PullReply"
          },
          {
            "type": "null"
          }
        ],
        "description": "What Pull did, in its own reply and in its preview's: the points it moved and left, and\nwhether the evaluated Form keeps the offset."
      },
      "redo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "repair": {
        "description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).",
        "type": [
          "string",
          "null"
        ]
      },
      "result": {
        "anyOf": [
          {
            "$ref": "#/$defs/ResultKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "What Finish makes, solid or surface; null for a Form saved before the choice (a closed\ncage makes a solid, an open one a surface)."
      },
      "revision": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetry": {
        "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with circular symmetry and a mirror about another plane, an offset one included.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetry_axis": {
        "description": "The axis of circular symmetry: {origin, dir, sectors}, origin and dir in the editor's frame\n(mm); absent with a mirror or symmetry off."
      },
      "symmetry_off": {
        "description": "true when this Weld or Unweld, or its preview, turned symmetry off because the result can't\nkeep it; absent otherwise.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "symmetry_plane": {
        "description": "The mirror plane whenever the Form is mirrored (not with circular symmetry): {origin,\nnormal} in mm in the editor's frame."
      },
      "tool_preview": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "triangles": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "undo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "vertex_creases": true,
      "weld": {
        "anyOf": [
          {
            "$ref": "#/$defs/WeldReply"
          },
          {
            "type": "null"
          }
        ],
        "description": "What a Weld within a distance joined, in its own reply and in its preview's."
      }
    },
    "required": [
      "active"
    ],
    "title": "Reply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
