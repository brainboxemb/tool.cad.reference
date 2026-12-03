{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-inspect.holes.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.holes.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`inspect.holes`: the holes of the final bodies.",
    "properties": {
      "angle_tolerance_deg": {
        "default": null,
        "description": "How far a hole's axis may lean from its face's normal and still be square to it, in\ndegrees from 0 to 90 (default 0.001).",
        "maximum": 90.0,
        "minimum": 0,
        "type": [
          "number",
          "null"
        ]
      },
      "body": {
        "default": null,
        "description": "The body to inspect (default: every solid body).",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "HolesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Counterbore": {
        "description": "A counterbore.",
        "properties": {
          "depth": {
            "description": "Its depth from the entry, in mm.",
            "format": "double",
            "type": "number"
          },
          "diameter": {
            "description": "Its diameter, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "diameter",
          "depth"
        ],
        "type": "object"
      },
      "Countersink": {
        "description": "A countersink or chamfer.",
        "properties": {
          "angle_deg": {
            "description": "Its included angle, in degrees.",
            "format": "double",
            "type": "number"
          },
          "diameter": {
            "description": "Its diameter at the entry, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "diameter",
          "angle_deg"
        ],
        "type": "object"
      },
      "Hole": {
        "description": "One hole, read from the exact faces of the final body.",
        "properties": {
          "axis": {
            "description": "The unit axis, from the entry point into the material.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "body": {
            "description": "The body the hole is in.",
            "type": "string"
          },
          "center": {
            "description": "The entry point: the centre of the hole where it starts, in world coordinates.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "counterbore": {
            "anyOf": [
              {
                "$ref": "#/$defs/Counterbore"
              },
              {
                "type": "null"
              }
            ],
            "description": "The counterbore at the entry."
          },
          "countersink": {
            "anyOf": [
              {
                "$ref": "#/$defs/Countersink"
              },
              {
                "type": "null"
              }
            ],
            "description": "The countersink (or chamfer) at the entry."
          },
          "depth": {
            "description": "The depth from the entry point, in mm: the full run of the walls, a counterbore or\ncountersink included, a drill point's cone not.",
            "format": "double",
            "type": "number"
          },
          "diameter": {
            "description": "The hole's diameter, in mm (its narrowest part: a counterbore's or countersink's is its own).",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "normal_deviation_deg": {
            "description": "The angle between the hole's axis and the inward normal of the planar face it starts on,\nin degrees; absent when it starts on no planar face.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "off_normal": {
            "description": "Whether the axis leans more than `angle_tolerance_deg` from the face's normal.",
            "type": "boolean"
          },
          "source_feature": {
            "anyOf": [
              {
                "$ref": "#/$defs/SourceFeature"
              },
              {
                "type": "null"
              }
            ],
            "description": "The feature that made the hole's wall, when its face name traces to one."
          },
          "thread": {
            "anyOf": [
              {
                "$ref": "#/$defs/HoleThread"
              },
              {
                "type": "null"
              }
            ],
            "description": "The thread, when the feature that made the hole tapped it."
          },
          "through": {
            "description": "Whether the hole runs through (open at both ends).",
            "type": "boolean"
          }
        },
        "required": [
          "body",
          "center",
          "axis",
          "diameter",
          "depth",
          "through",
          "off_normal"
        ],
        "type": "object"
      },
      "HoleGroup": {
        "description": "Holes of one specification.",
        "properties": {
          "counterbore": {
            "anyOf": [
              {
                "$ref": "#/$defs/Counterbore"
              },
              {
                "type": "null"
              }
            ],
            "description": "The counterbore, when there is one."
          },
          "countersink": {
            "anyOf": [
              {
                "$ref": "#/$defs/Countersink"
              },
              {
                "type": "null"
              }
            ],
            "description": "The countersink, when there is one."
          },
          "depth": {
            "description": "The depth, in mm.",
            "format": "double",
            "type": "number"
          },
          "diameter": {
            "description": "The diameter, in mm.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "holes": {
            "description": "The members, as indices into `holes`.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "quantity": {
            "description": "How many holes have this specification.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "thread": {
            "description": "The thread designation, when tapped.",
            "type": [
              "string",
              "null"
            ]
          },
          "through": {
            "description": "Whether the holes run through.",
            "type": "boolean"
          }
        },
        "required": [
          "diameter",
          "depth",
          "through",
          "quantity",
          "holes"
        ],
        "type": "object"
      },
      "HoleThread": {
        "description": "A tapped hole's thread, as its feature records it.",
        "properties": {
          "class": {
            "description": "The tolerance class, when one was given.",
            "type": [
              "string",
              "null"
            ]
          },
          "designation": {
            "description": "The designation as written (`M6`, `1/4-20 UNC`).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hand": {
            "description": "`right`, `left` or `both`.",
            "type": "string"
          },
          "modeled": {
            "description": "Whether the thread is cut into the wall (otherwise it is listed only).",
            "type": "boolean"
          }
        },
        "required": [
          "designation",
          "hand",
          "modeled"
        ],
        "type": "object"
      },
      "SourceFeature": {
        "description": "The feature a hole traces to.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Its id.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "name": {
            "description": "Its name.",
            "type": "string"
          }
        },
        "required": [
          "id",
          "name"
        ],
        "type": "object"
      },
      "Unchecked": {
        "description": "A body that could not be inspected.",
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "description": "Why not.",
            "type": "string"
          }
        },
        "required": [
          "body",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`inspect.holes`'s reply: the holes, and the holes grouped by specification.",
    "properties": {
      "angle_tolerance_deg": {
        "description": "The tolerance `off_normal` was judged with, in degrees.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "groups": {
        "description": "The holes grouped by identical specification, ready for a hole table.",
        "items": {
          "$ref": "#/$defs/HoleGroup"
        },
        "type": "array"
      },
      "holes": {
        "description": "The holes, body by body, each body's in coordinate order.",
        "items": {
          "$ref": "#/$defs/Hole"
        },
        "type": "array"
      },
      "unchecked": {
        "description": "Bodies that could not be inspected, with why (a mesh body, a body the kernel refuses).",
        "items": {
          "$ref": "#/$defs/Unchecked"
        },
        "type": "array"
      }
    },
    "required": [
      "holes",
      "groups",
      "angle_tolerance_deg",
      "unchecked"
    ],
    "title": "Holes",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
