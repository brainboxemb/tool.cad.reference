{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "storage.get_blob — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-storage.get_blob.html"
}

**Removed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/storage.get_blob.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read part of a plugin's file.",
    "properties": {
      "len": {
        "default": null,
        "description": "The most bytes to return, 1 to 524288 (512 KiB). Default 524288.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "name": {
        "type": "string"
      },
      "offset": {
        "default": 0,
        "description": "Where to start, in bytes. Default 0.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "plugin": {
        "default": null,
        "description": "The plugin id. Required outside a plugin's run; inside one, only the plugin's own id.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "name"
    ],
    "title": "StorageGetBlobParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Part of a plugin's file.",
    "properties": {
      "bytes": {
        "description": "The whole file's size.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "cache": {
        "type": "boolean"
      },
      "data": {
        "description": "The bytes from `offset`, base64; empty past the end.",
        "type": "string"
      },
      "name": {
        "type": "string"
      },
      "offset": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "name",
      "cache",
      "data",
      "offset",
      "bytes"
    ],
    "title": "BlobRead",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
