{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.plate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-frame.plate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/frame.plate.md)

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
      "BoltPattern": {
        "description": "A bolt pattern centred on the plate, turning with it. Holes affect the plate only.",
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "pattern": {
                "const": "none",
                "type": "string"
              }
            },
            "required": [
              "pattern"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "diameter": {
                "$ref": "#/$defs/LengthExpr",
                "description": "Through-hole diameter, a positive length."
              },
              "pattern": {
                "const": "rectangle",
                "type": "string"
              },
              "pitch_x": {
                "$ref": "#/$defs/LengthExpr",
                "description": "Centre-to-centre spacing along the plate's X axis."
              },
              "pitch_y": {
                "$ref": "#/$defs/LengthExpr",
                "description": "Centre-to-centre spacing along the plate's Y axis."
              }
            },
            "required": [
              "pattern",
              "diameter",
              "pitch_x",
              "pitch_y"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "angle": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/AngleExpr"
                  },
                  {
                    "type": "null"
                  }
                ],
                "description": "Pattern rotation about the plate normal. Default: 0 degrees."
              },
              "count": {
                "description": "Number of equally spaced holes, from 2 to 128.",
                "format": "uint32",
                "maximum": 128,
                "minimum": 2,
                "type": "integer"
              },
              "diameter": {
                "$ref": "#/$defs/LengthExpr",
                "description": "Through-hole diameter, a positive length."
              },
              "pattern": {
                "const": "circle",
                "type": "string"
              },
              "pitch_diameter": {
                "$ref": "#/$defs/LengthExpr",
                "description": "Diameter through the hole centres."
              }
            },
            "required": [
              "pattern",
              "diameter",
              "pitch_diameter",
              "count"
            ],
            "type": "object"
          }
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
      "PlateOutline": {
        "description": "Outline of the plate. Dimensions are required for the chosen shape.",
        "enum": [
          "rectangle",
          "round"
        ],
        "type": "string"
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
    "description": "Create a separate mounting plate centred on a persistently identified planar face.\nThe member is not modified. `participants` has no effect on the result.",
    "properties": {
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Plate rotation about the outward face normal. Default: 0 degrees."
      },
      "body": {
        "description": "Exact world body name. Required with `index`; otherwise the face point must be unambiguous.",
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
      "diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Round plate diameter. Required for round, omitted for rectangle."
      },
      "face": {
        "$ref": "#/$defs/Point3",
        "description": "A world-space point on the planar support face, in millimetres."
      },
      "height": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Rectangle height along face Y. Required for rectangle, omitted for round."
      },
      "holes": {
        "$ref": "#/$defs/BoltPattern",
        "description": "Four-hole rectangular pattern, bolt circle, or none. Default: none."
      },
      "index": {
        "description": "Exact support face index at creation. Required with `body`; saved as a persistent identity.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "offset": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Signed normal offset from the support face. Default: 0 mm."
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
      "path": {
        "description": "Occurrence ids of the selected support, at most 64 nonzero ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "type": "array"
      },
      "shape": {
        "$ref": "#/$defs/PlateOutline",
        "description": "Rectangle or round. Default: rectangle."
      },
      "thickness": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Positive thickness extending outwards from the selected face."
      },
      "width": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Rectangle width along face X. Required for rectangle, omitted for round."
      },
      "x_offset": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Offset along the support face X axis, before plate rotation. Default: 0 mm."
      },
      "y_offset": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Offset along the support face Y axis, before plate rotation. Default: 0 mm."
      }
    },
    "required": [
      "face",
      "thickness"
    ],
    "title": "PlateParams",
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
