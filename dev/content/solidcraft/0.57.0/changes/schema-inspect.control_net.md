{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.control_net — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-inspect.control_net.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.control_net.md)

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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The control nets of faces, drawn over the model; `faces` unless `clear`.",
    "properties": {
      "add": {
        "default": null,
        "description": "Keep the nets already shown.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "clear": {
        "default": null,
        "description": "Turn the analysis off.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "faces": {
        "description": "Points on faces, each picking the nearest face of a visible body (1 to 100).",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 100,
        "minItems": 1,
        "type": [
          "array",
          "null"
        ]
      },
      "show": {
        "additionalProperties": false,
        "description": "What is drawn: `points` (a marker at each control point) and `polygon` (the lines\njoining them), each true unless false.",
        "properties": {
          "points": {
            "default": true,
            "description": "A marker at each control point.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "polygon": {
            "default": true,
            "description": "The lines joining neighbouring control points.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "type": [
          "object",
          "null"
        ]
      }
    },
    "title": "InspectNetParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "AnalysisCleared": {
        "description": "What a view analysis's `clear` returns.",
        "properties": {
          "analysis": {
            "description": "The analysis turned off.",
            "type": "string"
          },
          "cleared": {
            "type": "boolean"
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
          "analysis",
          "cleared"
        ],
        "type": "object"
      },
      "ShownNet": {
        "description": "One face whose control net is shown.",
        "properties": {
          "body": {
            "description": "The body, by name.",
            "type": "string"
          },
          "count": {
            "$ref": "#/$defs/Uv"
          },
          "degree": {
            "$ref": "#/$defs/Uv"
          },
          "drawn_points": {
            "description": "Markers drawn: one per control point, points that are one point drawn once; 0 without\n`show.points`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "drawn_segments": {
            "description": "Polygon lines drawn: `count.u × (count.v − 1) + count.v × (count.u − 1)`; 0 without\n`show.polygon`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "face": {
            "description": "The face's index in the body.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "face_name": {
            "description": "The face's name, when it has one.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "body",
          "face",
          "face_name",
          "count",
          "degree",
          "drawn_points",
          "drawn_segments"
        ],
        "type": "object"
      },
      "ShownNets": {
        "description": "The control nets shown after an `inspect.control_net` call.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "nets": {
            "description": "Every net shown now (with `add`, those shown before too).",
            "items": {
              "$ref": "#/$defs/ShownNet"
            },
            "type": "array"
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
          "nets"
        ],
        "type": "object"
      },
      "Uv": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "v": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/ShownNets"
      },
      {
        "$ref": "#/$defs/AnalysisCleared"
      }
    ],
    "description": "What `inspect.control_net` returns: the nets shown, or the analysis turned off.",
    "title": "InspectNetReply"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
