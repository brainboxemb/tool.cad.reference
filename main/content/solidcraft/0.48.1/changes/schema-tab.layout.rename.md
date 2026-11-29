{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "tab.layout.rename — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-tab.layout.rename.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/tab.layout.rename.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename a layout. The checked request is also the reply.",
    "properties": {
      "name": {
        "description": "The name of an existing layout.",
        "type": "string"
      },
      "new_name": {
        "description": "1 to 64 characters after trimming, without control characters.",
        "type": "string"
      }
    },
    "required": [
      "name",
      "new_name"
    ],
    "title": "TabLayoutRenameParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Rename a layout. The checked request is also the reply.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "name": {
        "description": "The name of an existing layout.",
        "type": "string"
      },
      "new_name": {
        "description": "1 to 64 characters after trimming, without control characters.",
        "type": "string"
      }
    },
    "required": [
      "name",
      "new_name"
    ],
    "title": "TabLayoutRenameParams",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
