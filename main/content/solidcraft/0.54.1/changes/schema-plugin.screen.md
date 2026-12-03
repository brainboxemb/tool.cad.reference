{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "plugin.screen — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-plugin.screen.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/plugin.screen.md)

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
    "description": "Mark the face a live-screen plugin (`screen@0.1`) draws on, or clear it. The face is kept with\nthe design by its persistent name, so it is found again after edits; the app shows the\nplugin's frames on it while the screen runs.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body the face is on, by name. Omit with `point` to clear the plugin's screen.",
        "type": [
          "string",
          "null"
        ]
      },
      "plugin": {
        "description": "The plugin, by id.",
        "type": "string"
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
        "description": "A point on the face, in mm."
      }
    },
    "required": [
      "plugin"
    ],
    "title": "ScreenParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `plugin.screen` returns.",
    "properties": {
      "body": {
        "description": "The body the screen is on. Absent when it was cleared.",
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "description": "The persistent name of the face now marked. Absent when it was cleared.",
        "type": [
          "string",
          "null"
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "plugin": {
        "type": "string"
      }
    },
    "required": [
      "plugin"
    ],
    "title": "ScreenResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
