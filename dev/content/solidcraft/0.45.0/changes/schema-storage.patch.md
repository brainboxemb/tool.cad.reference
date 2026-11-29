{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.patch — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-storage.patch.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.patch.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Change the calling plugin's main document with an RFC 7396 merge patch: one undoable edit.",
    "properties": {
      "patch": {
        "description": "The merge patch: objects merge key by key, `null` removes a key, anything else replaces."
      }
    },
    "required": [
      "patch"
    ],
    "title": "StoragePatchParams",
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
