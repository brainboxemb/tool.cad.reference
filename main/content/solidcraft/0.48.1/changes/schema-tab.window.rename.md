{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.rename.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set a native view window's display name.",
    "properties": {
      "name": {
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
      "name"
    ],
    "title": "TabWindowRenameParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set a native view window's display name.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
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
      "name"
    ],
    "title": "TabWindowRenameParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
