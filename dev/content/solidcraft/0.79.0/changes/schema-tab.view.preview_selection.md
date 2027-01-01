{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "tab.view.preview_selection — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-tab.view.preview_selection.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/tab.view.preview_selection.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.preview_selection`: a temporary model view with its own camera.",
    "properties": {
      "bodies": {
        "description": "Placed body names. Omit to use the current selection, including nested occurrences.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "close": {
        "default": false,
        "description": "Close the current preview without changing the model.",
        "type": "boolean"
      }
    },
    "title": "TabViewPreviewParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "`tab.view.preview_selection`: a temporary model view with its own camera.",
    "properties": {
      "bodies": {
        "description": "Placed body names. Omit to use the current selection, including nested occurrences.",
        "items": {
          "type": "string"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "close": {
        "default": false,
        "description": "Close the current preview without changing the model.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "close"
    ],
    "title": "TabViewPreviewParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
