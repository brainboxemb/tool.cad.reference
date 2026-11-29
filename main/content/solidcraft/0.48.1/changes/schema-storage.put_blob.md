{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "storage.put_blob — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-storage.put_blob.html"
}

**Removed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/storage.put_blob.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Write one of the calling plugin's files: one undoable edit.",
    "properties": {
      "append": {
        "default": false,
        "description": "Add the bytes to the end of the file instead of replacing it, to write a large file in parts.",
        "type": "boolean"
      },
      "cache": {
        "default": false,
        "description": "A file the plugin can make again (a cached toolpath): a save may drop it.",
        "type": "boolean"
      },
      "data": {
        "description": "The bytes, base64.",
        "type": "string"
      },
      "name": {
        "description": "A relative path of plain names (letters, digits, `.`, `_`, `-`; none starting with `.`).",
        "type": "string"
      }
    },
    "required": [
      "name",
      "data"
    ],
    "title": "StoragePutBlobParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `storage.put_blob` left.",
    "properties": {
      "bytes": {
        "description": "The file's size now.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "cache": {
        "type": "boolean"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "cache",
      "bytes"
    ],
    "title": "BlobWritten",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
