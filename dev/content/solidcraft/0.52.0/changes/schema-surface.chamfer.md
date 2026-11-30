{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "surface.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-surface.chamfer.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.chamfer.md)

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
      "FilletFace": {
        "additionalProperties": false,
        "description": "One of the two faces to round between: a surface body and a point on its (one) face.",
        "properties": {
          "body": {
            "description": "The surface body, by name.",
            "type": "string"
          },
          "point": {
            "$ref": "#/$defs/Point3",
            "description": "A point [x, y, z] in mm on the face. It also picks the side of the other surface that is\nkept: the side the rolling ball (or the bevel) stays on. Pick it farther from the seam than\nthe round or bevel reaches: a point the round or bevel would cut away is refused."
          }
        },
        "required": [
          "body",
          "point"
        ],
        "type": "object"
      },
      "FilletTrimParam": {
        "description": "What Surface Fillet leaves of the two surfaces, as the handler spells it (any case).",
        "enum": [
          "both",
          "first",
          "none"
        ],
        "type": "string"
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
    "description": "Bevel the seam between two surface bodies (`surface.chamfer`, #769): each is cut where the\nother meets it, keeping the side its point is on; the kept pieces are sewn into `a`'s body\n(`b`'s is then gone, with `trim` both) and the seam is bevelled `distance` back along each\nsurface, or `distance` along the reference surface and `distance2` along the other, or\n`distance` along the reference surface at `angle` to it. The reference surface is not `a` by\ndefault: it is whichever of the two faces has its normal, at the middle of the seam on the\nsewn body, pointing most upward (+Z); `flip` takes the one pointing most downward (-Z)\ninstead. Each body is one face. The two surfaces must meet along one seam (one edge once\ncut): surfaces that meet along more than one seam are refused. One undo step.",
    "properties": {
      "a": {
        "$ref": "#/$defs/FilletFace",
        "description": "One of the two faces (not necessarily the reference surface: see `flip`). Its body keeps\nthe result with `trim` both or first."
      },
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The angle the bevel makes with the reference surface; `distance` is along the reference\nsurface and the reach along the other follows from the angle. Strictly between 0 and 180 degrees (checked when the bevel is built).\nNot with `distance2`."
      },
      "b": {
        "$ref": "#/$defs/FilletFace",
        "description": "The other of the two faces."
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
      "distance": {
        "$ref": "#/$defs/LengthExpr",
        "description": "A length (> 0). Alone: how far back along each of the two surfaces the bevel reaches.\nWith `distance2` or `angle`: how far back along the reference surface (the one facing most\nupward, +Z; most downward with `flip`)."
      },
      "distance2": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "A length (> 0): how far back along the other surface (not the reference surface) the\nbevel reaches. Not with `angle`."
      },
      "extend": {
        "default": null,
        "description": "Default false. True extends a surface that stops short of the other so that they meet;\nwith false such surfaces are refused.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "flip": {
        "default": null,
        "description": "Default false: the reference surface (for `distance` with `distance2` or `angle`) is the\nface whose normal at the middle of the seam points most upward (+Z). True: the face\npointing most downward (-Z). Where both lean alike, either way takes the same face. No\neffect on an equal bevel (`distance` alone). It does not change what `a`, `b` or `trim`\nfirst mean.",
        "type": [
          "boolean",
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
      "trim": {
        "anyOf": [
          {
            "$ref": "#/$defs/FilletTrimParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "What is left of the two surfaces, as for `surface.fillet`. Default: both. `first` always\nmeans `a`, whichever surface is the reference."
      }
    },
    "required": [
      "a",
      "b",
      "distance"
    ],
    "title": "SurfaceChamferParams",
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
