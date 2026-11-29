{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.multi_trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-frame.multi_trim.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.multi_trim.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FeatureRef": {
        "description": "A feature by id (a whole number) or by name.",
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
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
      "TrimKind": {
        "description": "The corner's type: auto (the frame's own type, with this order), none, mitre or butt.",
        "enum": [
          "auto",
          "none",
          "mitre",
          "butt"
        ],
        "type": "string"
      },
      "TrimMembers": {
        "description": "The members that meet at the corner, crossing or overlap, in order (the first runs through, or stays whole): line or pair ids, or {feature?, line} (`feature` only the frame's own name).",
        "items": {
          "anyOf": [
            {
              "type": "string"
            },
            {
              "properties": {
                "feature": {
                  "type": "string"
                },
                "line": {
                  "type": "string"
                }
              },
              "required": [
                "line"
              ],
              "type": "object"
            }
          ]
        },
        "maxItems": 1000,
        "minItems": 2,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set, change or remove one corner override of a Frame Member, as one undo step: the corner, crossing or overlap\n`members` meet at finished its own way. Replaces the override of the same members, or adds one. Returns the\nedited feature as `frame.member` does.",
    "properties": {
      "feature": {
        "$ref": "#/$defs/FeatureRef",
        "description": "The Frame Member, by id or name."
      },
      "flip": {
        "default": null,
        "description": "The first two members as today's rules order them, swapped: the other one runs through. Without it the\nmembers are saved in the order given.",
        "type": [
          "boolean",
          "null"
        ]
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
        "description": "The corner's own weld gap (0 to 1000 mm, a length or an expression). Default: the frame's. An overlap takes\nnone."
      },
      "kind": {
        "anyOf": [
          {
            "$ref": "#/$defs/TrimKind"
          },
          {
            "type": "null"
          }
        ],
        "description": "The corner's type. Default: auto."
      },
      "members": {
        "$ref": "#/$defs/TrimMembers",
        "description": "The members that meet there, in order."
      },
      "remove": {
        "default": null,
        "description": "Take the override of these members away (the corner goes back to the frame's own rules); no `kind`, `flip`\nor `gap` with it.",
        "type": [
          "boolean",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "members"
    ],
    "title": "MultiTrimParams",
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
