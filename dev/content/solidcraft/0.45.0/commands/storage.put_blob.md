{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "storage.put_blob",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/storage.put_blob.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/storage.put_blob.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/storage.put_blob.json)

## Input JSON Schema

Write one of the calling plugin's files: one undoable edit.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` data ` | ` string ` | Yes | The bytes, base64. |  |
| ` name ` | ` string ` | Yes | A relative path of plain names (letters, digits, \`.\`, \`\_\`, \`-\`; none starting with \`.\`). |  |
| ` append ` | ` boolean ` | No | Add the bytes to the end of the file instead of replacing it, to write a large file in parts. | default: ` false ` |
| ` cache ` | ` boolean ` | No | A file the plugin can make again (a cached toolpath): a save may drop it. | default: ` false ` |


### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`storage.put\_blob\` left.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The file's size now. | minimum: ` 0 `; format: ` "uint64" ` |
| ` cache ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |


### Exact Output JSON Schema

```json
{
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: plain relative path, data: base64 bytes, cache?: bool (a file the plugin can make again), append?: bool (add to the end) → writes one of the running plugin's files in the design (256 MiB in all); only from a plugin's own run; one undoable edit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "storage.put_blob",
  "label": "Write Plugin File",
  "panel": "",
  "params": "name: plain relative path, data: base64 bytes, cache?: bool (a file the plugin can make again), append?: bool (add to the end) → writes one of the running plugin's files in the design (256 MiB in all); only from a plugin's own run; one undoable edit",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.48.1 | removed | not compared |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
