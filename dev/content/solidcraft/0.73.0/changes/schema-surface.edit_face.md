{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.edit_face — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.edit_face.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.edit_face.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "EditFacePick": {
        "description": "The face to edit: a point on it, or {\"name\": face name} (model.faces).",
        "oneOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "additionalProperties": false,
            "properties": {
              "name": {
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          }
        ]
      },
      "EditLocks": {
        "additionalProperties": false,
        "description": "What each side of the face keeps: free (moves with the edit), g0 (its edge stays), g1 (and the tangent across it), g2 (and the curvature). u_min is the side at net row 0.",
        "properties": {
          "u_max": {
            "default": "free",
            "enum": [
              "free",
              "g0",
              "g1",
              "g2",
              null
            ]
          },
          "u_min": {
            "default": "free",
            "enum": [
              "free",
              "g0",
              "g1",
              "g2",
              null
            ]
          },
          "v_max": {
            "default": "free",
            "enum": [
              "free",
              "g0",
              "g1",
              "g2",
              null
            ]
          },
          "v_min": {
            "default": "free",
            "enum": [
              "free",
              "g0",
              "g1",
              "g2",
              null
            ]
          }
        },
        "type": [
          "object",
          "null"
        ]
      },
      "EditMoves": {
        "description": "The control points moved: one point, a whole row or column, or a region of the face's net (inspect.control_net), and its displacement, in the body's frame. A point in two moves takes both. A displacement given as text is kept as length expressions and follows the design's parameters.",
        "items": {
          "oneOf": [
            {
              "additionalProperties": false,
              "description": "One point: its u and v index.",
              "properties": {
                "at": {
                  "items": {
                    "minimum": 0,
                    "type": "integer"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "by": {
                  "$ref": "#/$defs/PointExpr3"
                },
                "falloff": {
                  "additionalProperties": false,
                  "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                  "properties": {
                    "radius": {
                      "description": "The most steps from a picked point.",
                      "maximum": 4096,
                      "minimum": 0,
                      "type": "integer"
                    },
                    "shape": {
                      "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                      "enum": [
                        "smooth",
                        "linear",
                        null
                      ]
                    }
                  },
                  "required": [
                    "radius"
                  ],
                  "type": [
                    "object",
                    "null"
                  ]
                }
              },
              "required": [
                "at",
                "by"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Every point of one u index.",
              "properties": {
                "by": {
                  "$ref": "#/$defs/PointExpr3"
                },
                "falloff": {
                  "additionalProperties": false,
                  "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                  "properties": {
                    "radius": {
                      "description": "The most steps from a picked point.",
                      "maximum": 4096,
                      "minimum": 0,
                      "type": "integer"
                    },
                    "shape": {
                      "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                      "enum": [
                        "smooth",
                        "linear",
                        null
                      ]
                    }
                  },
                  "required": [
                    "radius"
                  ],
                  "type": [
                    "object",
                    "null"
                  ]
                },
                "row": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "row",
                "by"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Every point of one v index.",
              "properties": {
                "by": {
                  "$ref": "#/$defs/PointExpr3"
                },
                "column": {
                  "minimum": 0,
                  "type": "integer"
                },
                "falloff": {
                  "additionalProperties": false,
                  "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                  "properties": {
                    "radius": {
                      "description": "The most steps from a picked point.",
                      "maximum": 4096,
                      "minimum": 0,
                      "type": "integer"
                    },
                    "shape": {
                      "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                      "enum": [
                        "smooth",
                        "linear",
                        null
                      ]
                    }
                  },
                  "required": [
                    "radius"
                  ],
                  "type": [
                    "object",
                    "null"
                  ]
                }
              },
              "required": [
                "column",
                "by"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "description": "Every point between two corners, both included, by index: it does not go on over a closed face's seam.",
              "properties": {
                "by": {
                  "$ref": "#/$defs/PointExpr3"
                },
                "falloff": {
                  "additionalProperties": false,
                  "description": "The points around the picked ones move too, less at each step on the net, to none past `radius` steps. A side held by a lock stays.",
                  "properties": {
                    "radius": {
                      "description": "The most steps from a picked point.",
                      "maximum": 4096,
                      "minimum": 0,
                      "type": "integer"
                    },
                    "shape": {
                      "description": "smooth (default) is flat at the picked points and at the end, linear goes straight down.",
                      "enum": [
                        "smooth",
                        "linear",
                        null
                      ]
                    }
                  },
                  "required": [
                    "radius"
                  ],
                  "type": [
                    "object",
                    "null"
                  ]
                },
                "region": {
                  "items": {
                    "items": {
                      "minimum": 0,
                      "type": "integer"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                }
              },
              "required": [
                "region",
                "by"
              ],
              "type": "object"
            }
          ]
        },
        "maxItems": 4096,
        "minItems": 1,
        "type": "array"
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
    "description": "Edit one B-spline face of a body in place: the control points `moves` names moved, kept as an\noffset field over the face and added again whenever the design is evaluated, so the edit\nfollows the face through upstream changes. Analytic faces are refused (not supported yet). One\nundo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body the face is on; else the body the pick finds.",
        "minLength": 1,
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
      "face": {
        "$ref": "#/$defs/EditFacePick"
      },
      "freeform": {
        "default": null,
        "description": "Convert to freeform: edit an analytic face (plane, cylinder, cone, sphere, torus) on its\nexact NURBS form, which the face then keeps. Without it such a face is refused.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "locks": {
        "anyOf": [
          {
            "$ref": "#/$defs/EditLocks"
          },
          {
            "type": "null"
          }
        ]
      },
      "moves": {
        "$ref": "#/$defs/EditMoves"
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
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
      }
    },
    "required": [
      "face",
      "moves"
    ],
    "title": "EditFaceParams",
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
      "Uv": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "v": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `surface.edit_face` returns: [`FeatureResult`]'s fields, plus the face edited and the\nfield kept.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body": {
        "description": "The body edited.",
        "type": "string"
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
      "count": {
        "$ref": "#/$defs/Uv"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "degree": {
        "$ref": "#/$defs/Uv",
        "description": "The field's degree and number of points along u and v: the face's net when it was made."
      },
      "error": {
        "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "description": "The face's index in the body (the same before and after).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "face_name": {
        "description": "The face's persistent name (`model.faces`), when it has one.",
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
      "largest_move_mm": {
        "description": "The largest displacement of a field point, in mm.",
        "format": "double",
        "type": "number"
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
      "body",
      "face",
      "face_name",
      "degree",
      "count",
      "largest_move_mm"
    ],
    "title": "EditFaceResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
