{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "storage.get_blob",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/storage.get_blob.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/storage.get_blob.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/storage.get_blob.json)

## Input JSON Schema

Read part of a plugin's file.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` len ` | ` integer \| null ` | No | The most bytes to return, 1 to 524288 (512 KiB). Default 524288. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |
| ` offset ` | ` integer ` | No | Where to start, in bytes. Default 0. | default: ` 0 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` plugin ` | ` string \| null ` | No | The plugin id. Required outside a plugin's run; inside one, only the plugin's own id. | default: ` null ` |


### Exact Input JSON Schema

```json
{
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
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Part of a plugin's file.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The whole file's size. | minimum: ` 0 `; format: ` "uint64" ` |
| ` cache ` | ` boolean ` | Yes |  |  |
| ` data ` | ` string ` | Yes | The bytes from \`offset\`, base64; empty past the end. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` offset ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Output JSON Schema

```json
{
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
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin?: plugin id (required outside a plugin's run), name, offset?: bytes (default 0), len?: 1..524288 (default 524288) → data: base64 bytes from offset, bytes: the file's size
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "storage.get_blob",
  "label": "Read Plugin File",
  "panel": "",
  "params": "plugin?: plugin id (required outside a plugin's run), name, offset?: bytes (default 0), len?: 1..524288 (default 524288) → data: base64 bytes from offset, bytes: the file's size",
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
