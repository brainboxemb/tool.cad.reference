{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.make_circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-form.prototype.make_circular.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.make_circular.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AxisLine": {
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
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "axis",
                  "datum"
                ]
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          }
        ],
        "description": "An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, a construction or origin axis as saved ({\"type\": \"axis\", \"feature\"} or {\"type\": \"datum\", …}), or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
      },
      "CircularKeep": {
        "description": "What Make Circular keeps.",
        "oneOf": [
          {
            "const": "average",
            "description": "Each group of turned copies meets at its mean.",
            "type": "string"
          },
          {
            "const": "sector",
            "description": "The sector centred on `sector_point` keeps its shape and is copied around.",
            "type": "string"
          }
        ]
      },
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "axis": {
        "description": "One of the Form's own axes through its origin: 0 (X), 1 (Y), 2 (Z). Give this or `line`.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "keep": {
        "$ref": "#/$defs/CircularKeep"
      },
      "line": {
        "anyOf": [
          {
            "$ref": "#/$defs/AxisLine"
          },
          {
            "type": "null"
          }
        ],
        "description": "Any other axis: X, Y or Z of the active component, a construction axis by name,\n{origin?, dir} in design coordinates, or a straight or circular edge or round face picked\non a body."
      },
      "sector_point": {
        "description": "A Form point (control id) off the axis whose sector is kept; required with keep `sector`.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "sectors": {
        "description": "Number of equal sectors around the axis, 2..64.",
        "format": "uint",
        "maximum": 64,
        "minimum": 2,
        "type": "integer"
      },
      "tolerance": {
        "description": "In mm (0.01): the report counts differences larger than this. It changes nothing else.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "sectors"
    ],
    "title": "MakeCircular",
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
      "vertex_creases": true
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
