{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.helix — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.helix.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.helix.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "HelixDirectionParam": {
        "description": "Which way the helix winds, seen from its start looking along the face's axis toward its end.",
        "oneOf": [
          {
            "const": "clockwise",
            "description": "Clockwise: a right-hand helix.",
            "type": "string"
          },
          {
            "const": "counterclockwise",
            "description": "Counter-clockwise: a left-hand helix.",
            "type": "string"
          }
        ]
      },
      "HelixEndParam": {
        "additionalProperties": false,
        "description": "Where the helix starts or ends: exactly one of `angle` and `point`.",
        "properties": {
          "angle": {
            "default": null,
            "description": "An angle in degrees about the face's axis, from the world axis X, Y or Z least aligned\nwith it. A start at an angle is on the face's end along the axis; an end at an angle is\nwhere the turns or the pitch put it.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "point": {
            "anyOf": [
              {
                "$ref": "#/$defs/Point3"
              },
              {
                "type": "null"
              }
            ],
            "description": "A point [x, y, z] in mm on the face: its angle about the axis and its height along it."
          }
        },
        "type": "object"
      },
      "HelixInputParam": {
        "description": "What the helix is given besides where it starts and ends.",
        "oneOf": [
          {
            "const": "turns",
            "description": "The turns (`turns`): the helix runs the face's height, or to the end point; the pitch follows.",
            "type": "string"
          },
          {
            "const": "pitch",
            "description": "The pitch (`pitch`): the helix runs the face's height, or to the end point; the turns follow.",
            "type": "string"
          },
          {
            "const": "turns_and_pitch",
            "description": "Both (`turns` and `pitch`): the height is their product. The end must be an angle.",
            "type": "string"
          }
        ]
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a helix wound on a cylindrical or conical face to the active sketch, as a linked 3D curve\nthat follows the face. It starts at an angle or a point and ends at an angle or a point; it is\ngiven its turns, its pitch or both; it winds clockwise or counter-clockwise. The turns are a\ntarget: the helix makes the nearest number of turns that ends at the end angle (the reply\ngives the turns and pitch made). One undo step.",
    "properties": {
      "body": {
        "default": null,
        "description": "The face's body, by name. Default: the body nearest the `face` point.",
        "type": [
          "string",
          "null"
        ]
      },
      "direction": {
        "anyOf": [
          {
            "$ref": "#/$defs/HelixDirectionParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Which way it winds. Default: clockwise."
      },
      "end": {
        "anyOf": [
          {
            "$ref": "#/$defs/HelixEndParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where the helix ends. Default: angle 0."
      },
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "type": "null"
          }
        ],
        "description": "A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it), which\nmust be a cylinder or a cone."
      },
      "input": {
        "anyOf": [
          {
            "$ref": "#/$defs/HelixInputParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "Which of `turns` and `pitch` are given. Default: turns."
      },
      "link": {
        "default": null,
        "description": "The id of a helix's link in the active sketch: change that helix to these values (one undo\nstep; the link and its 3D curve keep their ids) instead of adding one.",
        "type": [
          "string",
          "null"
        ]
      },
      "pitch": {
        "default": null,
        "description": "The pitch in mm per turn (more than 0), with input pitch or turns_and_pitch.",
        "exclusiveMinimum": 0.0,
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "start": {
        "anyOf": [
          {
            "$ref": "#/$defs/HelixEndParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where the helix starts. Default: angle 0."
      },
      "turns": {
        "default": null,
        "description": "The turns (more than 0, at most 124), with input turns or turns_and_pitch.",
        "exclusiveMinimum": 0.0,
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "face"
    ],
    "title": "HelixParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.helix` returns.",
    "properties": {
      "created": {
        "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
      },
      "curves": {
        "description": "The ids of the curves it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "end": {
        "description": "Where it ends, [x, y, z] in mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "height": {
        "description": "Its rise along the face's axis, in mm.",
        "format": "double",
        "type": "number"
      },
      "link": {
        "description": "The link's id (`j1`).",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "pitch": {
        "description": "The pitch it makes, in mm per turn.",
        "format": "double",
        "type": "number"
      },
      "points": {
        "description": "The ids of the points it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "start": {
        "description": "Where it starts, [x, y, z] in mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "turns": {
        "description": "The turns the helix makes.",
        "format": "double",
        "type": "number"
      },
      "wires": {
        "description": "The ids of the wires it made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "link",
      "curves",
      "points",
      "wires",
      "turns",
      "pitch",
      "height",
      "start",
      "end"
    ],
    "title": "HelixResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
