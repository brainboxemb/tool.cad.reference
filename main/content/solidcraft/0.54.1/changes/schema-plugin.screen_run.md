{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "plugin.screen_run — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-plugin.screen_run.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/plugin.screen_run.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "ScreenAction": {
        "description": "What `plugin.screen_run` does.",
        "enum": [
          "play",
          "pause",
          "stop"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Start, pause or stop a live-screen plugin's screen in the app.",
    "properties": {
      "action": {
        "$ref": "#/$defs/ScreenAction",
        "description": "`play`: run it on the face `plugin.screen` marked and give it the keys (it goes on where it\nwas paused); `pause`: take the keys back and pause it; `stop`: stop it and forget its face."
      },
      "plugin": {
        "description": "The plugin, by id.",
        "type": "string"
      }
    },
    "required": [
      "plugin",
      "action"
    ],
    "title": "ScreenRunParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ScreenAction": {
        "description": "What `plugin.screen_run` does.",
        "enum": [
          "play",
          "pause",
          "stop"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `plugin.screen_run` returns: the request, which the app carries out.",
    "properties": {
      "action": {
        "$ref": "#/$defs/ScreenAction"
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
      "plugin",
      "action"
    ],
    "title": "ScreenRunResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
