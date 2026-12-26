{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "frame.joint_plate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-frame.joint_plate.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.joint_plate.md)

## Native metadata

````json
{
  "input": {
    "$defs": {
      "Edges": {
        "enum": [
          "straight",
          "arc"
        ],
        "type": "string"
      },
      "FacePick": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "type": "string"
          },
          "face": {
            "$ref": "#/$defs/Point3"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "path": {
            "default": null,
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 64,
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "face",
          "body",
          "index"
        ],
        "type": "object"
      },
      "JointPick": {
        "additionalProperties": false,
        "description": "A joint: the face the plate lies on and the members meeting there.",
        "properties": {
          "face": {
            "$ref": "#/$defs/FacePick",
            "description": "A planar face of one of the members, on the side the plate goes."
          },
          "members": {
            "items": {
              "$ref": "#/$defs/MemberPick"
            },
            "maxItems": 6,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "face",
          "members"
        ],
        "type": "object"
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
      "Lines": {
        "enum": [
          "none",
          "one",
          "two"
        ],
        "type": "string"
      },
      "MemberPick": {
        "additionalProperties": false,
        "description": "A member meeting at a joint.",
        "properties": {
          "body": {
            "description": "The member's body: a body a Frame Member made.",
            "type": "string"
          },
          "reach": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "This member's own reach, when it isn't the feature's."
          }
        },
        "required": [
          "body"
        ],
        "type": "object"
      },
      "Pattern": {
        "enum": [
          "opposite",
          "staggered"
        ],
        "type": "string"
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
      "Sides": {
        "enum": [
          "one",
          "both"
        ],
        "type": "string"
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
    "description": "The keys `features::add_feature` reads for every feature command, whatever else it takes:\nthe feature's name, the new bodies' names and the bodies taking part. A feature command's\nparameters include it with\n\n```ignore\n#[serde(flatten, deserialize_with = \"feature_common\")]\npub common: FeatureCommon,\n```\n\nTwo keys `add_feature` also reads aren't here. `targets` it reads only for primitives; the\nother commands that read it are the ones that combine bodies. `operation` it reads for every\nfeature (a cut where the active component has no bodies takes part in all of them), but only\nthe commands that combine bodies take one; those declare it with their own type\n([`OperationParam`] or [`ExtrudeOperation`]), and for the rest it is a caller's mistake.",
    "properties": {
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
      "cutback": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "edge_distance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "edges": {
        "$ref": "#/$defs/Edges"
      },
      "end_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "fit_holes": {
        "default": null,
        "description": "Fit each member's reach to this many holes (with hole lines) instead.",
        "format": "uint32",
        "maximum": 60,
        "minimum": 1,
        "type": [
          "integer",
          "null"
        ]
      },
      "gauge": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "hole_diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "joints": {
        "items": {
          "$ref": "#/$defs/JointPick"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
      },
      "lines": {
        "$ref": "#/$defs/Lines"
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
      },
      "pattern": {
        "$ref": "#/$defs/Pattern"
      },
      "pitch": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "reach": {
        "$ref": "#/$defs/LengthExpr",
        "description": "How far the plate runs along each member from the joint."
      },
      "setback": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "sides": {
        "$ref": "#/$defs/Sides"
      },
      "thickness": {
        "$ref": "#/$defs/LengthExpr"
      }
    },
    "required": [
      "joints",
      "reach",
      "thickness"
    ],
    "title": "JointPlateParams",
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
````

Native metadata comparison only; runtime compatibility is not verified.
