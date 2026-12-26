{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.solid_sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.solid_sweep.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.solid_sweep.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AngleExpr": {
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
        "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
      },
      "AxisDirExpr": {
        "anyOf": [
          {
            "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
            "type": "string"
          },
          {
            "items": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "anyOf": [
                  {
                    "type": "number"
                  },
                  {
                    "$ref": "#/$defs/NumberExpr"
                  }
                ]
              },
              "y": {
                "anyOf": [
                  {
                    "type": "number"
                  },
                  {
                    "$ref": "#/$defs/NumberExpr"
                  }
                ]
              },
              "z": {
                "anyOf": [
                  {
                    "type": "number"
                  },
                  {
                    "$ref": "#/$defs/NumberExpr"
                  }
                ]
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
        "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero, each a number or an expression with no unit such as \"-sin(t)\" (a parameter added as a plain number is a length: \"n / 1 mm\")."
      },
      "FeatureRefList": {
        "anyOf": [
          {
            "description": "A feature by id (a whole number) or by name.",
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          {
            "items": {
              "description": "A feature by id (a whole number) or by name.",
              "minimum": 0,
              "type": [
                "integer",
                "string"
              ]
            },
            "maxItems": 10000,
            "minItems": 0,
            "type": "array"
          }
        ],
        "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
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
      "NumberExpr": {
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
        "description": "A number with no unit, or an expression such as \"k / 2\"."
      },
      "Operation": {
        "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
        "enum": [
          "new",
          "join",
          "cut",
          "intersect",
          "new_body",
          "newbody",
          "new_component",
          "newcomponent",
          "union",
          "add",
          "subtract",
          "difference",
          "intersection"
        ],
        "type": "string"
      },
      "PathList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "properties": {
                    "curve": {
                      "type": "string"
                    },
                    "sketch": {
                      "description": "The sketch the curve is in.",
                      "type": [
                        "number",
                        "string"
                      ]
                    }
                  },
                  "required": [
                    "sketch",
                    "curve"
                  ],
                  "type": "object"
                }
              ]
            },
            "maxItems": 1000,
            "type": "array"
          }
        ],
        "description": "A curve id of the path's sketch, or a list of path entries; an entry is a curve id or {\"sketch\": <sketch>, \"curve\": <id>} for a curve of another sketch."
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
      "SketchRef": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "SolidSweepMotionParam": {
        "description": "How the tool is carried.",
        "oneOf": [
          {
            "const": "path",
            "description": "Along the curves of a sketch, without turning.",
            "type": "string"
          },
          {
            "const": "slide",
            "description": "In a straight line.",
            "type": "string"
          },
          {
            "const": "turn",
            "description": "About an axis, a whole turn at most.",
            "type": "string"
          },
          {
            "const": "screw",
            "description": "About an axis while rising along it.",
            "type": "string"
          }
        ]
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
    "description": "Carry a tool body along a path, a slide, a turn or a screw and make everything it passes\nthrough (its swept volume) a new body, or join, cut or intersect it with bodies.",
    "properties": {
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Turn and screw: the turn, right-handed about the axis; a turn less than a whole one, a\nscrew at most 100 turns."
      },
      "axis": {
        "$ref": "#/$defs/AxisDirExpr",
        "description": "Turn and screw: the axis's direction. Default: Z."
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
      "component_name": {
        "default": null,
        "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…",
        "type": [
          "string",
          "null"
        ]
      },
      "direction": {
        "$ref": "#/$defs/AxisDirExpr",
        "description": "Slide: the direction, `[x, y, z]` of numbers or unitless expressions."
      },
      "distance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Slide: how far."
      },
      "keep_removed": {
        "default": null,
        "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name`. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "motion": {
        "anyOf": [
          {
            "$ref": "#/$defs/SolidSweepMotionParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "How the tool is carried. Default: path."
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "new_component": {
        "default": null,
        "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "operation": {
        "anyOf": [
          {
            "$ref": "#/$defs/Operation"
          },
          {
            "type": "null"
          }
        ],
        "description": "How the swept volume combines with existing bodies. Default: new."
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3",
        "description": "Turn and screw: a point on the axis. Default: the origin."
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
      "path": {
        "$ref": "#/$defs/PathList",
        "description": "Path: the path's curve ids, in order along it. The tool's points follow it from where the\ntool is."
      },
      "path_sketch": {
        "$ref": "#/$defs/SketchRef",
        "description": "Path: the sketch holding the path, by id or name."
      },
      "pitch": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Screw: the rise along the axis per whole turn."
      },
      "target_features": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureRefList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Upstream features whose live created bodies take part in a join, cut or intersect."
      },
      "targets": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies a join, cut or intersect works on; never the tool. Default: the bodies of the\nactive component but the tool."
      },
      "tool": {
        "description": "The body carried. It stays as it is.",
        "type": "string"
      }
    },
    "required": [
      "tool"
    ],
    "title": "SolidSweepParams",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What a feature command returns.",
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
      "ms"
    ],
    "title": "FeatureResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
