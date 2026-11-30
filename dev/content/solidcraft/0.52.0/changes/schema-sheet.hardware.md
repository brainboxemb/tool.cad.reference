{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.hardware — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sheet.hardware.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.hardware.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "HardwareKindParam": {
        "description": "What press-in hardware a mounting hole is for (`sheet.hardware`'s `kind`).",
        "oneOf": [
          {
            "const": "nut",
            "description": "A self-clinching nut.",
            "type": "string"
          },
          {
            "const": "flush_nut",
            "description": "A self-clinching nut that ends flush with the sheet on its far side.",
            "type": "string"
          },
          {
            "const": "stud",
            "description": "A self-clinching stud; needs `length`.",
            "type": "string"
          },
          {
            "const": "standoff",
            "description": "A self-clinching standoff; needs `length`.",
            "type": "string"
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
      "SketchRef": {
        "description": "A sketch's feature id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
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
    "description": "Cut the mounting hole of press-in hardware (a self-clinching nut, flush nut, stud or standoff)\nin a sheet metal part, at the points of a sketch on a face of the sheet or at a point on it,\nand record the hardware on the hole. The hole is a plain through hole of the hardware's size\n(`docs/hardware-catalogue.md`), in the folded part, the flat pattern and the DXF. A sheet\nthinner than the hardware's minimum is refused; a hole centre closer to an edge, a cut-out or a\nbend than the hardware's minimum is a warning.",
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
      "diameter": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The mounting hole's diameter, from the table's size to 0.08 mm over it. Default: the table's."
      },
      "direction": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "The way into the sheet (single holes and positions). Default: against the face's normal."
      },
      "flip": {
        "default": null,
        "description": "Sketch points: drill to the other side of the sketch.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "kind": {
        "$ref": "#/$defs/HardwareKindParam",
        "description": "The kind of hardware."
      },
      "length": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "A stud's or standoff's length, more than 0; refused for a nut. It does not change the hole."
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
      "points": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The sketch's point ids; default: every point of the sketch."
      },
      "position": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point [x, y, z] on the sheet's face, in place of a sketch."
      },
      "single": {
        "default": null,
        "description": "One hole at one sketch point, drilled into the face there, that follows the point.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "sketch": {
        "$ref": "#/$defs/SketchRef",
        "description": "A sketch, by id or name, whose points are the holes' centres (as `solid.hole`'s `sketch`)."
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
        "description": "The bodies to drill (as `solid.hole`'s `targets`). Default: the sheet the points lie on."
      },
      "thread": {
        "description": "The thread, an ISO metric coarse size the table has for the kind (`M3`).",
        "type": "string"
      }
    },
    "required": [
      "kind",
      "thread"
    ],
    "title": "HardwareParams",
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
      "HardwareInfo": {
        "description": "The hardware recorded on a hole, with the table's numbers it was checked against (mm).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hole_diameter": {
            "description": "The table's mounting hole size (the hole may be up to 0.08 mm over it).",
            "format": "double",
            "type": "number"
          },
          "kind": {
            "$ref": "#/$defs/HardwareKindParam"
          },
          "length": {
            "description": "A stud's or standoff's length.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "min_edge_distance": {
            "description": "The least distance from the hole's centre to an edge, a cut-out or a bend.",
            "format": "double",
            "type": "number"
          },
          "min_sheet_thickness": {
            "description": "The thinnest sheet the hardware is made for.",
            "format": "double",
            "type": "number"
          },
          "part": {
            "description": "The part id a component or a drawing can name it by (`nut.m3`).",
            "type": "string"
          },
          "thread": {
            "type": "string"
          }
        },
        "required": [
          "kind",
          "thread",
          "length",
          "part",
          "hole_diameter",
          "min_sheet_thickness",
          "min_edge_distance"
        ],
        "type": "object"
      },
      "HardwareKindParam": {
        "description": "What press-in hardware a mounting hole is for (`sheet.hardware`'s `kind`).",
        "oneOf": [
          {
            "const": "nut",
            "description": "A self-clinching nut.",
            "type": "string"
          },
          {
            "const": "flush_nut",
            "description": "A self-clinching nut that ends flush with the sheet on its far side.",
            "type": "string"
          },
          {
            "const": "stud",
            "description": "A self-clinching stud; needs `length`.",
            "type": "string"
          },
          {
            "const": "standoff",
            "description": "A self-clinching standoff; needs `length`.",
            "type": "string"
          }
        ]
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
    "description": "A hardware feature's reply: the feature's (`FeatureResult`) and the hardware it recorded.",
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
      "hardware": {
        "$ref": "#/$defs/HardwareInfo",
        "description": "What the hole is the mounting hole of."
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
      "ms",
      "hardware"
    ],
    "title": "HardwareResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
