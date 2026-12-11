{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "storage.get",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/storage.get.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/storage.get.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/storage.get.json)

## Input JSON Schema

Read a plugin's data in the open design. A plugin reads its own and leaves \`plugin\` out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` len ` | ` integer \| null ` | No | The most document bytes to return, 1 to 524288 (512 KiB). Default 524288. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |
| ` offset ` | ` integer \| null ` | No | Read the serialized main document in parts: supplying \`offset\` or \`len\` returns a DocumentRead instead of StorageData. Byte offset; default 0. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` plugin ` | ` string \| null ` | No | The plugin id. Required outside a plugin's run; inside one, only the plugin's own id. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a plugin's data in the open design. A plugin reads its own and leaves `plugin` out.",
  "properties": {
    "len": {
      "default": null,
      "description": "The most document bytes to return, 1 to 524288 (512 KiB). Default 524288.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "offset": {
      "default": null,
      "description": "Read the serialized main document in parts: supplying `offset` or `len` returns a\nDocumentRead instead of StorageData. Byte offset; default 0.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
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
  "title": "StorageGetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Either the complete plugin data or a bounded read of its serialized main document.

- ` anyOf 1 ` — [` StorageData `](#output-json-schema-type-storagedata)
- ` anyOf 2 ` — [` DocumentRead `](#output-json-schema-type-documentread)

### Referenced types

#### Output JSON Schema type BlobInfo

` object `

One of a plugin's files in the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` cache ` | ` boolean ` | Yes | A file the plugin can make again, which a save may drop. |  |
| ` name ` | ` string ` | Yes |  |  |


#### Output JSON Schema type DocumentRead

` object `

Part of a plugin's serialized main document, without the file list or metadata.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The whole serialized document's size; 0 when there is none. | minimum: ` 0 `; format: ` "uint64" ` |
| ` data ` | ` string ` | Yes | Raw JSON bytes from \`offset\`, base64; empty past the end or when there is no document. |  |
| ` offset ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` plugin ` | ` string ` | Yes |  |  |


#### Output JSON Schema type StorageData

` object `

A plugin's data in the open design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` blobs ` | ` array ` of ([` BlobInfo `](#output-json-schema-type-blobinfo)) | Yes |  |  |
| ` document ` | ` not specified ` | Yes | The main document; \`null\` when there is none. |  |
| ` format ` | ` integer \| null ` | Yes | The data's format number as saved; \`null\` when the design has none of this plugin's data. | minimum: ` 0 `; format: ` "uint32" ` |
| ` name ` | ` string ` | Yes | The plugin's name as its data records it ("" when unknown). |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` plugin_version ` | ` string ` | Yes | The version of the plugin that last wrote the data ("" when unknown). |  |
| ` read_only ` | ` boolean ` | Yes | Whether the data can't be changed from here: written by a newer version of the plugin. |  |
| ` plugin_format ` | ` integer \| null ` | No | The format the running plugin writes, inside a plugin's run. A saved \`format\` lower than this is data to migrate (the plugin's next \`storage.set\` saves it in this format); higher is data from a newer version of the plugin, which this one only reads. | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BlobInfo": {
      "description": "One of a plugin's files in the design.",
      "properties": {
        "bytes": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "cache": {
          "description": "A file the plugin can make again, which a save may drop.",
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
      "type": "object"
    },
    "DocumentRead": {
      "description": "Part of a plugin's serialized main document, without the file list or metadata.",
      "properties": {
        "bytes": {
          "description": "The whole serialized document's size; 0 when there is none.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "data": {
          "description": "Raw JSON bytes from `offset`, base64; empty past the end or when there is no document.",
          "type": "string"
        },
        "offset": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "plugin": {
          "type": "string"
        }
      },
      "required": [
        "plugin",
        "data",
        "offset",
        "bytes"
      ],
      "type": "object"
    },
    "StorageData": {
      "description": "A plugin's data in the open design.",
      "properties": {
        "blobs": {
          "items": {
            "$ref": "#/$defs/BlobInfo"
          },
          "type": "array"
        },
        "document": {
          "description": "The main document; `null` when there is none."
        },
        "format": {
          "description": "The data's format number as saved; `null` when the design has none of this plugin's data.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "description": "The plugin's name as its data records it (\"\" when unknown).",
          "type": "string"
        },
        "plugin": {
          "type": "string"
        },
        "plugin_format": {
          "description": "The format the running plugin writes, inside a plugin's run. A saved `format` lower than\nthis is data to migrate (the plugin's next `storage.set` saves it in this format); higher\nis data from a newer version of the plugin, which this one only reads.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "plugin_version": {
          "description": "The version of the plugin that last wrote the data (\"\" when unknown).",
          "type": "string"
        },
        "read_only": {
          "description": "Whether the data can't be changed from here: written by a newer version of the plugin.",
          "type": "boolean"
        }
      },
      "required": [
        "plugin",
        "name",
        "plugin_version",
        "format",
        "read_only",
        "document",
        "blobs"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/StorageData"
    },
    {
      "$ref": "#/$defs/DocumentRead"
    }
  ],
  "description": "Either the complete plugin data or a bounded read of its serialized main document.",
  "title": "StorageGetResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin?: plugin id (required outside a plugin's run; a plugin reads only its own), offset?: bytes, len?: 1..524288 → supplying offset or len reads the serialized main document in bounded parts: {plugin, data: base64 JSON bytes, offset (default 0), bytes: whole document size}, default len 524288; concatenate decoded parts before parsing JSON. Use parts for documents up to 16 MiB to stay within a plugin's 1 MiB result limit. Without offset or len: name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "storage.get",
  "label": "Read Plugin Data",
  "panel": "",
  "params": "plugin?: plugin id (required outside a plugin's run; a plugin reads only its own), offset?: bytes, len?: 1..524288 → supplying offset or len reads the serialized main document in bounded parts: {plugin, data: base64 JSON bytes, offset (default 0), bytes: whole document size}, default len 524288; concatenate decoded parts before parsing JSON. Use parts for documents up to 16 MiB to stay within a plugin's 1 MiB result limit. Without offset or len: name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/storage.get.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/storage.get.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/storage.get.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/storage.get.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/storage.get.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/storage.get.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/storage.get.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/storage.get.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/storage.get.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
