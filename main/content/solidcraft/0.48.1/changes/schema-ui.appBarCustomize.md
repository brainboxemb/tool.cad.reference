{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "ui.appBarCustomize — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-ui.appBarCustomize.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/ui.appBarCustomize.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Validate access to the app-owned editor. Only an interactive start toggles its tray.",
    "title": "AppBarCustomizeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "available": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "available"
    ],
    "title": "AppBarCustomizeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
