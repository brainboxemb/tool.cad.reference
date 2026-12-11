{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.wedge — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.wedge.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.wedge.md)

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
      },
      "Touching": {
        "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
        "enum": [
          "separate",
          "one_body"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a wedge primitive (#23228): the box `length` × `width` × `height` from `corner`, its face at\ny = `width` spanning x from `top_x_min` to `top_x_max` and z from `top_z_min` to `top_z_max`,\nmeasured from the corner. A span past the box flares that face outward; a span of no length\ncollapses the face to an edge; both spans of no length is refused. Its corner is in world\ncoordinates, also while a moved component is active: the wedge goes into that component. Its\nsizes and spans lie along the active component's own axes (the world's when it is not turned).",
    "properties": {
      "all_bodies_touched": {
        "description": "True with no `targets`: a Join, Cut or Intersect takes every body it touches each time\nthe model rebuilds, hidden or not, without a default of its own: the window's All.",
        "type": "boolean"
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
      "corner": {
        "$ref": "#/$defs/PointExpr3",
        "description": "The box's minimum corner. Default: the origin."
      },
      "height": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Size along the component's Z axis."
      },
      "keep_removed": {
        "default": null,
        "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name` where the command takes one. Default: false.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "length": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Size along the component's X axis."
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
        "description": "How the wedge combines with existing bodies. Default: new."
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
      "targets": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies a join, cut or intersect works on. Default: every body in the active\ncomponent (an intersect removes those the wedge doesn't meet).\nIgnored when `participants` lists bodies."
      },
      "top_x_max": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Where the face over the spans ends along X, from the corner; not below `top_x_min`."
      },
      "top_x_min": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Where the face over the spans starts along X, from the corner. May lie outside 0..`length`."
      },
      "top_z_max": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Where the face over the spans ends along Z, from the corner; not below `top_z_min`."
      },
      "top_z_min": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Where the face over the spans starts along Z, from the corner. May lie outside 0..`height`."
      },
      "touching": {
        "anyOf": [
          {
            "$ref": "#/$defs/Touching"
          },
          {
            "type": "null"
          }
        ],
        "description": "What a join makes of pieces that share no face. Default: separate."
      },
      "width": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Size along the component's Y axis: the face over the spans is at this distance from the corner."
      }
    },
    "required": [
      "length",
      "width",
      "height",
      "top_x_min",
      "top_x_max",
      "top_z_min",
      "top_z_max"
    ],
    "title": "WedgeParams",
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
