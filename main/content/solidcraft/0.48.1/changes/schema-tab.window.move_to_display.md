{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.move_to_display — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.move_to_display.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.move_to_display.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a native view window to a numbered display.",
    "properties": {
      "display": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "window": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "window",
      "display"
    ],
    "title": "TabWindowDisplayParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Move a native view window to a numbered display.",
    "properties": {
      "display": {
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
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
      "window",
      "display"
    ],
    "title": "TabWindowDisplayParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
