{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "ui.dialog_ok — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-ui.dialog_ok.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/ui.dialog_ok.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`ui.dialog_ok` takes nothing: it runs OK in the app's open dialog.",
    "title": "DialogOkParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Never produced: headless calls are refused, and the app runs OK in its own dialog.",
    "title": "DialogOkResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
