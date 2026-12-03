{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "plugin.screens — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-plugin.screens.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/plugin.screens.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the faces live-screen plugins draw on (`plugin.screen`). Read-only.",
    "title": "ScreensParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ScreenFace": {
        "description": "One plugin's screen.",
        "properties": {
          "body": {
            "description": "The body, as the design last named it.",
            "type": "string"
          },
          "face": {
            "description": "The face's persistent name.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "plugin": {
            "type": "string"
          },
          "problem": {
            "description": "For `lost` only: why the face can't be found.",
            "type": [
              "string",
              "null"
            ]
          },
          "status": {
            "$ref": "#/$defs/ScreenStatus"
          }
        },
        "required": [
          "plugin",
          "body",
          "face",
          "status"
        ],
        "type": "object"
      },
      "ScreenStatus": {
        "description": "Whether a screen's face can still be found.",
        "oneOf": [
          {
            "const": "set",
            "description": "The face is there: the screen draws on it.",
            "type": "string"
          },
          {
            "const": "lost",
            "description": "The face was cut away or its body removed: mark a new one.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `plugin.screens` returns.",
    "properties": {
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
      "screens": {
        "items": {
          "$ref": "#/$defs/ScreenFace"
        },
        "type": "array"
      }
    },
    "required": [
      "screens"
    ],
    "title": "ScreensResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
