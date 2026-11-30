{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.dogbone — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.dogbone.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.dogbone.md)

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
      "AxisDir": {
        "anyOf": [
          {
            "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
            "type": "string"
          },
          {
            "$ref": "#/$defs/Point3"
          }
        ],
        "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
      },
      "DogboneSideParam": {
        "description": "T-bone style only: which wall at each corner a relief bites, longer (the default; alias long) or shorter (alias short). Matching ignores case.",
        "enum": [
          "longer",
          "long",
          "shorter",
          "short"
        ],
        "type": "string"
      },
      "DogboneStyleParam": {
        "description": "Where each relief sits in its corner: normal (the default), on the corner's bisector, the circle through the sharp corner; minimal, on the bisector, stopping `gap` short of the sharp corner; or t_bone (alias tbone), centred on one wall's line, the longer or the shorter one (`side`), the circle through the corner: at a square corner it bites that wall only, at a sharper corner it also bites the other wall. Matching ignores case.",
        "enum": [
          "normal",
          "minimal",
          "t_bone",
          "tbone"
        ],
        "type": "string"
      },
      "EdgeRef": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          {
            "properties": {
              "body": {
                "type": "string"
              },
              "index": {
                "maximum": 18446744073709551615,
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "body",
              "index"
            ],
            "type": "object"
          }
        ],
        "description": "An edge: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or {\"body\", \"index\"} in the body's edge order (an index written without a fraction)."
      },
      "EdgeRefs": {
        "description": "The edges, 1 to 1000.",
        "items": {
          "$ref": "#/$defs/EdgeRef"
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      },
      "FaceRef": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          {
            "maxLength": 512,
            "minLength": 1,
            "type": "string"
          }
        ],
        "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
      },
      "FaceRefs": {
        "description": "The faces, 1 to 1000.",
        "items": {
          "$ref": "#/$defs/FaceRef"
        },
        "maxItems": 1000,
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
    "description": "Cut dogbone reliefs into inside corners. Give `edges`, `faces`, or both.",
    "properties": {
      "along": {
        "anyOf": [
          {
            "$ref": "#/$defs/AxisDir"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bit's axis: picked edges not along it are skipped. Default: any direction (a picked\nface's corners are always along its normal)."
      },
      "body": {
        "default": null,
        "description": "The body the edges and faces are on. Default: the one the picks find.",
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
      "diameter": {
        "$ref": "#/$defs/LengthExpr",
        "description": "The router bit's diameter: each relief is a round hole of this diameter. More than 0 and\nat most 100000 mm."
      },
      "edges": {
        "anyOf": [
          {
            "$ref": "#/$defs/EdgeRefs"
          },
          {
            "type": "null"
          }
        ],
        "description": "The inside corner edges to relieve: a point on each, or `{body, index}`."
      },
      "faces": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceRefs"
          },
          {
            "type": "null"
          }
        ],
        "description": "Planar faces (a pocket's floor, a plate's face a slot runs through) whose inside corners,\nthe straight edges along the face's normal at its corners, are relieved."
      },
      "gap": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Minimal style only: how far short of the sharp corner the relief stops, at least 0 and at\nmost 100000 mm. Default: 5% of the diameter."
      },
      "max_angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The largest corner angle relieved, more than 0 deg and at most 180 deg: corners more open\nare skipped. Default: 90 deg (square and sharper corners)."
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
      "side": {
        "anyOf": [
          {
            "$ref": "#/$defs/DogboneSideParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "T-bone style only: which wall each relief bites. Default: longer."
      },
      "style": {
        "anyOf": [
          {
            "$ref": "#/$defs/DogboneStyleParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Default: normal."
      }
    },
    "required": [
      "diameter"
    ],
    "title": "DogboneParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "DogboneSkip": {
        "description": "An edge or face the dogbone skipped.",
        "properties": {
          "at": {
            "description": "A point on it: an edge's middle, a face's corner.",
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
          "reason": {
            "description": "Why: convex (an outside corner), flat, too_open (more open than `max_angle`),\ngap_too_large, overhang (a blind end's face leans over the corner so far that no\nrelief fits above it), too_long (an open end's face runs so nearly along the edge that the\nrelief would run on past it by more than 1 km), not_straight, not_between_two_faces,\nnot_planar, not_along_axis, no_corners (a picked face with none).",
            "type": "string"
          }
        },
        "required": [
          "at",
          "reason"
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
    "description": "What `solid.dogbone` returns: a feature command's reply, with the corners relieved and the\nedges skipped.",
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
      "relieved": {
        "description": "How many corners were relieved.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "relieved_edges": {
        "description": "The middle of each relieved corner edge.",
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
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "description": "The edges and faces skipped, and why.",
        "items": {
          "$ref": "#/$defs/DogboneSkip"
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
      "relieved",
      "relieved_edges",
      "skipped"
    ],
    "title": "DogboneResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
