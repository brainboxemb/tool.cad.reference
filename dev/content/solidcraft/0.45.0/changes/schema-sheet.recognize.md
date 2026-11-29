{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.recognize — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sheet.recognize.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.recognize.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "SheetPoints": {
        "description": "Points in mm on sheet edges, 1 to 1000: each [x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}.",
        "items": {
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
            }
          ]
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      },
      "SheetRuleName": {
        "description": "Trimmed, nonempty rule name, at most 128 bytes after trimming.",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Recognize Sheet Metal (#6748): a body that is sheet metal already (a shell, a plate, an\nimported part) becomes the rule's sheet with no picks: its surface is the side of `face`, or\nof its largest face; its bends modelled with their radius are bends, its other cylinders and\ncones rolls, and its sharp edges are cut open but the `bends`. A body of walls of more than one\nthickness is refused. `new_rule` first makes a rule from the body (its thickness and the\nradius most of its modelled bends have; the rest the active rule's), and the sheet takes it.\n`participants` changes nothing.",
    "properties": {
      "bends": {
        "anyOf": [
          {
            "$ref": "#/$defs/SheetPoints"
          },
          {
            "type": "null"
          }
        ],
        "description": "Sharp edges that become bends of the rule's radius at their virtual sharp. Default: none."
      },
      "body": {
        "description": "The body that is sheet metal already.",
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
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/FaceRef"
          },
          {
            "type": "null"
          }
        ],
        "description": "A face whose side is the sheet's surface. Default: the body's largest face's side."
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "new_rule": {
        "anyOf": [
          {
            "$ref": "#/$defs/SheetRuleName"
          },
          {
            "type": "null"
          }
        ],
        "description": "The name of a new rule made from the body, which the sheet takes (not with `rule`)."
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
      "rule": {
        "default": null,
        "description": "The sheet metal rule, by name. Default: the active rule.",
        "type": [
          "string",
          "null"
        ]
      },
      "skip": {
        "description": "The faces left out of the sheet.",
        "items": {
          "$ref": "#/$defs/FaceRef"
        },
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "body"
    ],
    "title": "RecognizeParams",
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
