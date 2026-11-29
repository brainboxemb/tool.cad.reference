{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-storage.set.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.set.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Replace the calling plugin's main document: one undoable edit.",
    "properties": {
      "document": {
        "description": "Any JSON, at most 16 MiB written out."
      }
    },
    "required": [
      "document"
    ],
    "title": "StorageSetParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What a write left.",
    "properties": {
      "bytes": {
        "description": "The main document's size, written out.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "format": {
        "description": "The format the data is now saved in: the running plugin's.",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "plugin": {
        "type": "string"
      }
    },
    "required": [
      "plugin",
      "format",
      "bytes"
    ],
    "title": "StorageWritten",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
