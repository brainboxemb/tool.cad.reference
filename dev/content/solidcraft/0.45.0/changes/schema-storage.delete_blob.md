{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "storage.delete_blob — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-storage.delete_blob.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/storage.delete_blob.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Delete one of the calling plugin's files: one undoable edit.",
    "properties": {
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name"
    ],
    "title": "StorageDeleteBlobParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `storage.delete_blob` did.",
    "properties": {
      "deleted": {
        "description": "False when there was no such file.",
        "type": "boolean"
      },
      "name": {
        "type": "string"
      }
    },
    "required": [
      "name",
      "deleted"
    ],
    "title": "BlobDeleted",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
