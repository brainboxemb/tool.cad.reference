{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "inspect.socket_reach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-inspect.socket_reach.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.socket_reach.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "`inspect.socket_reach`: whether a socket can reach a fastener along its axis.",
    "properties": {
      "diameter": {
        "description": "The socket's outside diameter, in mm.",
        "exclusiveMinimum": 0,
        "maximum": 10000.0,
        "type": "number"
      },
      "edge": {
        "$ref": "#/$defs/Point3",
        "description": "A point on a circular edge (a hole's rim, a bolt head's or a nut's top edge): the socket\nturns about its axis and starts in its plane."
      },
      "flip": {
        "default": null,
        "description": "Approach from the other side. Default: from the side the edge has no material on.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "ignore": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Bodies the socket may overlap, such as the fastener itself."
      },
      "length": {
        "description": "How far along the axis to check, from the edge's plane, in mm.",
        "exclusiveMinimum": 0,
        "maximum": 10000.0,
        "type": "number"
      }
    },
    "required": [
      "edge",
      "diameter",
      "length"
    ],
    "title": "SocketReachParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Blocker": {
        "description": "A body in the socket's space.",
        "properties": {
          "bbox": {
            "description": "The box around the overlap: `[min, max]`.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "from_mm": {
            "description": "How far along the axis from the edge's plane the body first enters the space, in mm.",
            "format": "double",
            "type": "number"
          },
          "volume_mm3": {
            "description": "The volume it takes from the socket's space, in mm³.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "body",
          "volume_mm3",
          "from_mm",
          "bbox"
        ],
        "type": "object"
      },
      "Unchecked": {
        "description": "A body that could not be checked.",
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
            "description": "Why.",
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
    "description": "`inspect.socket_reach`'s reply: the space the socket needs and what is in it.",
    "properties": {
      "blocked": {
        "description": "The bodies in the socket's space, the largest overlap first.",
        "items": {
          "$ref": "#/$defs/Blocker"
        },
        "type": "array"
      },
      "clear": {
        "description": "Whether nothing blocks the socket.",
        "type": "boolean"
      },
      "diameter_mm": {
        "description": "The socket's outside diameter, in mm.",
        "format": "double",
        "type": "number"
      },
      "direction": {
        "description": "The unit direction the socket's space runs from the edge's plane.",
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
      "length_mm": {
        "description": "The length checked, in mm.",
        "format": "double",
        "type": "number"
      },
      "origin": {
        "description": "The centre of the circular edge: where the socket's space starts.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "unchecked": {
        "description": "Bodies not checked, with why (a mesh body, an overlap the kernel could not work out).",
        "items": {
          "$ref": "#/$defs/Unchecked"
        },
        "type": "array"
      }
    },
    "required": [
      "origin",
      "direction",
      "diameter_mm",
      "length_mm",
      "clear",
      "blocked",
      "unchecked"
    ],
    "title": "SocketReach",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
