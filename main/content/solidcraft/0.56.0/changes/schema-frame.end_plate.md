{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "frame.end_plate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-frame.end_plate.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.end_plate.md)

## Native metadata

````json
{
  "input": {
    "$defs": {
      "ChamfersParams": {
        "additionalProperties": false,
        "description": "A plate's chamfers (default 0: none).",
        "properties": {
          "bottom": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The outline's edges on the face against the member."
          },
          "corner": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The four corners, 45°."
          },
          "hole_bottom": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The holes' edges on the face against the member."
          },
          "hole_top": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The holes' edges on the outer face."
          },
          "top": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The outline's edges on the outer face."
          }
        },
        "type": "object"
      },
      "Direction": {
        "oneOf": [
          {
            "const": "outward",
            "description": "Past the end: the frame gets longer by the thickness.",
            "type": "string"
          },
          {
            "const": "inward",
            "description": "Into the member, which is cut back by the thickness.",
            "type": "string"
          }
        ]
      },
      "EndPick": {
        "additionalProperties": false,
        "description": "A member end picked in the view (a face pick, as End Cap's), and its number in the plate names\n(`EP-1.3`).",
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
          "number": {
            "default": null,
            "description": "The end's number; default: one past the highest the type has.",
            "format": "uint32",
            "maximum": 1000000,
            "minimum": 1,
            "type": [
              "integer",
              "null"
            ]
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
      "FacePlateParams": {
        "additionalProperties": false,
        "description": "The face plate: the end plate's fields, its own, and its own slot length.",
        "properties": {
          "chamfer": {
            "anyOf": [
              {
                "$ref": "#/$defs/ChamfersParams"
              },
              {
                "type": "null"
              }
            ]
          },
          "edge_limit": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing\nand the checks (default 0)."
          },
          "hole": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The hole diameter; default: the end plate's."
          },
          "slot": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The slot length, centre to centre (default 0: round holes)."
          },
          "thickness": {
            "$ref": "#/$defs/LengthExpr"
          },
          "x0": {
            "$ref": "#/$defs/LengthExpr"
          },
          "x1": {
            "$ref": "#/$defs/LengthExpr"
          },
          "y0": {
            "$ref": "#/$defs/LengthExpr"
          },
          "y1": {
            "$ref": "#/$defs/LengthExpr"
          }
        },
        "required": [
          "x0",
          "x1",
          "y0",
          "y1",
          "thickness"
        ],
        "type": "object"
      },
      "HoleParams": {
        "additionalProperties": false,
        "description": "A hole's centre on the plates, and whether its slot runs along y.",
        "properties": {
          "vertical": {
            "default": false,
            "type": "boolean"
          },
          "x": {
            "$ref": "#/$defs/LengthExpr"
          },
          "y": {
            "$ref": "#/$defs/LengthExpr"
          }
        },
        "required": [
          "x",
          "y"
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
      "PlateParams": {
        "additionalProperties": false,
        "description": "The end plate: its outline from the profile's centre along its x and y, thickness, hole\ndiameter and chamfers.",
        "properties": {
          "chamfer": {
            "anyOf": [
              {
                "$ref": "#/$defs/ChamfersParams"
              },
              {
                "type": "null"
              }
            ]
          },
          "edge_limit": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The Hole Edge Limit: the least distance from a hole's edge to the plate's edge, for editing\nand the checks (default 0)."
          },
          "hole": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "The hole diameter; default: the bolt's clearance (ISO 273 medium below M12, the bolt + 2 mm from M12)."
          },
          "thickness": {
            "$ref": "#/$defs/LengthExpr"
          },
          "x0": {
            "$ref": "#/$defs/LengthExpr"
          },
          "x1": {
            "$ref": "#/$defs/LengthExpr"
          },
          "y0": {
            "$ref": "#/$defs/LengthExpr"
          },
          "y1": {
            "$ref": "#/$defs/LengthExpr"
          }
        },
        "required": [
          "x0",
          "x1",
          "y0",
          "y1",
          "thickness"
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
      "bolt": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bolt diameter (default 16)."
      },
      "direction": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction"
          },
          {
            "type": "null"
          }
        ],
        "description": "Default inward: the member is cut back by the plates' thickness."
      },
      "face_plate": {
        "anyOf": [
          {
            "$ref": "#/$defs/FacePlateParams"
          },
          {
            "type": "null"
          }
        ],
        "description": "Default: none."
      },
      "faces": {
        "description": "The member ends to fit, each a planar end face of a frame member.",
        "items": {
          "$ref": "#/$defs/EndPick"
        },
        "maxItems": 256,
        "minItems": 1,
        "type": "array"
      },
      "holes": {
        "items": {
          "$ref": "#/$defs/HoleParams"
        },
        "maxItems": 64,
        "type": "array"
      },
      "mark": {
        "default": null,
        "description": "The type's mark (default: the next free `EP-n`).",
        "maxLength": 64,
        "minLength": 1,
        "type": [
          "string",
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
      "plate": {
        "anyOf": [
          {
            "$ref": "#/$defs/PlateParams"
          },
          {
            "type": "null"
          }
        ],
        "description": "Default: the section's bounding box and 20 mm all round, 10 mm thick."
      },
      "slot": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The end plate's slot length, centre to centre (default 0: round holes)."
      }
    },
    "required": [
      "faces"
    ],
    "title": "EndPlateParams",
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
            "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
      "LeftOut": {
        "description": "An end the command left out, by its place in `faces`, and why.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "index",
          "reason"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `frame.end_plate` returns: a feature command's reply, with the ends it left out.",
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
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "left_out": {
        "items": {
          "$ref": "#/$defs/LeftOut"
        },
        "type": "array"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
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
        "description": "An informational message when a hole's start moved to the first face.",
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
      "left_out"
    ],
    "title": "EndPlateResult",
    "type": "object"
  }
}
````

Native metadata comparison only; runtime compatibility is not verified.
