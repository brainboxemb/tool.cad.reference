{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "storage.get",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/storage.get.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/storage.get.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/storage.get.json)

## Input JSON Schema

Read a plugin's data in the open design. A plugin reads its own and leaves \`plugin\` out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugin ` | ` string \| null ` | No | The plugin id. Required outside a plugin's run; inside one, only the plugin's own id. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a plugin's data in the open design. A plugin reads its own and leaves `plugin` out.",
  "properties": {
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

A plugin's data in the open design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` blobs ` | ` array ` of ([` BlobInfo `](#output-json-schema-type-blobinfo)) | Yes |  |  |
| ` document ` | ` not specified ` | Yes | The main document; \`null\` when there is none. |  |
| ` format ` | ` integer \| null ` | Yes | The data's format number as saved; \`null\` when the design has none of this plugin's data. | minimum: ` 0 `; format: ` "uint32" ` |
| ` name ` | ` string ` | Yes | The plugin's name as its data records it ("" when unknown). |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` plugin_version ` | ` string ` | Yes | The version of the plugin that last wrote the data ("" when unknown). |  |
| ` read_only ` | ` boolean ` | Yes | Whether the data can't be changed from here: written by a newer version of the plugin. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` plugin_format ` | ` integer \| null ` | No | The format the running plugin writes, inside a plugin's run. A saved \`format\` lower than this is data to migrate (the plugin's next \`storage.set\` saves it in this format); higher is data from a newer version of the plugin, which this one only reads. | minimum: ` 0 `; format: ` "uint32" ` |


### Structure: ` blobs `

- ` Array item ` — [` BlobInfo `](#output-json-schema-type-blobinfo)

### Referenced types

#### Output JSON Schema type BlobInfo

` object `

One of a plugin's files in the design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` cache ` | ` boolean ` | Yes | A file the plugin can make again, which a save may drop. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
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
  "title": "StorageData",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin?: plugin id (required outside a plugin's run; a plugin reads only its own) → name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]. A plugin reads a document larger than its 1 MiB result, and its files' bytes, through the storage interface (get-document, get-blob), as bytes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "storage.get",
  "label": "Read Plugin Data",
  "panel": "",
  "params": "plugin?: plugin id (required outside a plugin's run; a plugin reads only its own) → name, plugin_version, format (null: none), plugin_format, read_only, document (main JSON or null), blobs: [{name, cache, bytes}]. A plugin reads a document larger than its 1 MiB result, and its files' bytes, through the storage interface (get-document, get-blob), as bytes",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/storage.get.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/storage.get.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/storage.get.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/storage.get.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/storage.get.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/storage.get.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/storage.get.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/storage.get.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/storage.get.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
