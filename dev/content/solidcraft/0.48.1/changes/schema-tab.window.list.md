{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.list.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.list.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "List the windows of the active design.",
    "title": "TabWindowListParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TabWindowGeometry": {
        "description": "The geometry of a native window in logical points.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fullscreen": {
            "type": "boolean"
          },
          "h": {
            "format": "float",
            "type": "number"
          },
          "maximised": {
            "type": "boolean"
          },
          "w": {
            "format": "float",
            "type": "number"
          },
          "x": {
            "format": "float",
            "type": "number"
          },
          "y": {
            "format": "float",
            "type": "number"
          }
        },
        "required": [
          "x",
          "y",
          "w",
          "h",
          "maximised",
          "fullscreen"
        ],
        "type": "object"
      },
      "TabWindowInfo": {
        "description": "One window in `tab.window.list`.",
        "properties": {
          "active": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "display": {
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "layout": {
            "description": "The layout name, or `custom` for a layout that is not a preset.",
            "type": "string"
          },
          "level": {
            "description": "The window's chrome level.",
            "type": "string"
          },
          "placement": {
            "anyOf": [
              {
                "$ref": "#/$defs/TabWindowGeometry"
              },
              {
                "type": "null"
              }
            ]
          },
          "tool_window": {
            "type": "boolean"
          },
          "views": {
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "id",
          "level",
          "views",
          "active",
          "layout",
          "display",
          "placement",
          "tool_window"
        ],
        "type": "object"
      },
      "TabWindowListParams": {
        "additionalProperties": false,
        "description": "List the windows of the active design.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "type": "object"
      },
      "TabWindowListResult": {
        "description": "The windows that currently belong to the active design.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "windows": {
            "items": {
              "$ref": "#/$defs/TabWindowInfo"
            },
            "type": "array"
          }
        },
        "required": [
          "windows"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "anyOf": [
      {
        "$ref": "#/$defs/TabWindowListResult"
      },
      {
        "$ref": "#/$defs/TabWindowListParams"
      }
    ],
    "description": "The checked request from the engine or the current windows from its host.",
    "title": "TabWindowListReply"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
