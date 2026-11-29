{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.remove_member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-frame.remove_member.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.remove_member.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "RemovedMembers": {
        "description": "The tubes to take out, all of one Frame Member: the feature by id or name, and the tube's line or pair id.",
        "items": {
          "additionalProperties": false,
          "properties": {
            "feature": {
              "minimum": 0,
              "type": [
                "integer",
                "string"
              ]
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
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Take tubes out of a Frame Member, as one undo step: a pair goes from its `pairs`, a sketch\nline from its `lines` (the line stays in its sketch). Taking out its last tube deletes the\nFrame Member. Returns the edited feature, or `{deleted}` with the deleted feature's name.",
    "properties": {
      "members": {
        "$ref": "#/$defs/RemovedMembers",
        "description": "The tubes to take out."
      }
    },
    "required": [
      "members"
    ],
    "title": "RemoveMemberParams",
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
      "FeatureResult": {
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
        "type": "object"
      },
      "MemberFeatureDeleted": {
        "description": "What `frame.remove_member` returns when its last tube went with the feature.",
        "properties": {
          "deleted": {
            "description": "The name of the Frame Member deleted with its last tube.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "param_warnings": {
            "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "deleted"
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
    "anyOf": [
      {
        "$ref": "#/$defs/FeatureResult"
      },
      {
        "$ref": "#/$defs/MemberFeatureDeleted"
      }
    ],
    "description": "What `frame.remove_member` returns: the edited feature, or the deleted one's name.",
    "title": "RemoveMemberResult"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
