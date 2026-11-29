{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.midsurface — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.midsurface.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.midsurface.md)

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
    "description": "Make the mid-surfaces of a thin-walled solid: for each pair of faces that face each other\nacross material (flat walls and round walls), the surface halfway between them, joined where\nwalls meet, holes through both faces carried. Without `pairs`, the pairs the analysis is sure\nof are built (see `surface.midsurface_analyze`); pairs that need a decision are left out unless\n`include_review_pairs`. The feature stores the pairs chosen, including a chosen round pair that\nis not built yet (its `warning` names it on every rebuild, and an edit that makes its two faces\ncover the same part of the wall builds it): a rebuild chooses no other pairs, and checks the\nstored ones again (a pair that no longer faces across a wall within the thickness limits makes\nthe rebuild fail). The reply's `warning` lists what is not covered. A new body: with `stitch`\none, a solid where the sewn sheets close up and otherwise a surface body; without it a surface\nbody per sheet, or per piece of a sheet a joint cut in pieces. One undo step.",
    "properties": {
      "body": {
        "description": "The solid, by name.",
        "type": "string"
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
      "carry_holes": {
        "default": null,
        "description": "Carry holes through both faces into the sheets. Default: true. A round wall's holes cannot\nbe filled yet: false with a built round pair that has holes refuses the build, whatever\ntheir size; keep the holes, or leave that pair out (`exclude`).",
        "type": [
          "boolean",
          "null"
        ]
      },
      "exclude": {
        "description": "Points on faces whose pairs are not built, 10,000 at most. Default: none.",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "type": [
          "array",
          "null"
        ]
      },
      "include_review_pairs": {
        "default": null,
        "description": "Also build the pairs that need a decision (chunky, partial, competing, blocked). A round\nwall whose two faces do not cover the same part of the wall (partial, or an opening in one\nface only) is not built even then: the reply's `warning` names its faces. Default: false.\nIgnored with `pairs`.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "keep_original": {
        "default": null,
        "description": "Keep the solid. Default: true.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "max_thickness": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thickest wall to pair across. Default: the analysis's suggestion (the thickest\nconfident wall thickness found, half as much again, below the next one)."
      },
      "min_aspect": {
        "default": null,
        "description": "Walls whose span is less than this many times their thickness need a decision (chunky,\nnot shell-like). Default: 5. With `pairs`, it only decides which of the pairs not chosen\nthe `warning` says need a decision.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_thickness": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thinnest wall to pair across. Default: 0."
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "pairs": {
        "description": "The pairs to build, each two points `[[x,y,z], [x,y,z]]`, one on each face (as\n`surface.midsurface_analyze` lists them), 1 to 10,000 of them. Default: the confident\npairs.",
        "items": {
          "items": {
            "$ref": "#/$defs/Point3"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": [
          "array",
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
      "stitch": {
        "default": null,
        "description": "Sew the sheets where they meet into one body (edges where three sheets meet stay open): a\nsolid where the sewn sheets close up, as a sealed hollow box's six walls do, otherwise a\nsurface body. False: a surface body per sheet, and one per piece of a sheet that a joint\ncut in pieces across a carried hole. Default: true.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "suppress_holes_below": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Fill holes no wider than this. Default: 0 (keep all). Any size above 0 with a built round\npair that has holes refuses the build, even when every hole is wider: keep all holes, or\nleave that pair out (`exclude`)."
      }
    },
    "required": [
      "body"
    ],
    "title": "MidsurfaceParams",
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
