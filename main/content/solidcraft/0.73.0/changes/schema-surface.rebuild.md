{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.rebuild — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.rebuild.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.rebuild.md)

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
      "RebuildFaces": {
        "description": "The faces to rebuild: points on them, or {\"name\": face name} (model.faces).",
        "items": {
          "oneOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "additionalProperties": false,
              "properties": {
                "name": {
                  "maxLength": 512,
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
        "maxItems": 4096,
        "minItems": 1,
        "type": "array"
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
    "description": "Rebuild the B-spline faces of one body: each face's surface refitted to `degree` and `spans`\nalong u and v, its edges and trim kept, and refused unless the new face stays within\n`tolerance` of the old one by the kernel's certified bound. One undo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body the faces are on; else the body the picks find (all on one body).",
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
      "continuity": {
        "default": null,
        "description": "What the faces beside a rebuilt face keep with it: `keep` (default) or `g0`.",
        "enum": [
          "keep",
          "g0",
          null
        ]
      },
      "degree": {
        "additionalProperties": false,
        "description": "The degree along u and along v: 1 (straight) to 16.",
        "properties": {
          "u": {
            "maximum": 16,
            "minimum": 1,
            "type": "integer"
          },
          "v": {
            "maximum": 16,
            "minimum": 1,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "faces": {
        "$ref": "#/$defs/RebuildFaces"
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
      "spans": {
        "additionalProperties": false,
        "description": "The spans along u and along v, each of one length over the face's parameter box: at least 1, and spans plus degree at most 4096 each way.",
        "properties": {
          "u": {
            "maximum": 4096,
            "minimum": 1,
            "type": "integer"
          },
          "v": {
            "maximum": 4096,
            "minimum": 1,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "tolerance": {
        "$ref": "#/$defs/LengthExpr",
        "description": "How far a rebuilt face may move from the old one at any point: a length, a bare number in\nthe design's unit, greater than 0 and at most 100 mm (inspect.control_net_check's presets:\nprint 0.2 mm, machine 0.05 mm)."
      }
    },
    "required": [
      "faces",
      "degree",
      "spans",
      "tolerance"
    ],
    "title": "RebuildParams",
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
      "RebuiltEdge": {
        "description": "One edge of a rebuilt face.",
        "properties": {
          "angle_after_deg": {
            "description": "The largest angle between the normals of its two uses after the rebuild, in degrees, at the\nstations measured along it, with either continuity: the two faces of an edge between two\nfaces, or the two sides of a closed face's seam. Null for a free edge (one use), or one no\nstation measured.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "edge": {
            "description": "The edge's index in the body's record.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "kind": {
            "description": "How it went into the result: `free` (an open edge of a sheet), `seam` (a closed face's own\nseam), `inner` (between two rebuilt faces), `followed` (the face beside it took the new\nboundary) or `held` (the new net holds it where it was).",
            "type": "string"
          },
          "moved_at_most_mm": {
            "description": "The farthest the faces' boundary along the edge can have moved, in mm (0 where it was\nheld); the edge's stored curve moved at most that plus its tolerance before the rebuild.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "edge",
          "kind",
          "moved_at_most_mm",
          "angle_after_deg"
        ],
        "type": "object"
      },
      "RebuiltFace": {
        "description": "One rebuilt face.",
        "properties": {
          "after": {
            "$ref": "#/$defs/RebuiltNet"
          },
          "area_mm2_after": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "area_mm2_before": {
            "description": "The face's exact area before and after, in mm²; null where the kernel gives none.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "before": {
            "$ref": "#/$defs/RebuiltNet"
          },
          "bound_mm": {
            "description": "The kernel's certified bound of how far the face moved at any point, in mm.",
            "format": "double",
            "type": "number"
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "face",
          "face_name",
          "before",
          "after",
          "bound_mm",
          "area_mm2_before",
          "area_mm2_after"
        ],
        "type": "object"
      },
      "RebuiltNet": {
        "description": "A net's degree and number of control points along u and v.",
        "properties": {
          "count": {
            "$ref": "#/$defs/Uv"
          },
          "degree": {
            "$ref": "#/$defs/Uv"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "degree",
          "count"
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
    "description": "What `surface.rebuild` returns: [`FeatureResult`]'s fields, plus each rebuilt face and each of\ntheir edges.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body": {
        "description": "The body rebuilt.",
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
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "edges": {
        "items": {
          "$ref": "#/$defs/RebuiltEdge"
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
      "faces": {
        "items": {
          "$ref": "#/$defs/RebuiltFace"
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
      "tolerance_mm": {
        "description": "The tolerance the rebuild was held to, in mm.",
        "format": "double",
        "type": "number"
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
      "tolerance_mm",
      "faces",
      "edges"
    ],
    "title": "RebuildResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
