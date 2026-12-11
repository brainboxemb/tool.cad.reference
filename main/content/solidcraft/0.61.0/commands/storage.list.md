{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "storage.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/storage.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/storage.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/storage.list.json)

## Input JSON Schema

List the plugins that keep data in the open design (takes nothing).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the plugins that keep data in the open design (takes nothing).",
  "title": "StorageListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The plugins that keep data in the open design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugins ` | ` array ` of ([` StoredPlugin `](#output-json-schema-type-storedplugin)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` plugins `

- ` Array item ` — [` StoredPlugin `](#output-json-schema-type-storedplugin)

### Referenced types

#### Output JSON Schema type DataStatus

` "ready" ` \| ` "migrate" ` \| ` "missing" ` \| ` "disabled" ` \| ` "older" `

Whether the plugin that keeps some data can change it here.

- ` oneOf 1 ` — ` "ready" `: The plugin is installed, on, and writes this format.
- ` oneOf 2 ` — ` "migrate" `: The plugin is installed and on, and writes a newer format: it migrates the data when it next writes it.
- ` oneOf 3 ` — ` "missing" `: The plugin isn't installed: the data is kept and saved back unchanged.
- ` oneOf 4 ` — ` "disabled" `: The plugin is installed but turned off.
- ` oneOf 5 ` — ` "older" `: The installed plugin keeps no data in designs, or keeps an older format than this data's.

#### Output JSON Schema type StoredPlugin

` object `

One plugin's data in the open design, and whether that plugin can change it here.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The bytes it keeps, its main document and files together. | minimum: ` 0 `; format: ` "uint64" ` |
| ` format ` | ` integer ` | Yes | The data's format number as saved; 0 when unknown. | minimum: ` 0 `; format: ` "uint32" ` |
| ` name ` | ` string ` | Yes | The plugin's name: the installed plugin's, else the one its data records, else its id. |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` plugin_version ` | ` string ` | Yes | The version of the plugin that last wrote the data ("" when unknown). |  |
| ` read_only ` | ` boolean ` | Yes | Whether the data is only kept, not changed, here (every status but ready and migrate). |  |
| ` status ` | [` DataStatus `](#output-json-schema-type-datastatus) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` installed_version ` | ` string \| null ` | No | The installed plugin's version, when it is installed. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DataStatus": {
      "description": "Whether the plugin that keeps some data can change it here.",
      "oneOf": [
        {
          "const": "ready",
          "description": "The plugin is installed, on, and writes this format.",
          "type": "string"
        },
        {
          "const": "migrate",
          "description": "The plugin is installed and on, and writes a newer format: it migrates the data when it next\nwrites it.",
          "type": "string"
        },
        {
          "const": "missing",
          "description": "The plugin isn't installed: the data is kept and saved back unchanged.",
          "type": "string"
        },
        {
          "const": "disabled",
          "description": "The plugin is installed but turned off.",
          "type": "string"
        },
        {
          "const": "older",
          "description": "The installed plugin keeps no data in designs, or keeps an older format than this data's.",
          "type": "string"
        }
      ]
    },
    "StoredPlugin": {
      "description": "One plugin's data in the open design, and whether that plugin can change it here.",
      "properties": {
        "bytes": {
          "description": "The bytes it keeps, its main document and files together.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "format": {
          "description": "The data's format number as saved; 0 when unknown.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "installed_version": {
          "description": "The installed plugin's version, when it is installed.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The plugin's name: the installed plugin's, else the one its data records, else its id.",
          "type": "string"
        },
        "plugin": {
          "type": "string"
        },
        "plugin_version": {
          "description": "The version of the plugin that last wrote the data (\"\" when unknown).",
          "type": "string"
        },
        "read_only": {
          "description": "Whether the data is only kept, not changed, here (every status but ready and migrate).",
          "type": "boolean"
        },
        "status": {
          "$ref": "#/$defs/DataStatus"
        }
      },
      "required": [
        "plugin",
        "name",
        "plugin_version",
        "format",
        "status",
        "read_only",
        "bytes"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The plugins that keep data in the open design.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "plugins": {
      "items": {
        "$ref": "#/$defs/StoredPlugin"
      },
      "type": "array"
    }
  },
  "required": [
    "plugins"
  ],
  "title": "StorageList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ plugins: [{plugin, name, plugin_version, format, installed_version?, status: ready|migrate|missing|disabled|older, read_only, bytes}], the plugins that keep data in the open design; reads plugin manifests, runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "storage.list",
  "label": "List Plugin Data",
  "panel": "",
  "params": "→ plugins: [{plugin, name, plugin_version, format, installed_version?, status: ready|migrate|missing|disabled|older, read_only, bytes}], the plugins that keep data in the open design; reads plugin manifests, runs no plugin code",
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
| [0.57.0](../../0.57.0/commands/storage.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/storage.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/storage.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/storage.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/storage.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/storage.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/storage.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/storage.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/storage.list.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
