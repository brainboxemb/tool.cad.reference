{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "solid.tab_slot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-solid.tab_slot.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.tab_slot.md)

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
      "NumberExpr": {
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
        "description": "A number with no unit, or an expression such as \"k / 2\"."
      },
      "PlateParam": {
        "anyOf": [
          {
            "description": "The body's name.",
            "type": "string"
          },
          {
            "description": "The body, and a point near the contact plane to use.",
            "properties": {
              "body": {
                "type": "string"
              },
              "near": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/Point3"
                  },
                  {
                    "type": "null"
                  }
                ]
              }
            },
            "required": [
              "body"
            ],
            "type": "object"
          }
        ],
        "description": "A plate: a body by name, or the body and a point that chooses between several contact planes\nof a pair."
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
    "description": "Tabs on the tab plates' edges where they meet the slot plates, and matching slots cut through\nthe slot plates, for laser-cut or routed boxes and frames. Every tab plate is tried against\nevery slot plate; a pair that cannot be cut is skipped and named in the reply. A sheet metal or\nmesh body is refused as a pick. A plate that is sheet metal when the feature is built (an earlier\nfeature made it so) has its pairs skipped as waiting for the sheet metal route, not built yet\n(`sheet_route_not_built`); one that is a mesh body then has its pairs skipped as `not_solid`.",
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
      "clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The room at each end of a tab in its slot, along the edge, 0 or more. Default: 0.1 mm."
      },
      "count": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Tabs per stretch, a whole number 1 to 100. Not with `spacing`. Default: as many as fit."
      },
      "end_distance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "From a stretch's end to the nearest tab, 0 or more. Default: the tab width."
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
      "protrusion": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "How far a tab stands out past the slot plate's far face. Default: 0."
      },
      "seed": {
        "anyOf": [
          {
            "$ref": "#/$defs/NumberExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Seed of the tab width variation, a whole number from 0. The same seed gives the same\nwidths. Default: 1000."
      },
      "slot_plates": {
        "description": "The plates that get slots, 1 to 64, each once.",
        "items": {
          "$ref": "#/$defs/PlateParam"
        },
        "type": "array"
      },
      "spacing": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Center to center between tabs, more than 0. Not with `count`."
      },
      "tab_plates": {
        "description": "The plates that get tabs, 1 to 64, each once and not a slot plate.",
        "items": {
          "$ref": "#/$defs/PlateParam"
        },
        "type": "array"
      },
      "tab_width": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "A tab's width, more than 0. Default: three times the tab plate's thickness."
      },
      "thickness_clearance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The room each side of a tab's faces in its slot, across the tab plate's thickness, 0 or\nmore. Default: the clearance."
      },
      "tip_chamfer": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Chamfer the two outer corners of each tab's free end by this much, so the tabs enter the\nslots easily. Default: 0 (off). The slot is not chamfered. Refused at half the tab width\nor more, and at the tab's length or more."
      },
      "width_jitter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Vary each tab's width by up to this much either way, 0 or more. Default: 0 (off). A tab is\nnever under a tenth of the tab width and the layout keeps its end distances and spaces;\nthe slots follow the tabs, so both plates carry the same layout."
      }
    },
    "required": [
      "tab_plates",
      "slot_plates"
    ],
    "title": "TabSlotParams",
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
      },
      "TabSlotJointResult": {
        "description": "A plate joint that was cut.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "left_out": {
            "items": {
              "$ref": "#/$defs/TabSlotLeftOutResult"
            },
            "type": "array"
          },
          "slot_plate": {
            "type": "string"
          },
          "tab_plate": {
            "type": "string"
          },
          "tabs": {
            "description": "The tabs it made.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "tab_plate",
          "slot_plate",
          "tabs",
          "left_out"
        ],
        "type": "object"
      },
      "TabSlotLeftOutResult": {
        "description": "A stretch or tab of a cut plate joint that was not made.",
        "properties": {
          "detail": {
            "description": "Why, in words.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "description": "The reason id (`too_short`, `spacing_too_small`, `at_edge`, `over_hole`, ...).",
            "type": "string"
          }
        },
        "required": [
          "reason",
          "detail"
        ],
        "type": "object"
      },
      "TabSlotSkipResult": {
        "description": "A plate pair that met but was not cut.",
        "properties": {
          "detail": {
            "description": "Why, in words.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "left_out": {
            "items": {
              "$ref": "#/$defs/TabSlotLeftOutResult"
            },
            "type": "array"
          },
          "reason": {
            "description": "The reason id (`swapped`, `sheet_metal`, `plate_missing`, ...).",
            "type": "string"
          },
          "slot_plate": {
            "type": "string"
          },
          "tab_plate": {
            "type": "string"
          }
        },
        "required": [
          "tab_plate",
          "slot_plate",
          "reason",
          "detail",
          "left_out"
        ],
        "type": "object"
      },
      "TabSlotToolFaces": {
        "description": "A plate's tool faces over the made joints.",
        "properties": {
          "body": {
            "type": "string"
          },
          "faces": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "body",
          "faces"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `solid.tab_slot` returns: the feature, and what its evaluation cut.",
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
      "plate_joints": {
        "description": "The plate joints cut, in the order they were cut.",
        "items": {
          "$ref": "#/$defs/TabSlotJointResult"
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
        "description": "The plate pairs that met but were not cut.",
        "items": {
          "$ref": "#/$defs/TabSlotSkipResult"
        },
        "type": "array"
      },
      "slots": {
        "description": "Slots cut (one per tab).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "tabs": {
        "description": "Tabs made.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "tool_faces": {
        "description": "Each plate's tool faces.",
        "items": {
          "$ref": "#/$defs/TabSlotToolFaces"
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
      "plate_joints",
      "skipped",
      "tabs",
      "slots",
      "tool_faces"
    ],
    "title": "TabSlotResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
