{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "markup.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-markup.edit.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/markup.edit.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FeatureRef": {
        "anyOf": [
          {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "A feature of the timeline: its id, or its name."
      },
      "MarkupRef": {
        "anyOf": [
          {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "A markup: its number in the set, or its guid (32 hexadecimal digits)."
      },
      "MarkupView": {
        "additionalProperties": false,
        "description": "The camera a markup is seen from: the orbit camera's target (mm), yaw and pitch (degrees),\ndistance (mm, above 0) and field of view (degrees, 0 for orthographic, below 180).",
        "properties": {
          "distance": {
            "format": "double",
            "type": "number"
          },
          "fov": {
            "default": 0.0,
            "description": "Default: 0 (orthographic).",
            "format": "double",
            "type": "number"
          },
          "pitch": {
            "format": "double",
            "type": "number"
          },
          "target": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "yaw": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "target",
          "yaw",
          "pitch",
          "distance"
        ],
        "type": "object"
      },
      "OccurrencePath": {
        "description": "A component path: occurrence ids from the top of the assembly down, 1 to 64 of them.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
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
    "description": "Change a markup's note (its maker only), pin it again, or change its view. The thread,\npictures and status stay as they are.",
    "properties": {
      "at": {
        "$ref": "#/$defs/Point3",
        "description": "Pin it again at this point, as in `markup.add`."
      },
      "body": {
        "default": null,
        "description": "Pin it again on this body, as in `markup.add`.",
        "type": [
          "string",
          "null"
        ]
      },
      "by": {
        "default": null,
        "description": "Who changes it. Default: `agent`.",
        "type": [
          "string",
          "null"
        ]
      },
      "edge": {
        "default": null,
        "description": "Pin it again on this edge, as in `markup.add`.",
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "default": null,
        "description": "Pin it again on this face, as in `markup.add`.",
        "type": [
          "string",
          "null"
        ]
      },
      "feature": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureRef"
          },
          {
            "type": "null"
          }
        ],
        "description": "Pin it again on this feature."
      },
      "markup": {
        "$ref": "#/$defs/MarkupRef",
        "description": "The markup."
      },
      "occurrence": {
        "anyOf": [
          {
            "$ref": "#/$defs/OccurrencePath"
          },
          {
            "type": "null"
          }
        ],
        "description": "Pin it again on this placed component."
      },
      "set": {
        "default": null,
        "description": "The set's file. Default: the one beside the design's file.",
        "type": [
          "string",
          "null"
        ]
      },
      "text": {
        "default": null,
        "description": "The note's new text (1 to 4,000 characters). Only the markup's maker (`by`) changes it.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "anyOf": [
          {
            "$ref": "#/$defs/MarkupView"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "The new camera."
      }
    },
    "required": [
      "markup"
    ],
    "title": "MarkupEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The result of a change to a markup.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "image": {
        "description": "`markup.image`: the picture attached.",
        "type": [
          "string",
          "null"
        ]
      },
      "markup": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "removed": {
        "description": "`markup.image`: the picture taken off.",
        "type": [
          "string",
          "null"
        ]
      },
      "status": {
        "description": "Its status after the change.",
        "type": "string"
      }
    },
    "required": [
      "markup",
      "status"
    ],
    "title": "MarkupChanged",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
