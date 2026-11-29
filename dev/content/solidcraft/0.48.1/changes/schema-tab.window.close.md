{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.close.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.close.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "A request naming a window of the active design. The main window has id 0.",
    "properties": {
      "window": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "window"
    ],
    "title": "TabWindowIdParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabWindowCloseResult": {
        "description": "The views a closed window returned to the main window, in strip order.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "returned": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "returned"
        ],
        "type": "object"
      },
      "TabWindowIdParams": {
        "additionalProperties": false,
        "description": "A request naming a window of the active design. The main window has id 0.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "window": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "window"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/TabWindowCloseResult"
      },
      {
        "$ref": "#/$defs/TabWindowIdParams"
      }
    ],
    "description": "The checked request from the engine or the returned views from its host.",
    "title": "TabWindowCloseReply"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
