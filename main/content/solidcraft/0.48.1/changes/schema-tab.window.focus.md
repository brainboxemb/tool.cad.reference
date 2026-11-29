{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.window.focus — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.window.focus.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.window.focus.md)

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
    "$schema": "https://json-schema.org/draft/2020-12/schema",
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
    "title": "TabWindowIdParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
