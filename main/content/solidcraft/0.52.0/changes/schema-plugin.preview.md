{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "plugin.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-plugin.preview.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/plugin.preview.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Ask whether the plugin run under way is a live preview (`plugin.preview`).",
    "title": "PreviewParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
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
      "preview": {
        "description": "True while a plugin dialog's live preview runs the entry on a scratch design that is\nthrown away; false in a run whose result is kept.",
        "type": "boolean"
      }
    },
    "required": [
      "preview"
    ],
    "title": "PreviewResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
