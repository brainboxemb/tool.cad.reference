{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.clean — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.clean.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.clean.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide a design window's chrome for presentation.",
    "properties": {
      "on": {
        "description": "True enters presentation mode. If omitted, toggle the current mode.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "window": {
        "description": "The target window. Defaults to the last focused window.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "TabWindowCleanParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Show or hide a design window's chrome for presentation.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "on": {
        "description": "True enters presentation mode. If omitted, toggle the current mode.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "window": {
        "description": "The target window. Defaults to the last focused window.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "title": "TabWindowCleanParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
