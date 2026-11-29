{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "ui.appBarReset — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-ui.appBarReset.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/ui.appBarReset.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Reset the connected app's saved application bar. No design or parameters are needed.",
    "title": "AppBarResetParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Validated reset request; the connected app applies it to its toolbar preferences.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "reset": {
        "type": "boolean"
      }
    },
    "required": [
      "reset"
    ],
    "title": "AppBarResetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
