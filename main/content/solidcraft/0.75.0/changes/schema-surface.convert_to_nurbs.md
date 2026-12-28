{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "surface.convert_to_nurbs — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-surface.convert_to_nurbs.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.convert_to_nurbs.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "Convert faces of one body to their exact NURBS forms (`surface.convert_to_nurbs`): a plane,\ncylinder, cone, sphere or torus face put on the B-spline surface it is, its edges and names\nkept: on the net a freeform surface.edit_face moves where the face can be all of that net, else\ntrimmed on its box (`trimmed` in the reply says which). One undo step.",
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
      }
    },
    "required": [
      "faces"
    ],
    "title": "ConvertParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ConvertedFace": {
        "description": "One converted face.",
        "properties": {
          "already": {
            "description": "Whether it was on a B-spline surface already and is left as it is.",
            "type": "boolean"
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
          "degree": {
            "anyOf": [
              {
                "$ref": "#/$defs/Uv"
              },
              {
                "type": "null"
              }
            ],
            "description": "The degree along u and v of the surface it is on now; null where its net is too large to\nread."
          },
          "exact": {
            "description": "Always true: the surface is the face's own, written as a B-spline, not a fit of it, so no\npoint of the face moved.",
            "type": "boolean"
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
          },
          "now": {
            "description": "What it is now: `spline` or `rational_spline` (`model.control_net` reads its net); null\nwhere its net is too large to read.",
            "type": [
              "string",
              "null"
            ]
          },
          "spans": {
            "anyOf": [
              {
                "$ref": "#/$defs/Uv"
              },
              {
                "type": "null"
              }
            ],
            "description": "The spans along u and v of that surface (the knot intervals of non-zero length); null\nwhere its net is too large to read."
          },
          "trimmed": {
            "description": "Whether the face is trimmed on its surface now: a flat face on the rectangle around it (a\nhole, five edges, two edges that run on smoothly at a corner), a round one that is part of\nits surface. The net edits refuse a trimmed face, and so\ndoes a `surface.edit_face` of it later in the timeline; null where its net is too large to\nread.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "was": {
            "description": "What its surface was: `plane`, `cylinder`, `cone`, `sphere`, `torus`, ..., or `spline` /\n`rational_spline` for a face that was on a B-spline surface already; null where its net\nis too large to read.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "face",
          "face_name",
          "was",
          "now",
          "already",
          "exact",
          "trimmed",
          "degree",
          "spans",
          "area_mm2_before",
          "area_mm2_after"
        ],
        "type": "object"
      },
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
    "description": "What `surface.convert_to_nurbs` returns: [`FeatureResult`]'s fields, plus each picked face.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body": {
        "description": "The body converted.",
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
      "error": {
        "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
        "type": [
          "string",
          "null"
        ]
      },
      "faces": {
        "items": {
          "$ref": "#/$defs/ConvertedFace"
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
      "faces"
    ],
    "title": "ConvertResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
