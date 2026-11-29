{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "frame.trim — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-frame.trim.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/frame.trim.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "End": {
        "description": "The end to move.",
        "enum": [
          "auto",
          "start",
          "end"
        ],
        "type": "string"
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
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
      "Member": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "properties": {
              "feature": {
                "$ref": "#/$defs/IdOrName"
              },
              "line": {
                "type": "string"
              }
            },
            "required": [
              "feature",
              "line"
            ],
            "type": "object"
          }
        ],
        "description": "A frame member body name, or its creating feature and sketch line."
      },
      "Members": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "$ref": "#/$defs/Member"
            },
            "type": "array"
          }
        ],
        "description": "One member or a list of members."
      },
      "Side": {
        "description": "A profile side of a target member.",
        "enum": [
          "right",
          "left",
          "top",
          "bottom"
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
      },
      "Target": {
        "anyOf": [
          {
            "properties": {
              "member": {
                "$ref": "#/$defs/Member"
              },
              "side": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/Side"
                  },
                  {
                    "type": "null"
                  }
                ]
              }
            },
            "required": [
              "member"
            ],
            "type": "object"
          },
          {
            "properties": {
              "plane": true
            },
            "required": [
              "plane"
            ],
            "type": "object"
          },
          {
            "properties": {
              "plane_ref": true
            },
            "required": [
              "plane_ref"
            ],
            "type": "object"
          },
          {
            "$ref": "#/$defs/Member"
          }
        ],
        "description": "A member, its profile side, or a plane/planar face."
      },
      "Targets": {
        "anyOf": [
          {
            "items": {
              "$ref": "#/$defs/Target"
            },
            "type": "array"
          },
          {
            "$ref": "#/$defs/Target"
          }
        ],
        "description": "One target or a list of targets."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Trim or extend frame members to member sides, planes or planar faces.",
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
      "end": {
        "anyOf": [
          {
            "$ref": "#/$defs/End"
          },
          {
            "type": "null"
          }
        ],
        "description": "Which end moves. Default: auto, the end nearer each target."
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
        "description": "Weld gap in design length units or a length expression. Default: 0; at most 1 m."
      },
      "members": {
        "$ref": "#/$defs/Members",
        "description": "Members to rebuild, by body name or {feature, line}. Between 1 and 1000 members."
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
      "to": {
        "$ref": "#/$defs/Targets",
        "description": "One or more member sides, {plane} picks or persisted {plane_ref} attachments."
      }
    },
    "required": [
      "members",
      "to"
    ],
    "title": "TrimParams",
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
