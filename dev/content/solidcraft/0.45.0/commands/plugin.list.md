{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "plugin.list",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/plugin.list.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/plugin.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/plugin.list.json)

List Plugins

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "ListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` plugins ` | ` array ` of ([` ListedPlugin `](#output-json-schema-type-listedplugin)) | Yes |  |  |
| ` importers ` | ` array ` of ([` ImporterInfo `](#output-json-schema-type-importerinfo)) | No | The installed, enabled importers: the files \`doc.open\` and \`file.import\` open with them. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` importers `

- ` Array item ` — [` ImporterInfo `](#output-json-schema-type-importerinfo)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` plugins `

- ` Array item ` — [` ListedPlugin `](#output-json-schema-type-listedplugin)

### Referenced types

#### Output JSON Schema type Effect

` "read" ` \| ` "edit" ` \| ` "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### Output JSON Schema type Entry

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions an importer claims: lowercase, without the dot. Empty for a command. |  |
| ` input_schema ` | ` any ` | Yes |  |  |
| ` kind ` | [` EntryKind `](#output-json-schema-type-entrykind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` slots ` | ` array ` of ([` UiSlot `](#output-json-schema-type-uislot)) | Yes |  |  |


#### Output JSON Schema type EntryKind

` string `

What an entry is: a command the plugin runs on the open design, or an importer that turns a file of a claimed extension into a new design. enum: ` ["command", "importer"] `


#### Output JSON Schema type FilePermission

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` read ` | ` boolean ` | Yes |  | default: ` false ` |
| ` write ` | ` boolean ` | Yes |  | default: ` false ` |


#### Output JSON Schema type ImporterInfo

` object `

An installed importer entry.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions it claims, lowercase, without the dot. |  |
| ` id ` | ` string ` | Yes | \`plugin\_id.entry\`: what \`format\` names. |  |
| ` input_schema ` | ` not specified ` | Yes | Its options, as a JSON schema. |  |
| ` name ` | ` string ` | Yes | The plugin's name. |  |


#### Output JSON Schema type Limits

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_mib ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` stack_kib ` | ` integer \| null ` | No | The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB). | minimum: ` 0 `; format: ` "uint32" ` |


#### Output JSON Schema type ListedPlugin

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array ` of (` string `) | Yes |  |  |
| ` disabled ` | ` boolean ` | Yes |  |  |
| ` manifest ` | [` Manifest `](#output-json-schema-type-manifest) | Yes |  |  |


#### Output JSON Schema type Manifest

` object `

Metadata is inert; executing its runtime still requires the app's explicit approval.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` capabilities ` | ` array ` of (` string `) | Yes | The host capabilities the plugin needs, as \`name@major.minor\` (\`commands@0.1\`). A runtime needs \`commands\`. The host refuses a capability it does not serve, before any code runs. | default: ` [] ` |
| ` description ` | ` string ` | Yes |  | default: ` "" ` |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` version ` | ` string ` | Yes |  |  |
| ` runtime ` | [` RuntimeManifest `](#output-json-schema-type-runtimemanifest) \| ` null ` | No |  |  |


#### Output JSON Schema type Permissions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes |  | default: ` false ` |
| ` command_groups ` | ` array ` of (` string `) | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's. | default: ` [] ` |
| ` files ` | ` array ` of ([` FilePermission `](#output-json-schema-type-filepermission)) | Yes |  | default: ` [] ` |
| ` input_folder ` | ` boolean ` | Yes | An importer may read the other files in the folder of the file it imports (an assembly's parts), through \`source\`. Nothing outside that folder, and only during that one import. | default: ` false ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants. | default: ` false ` |


#### Output JSON Schema type RuntimeManifest

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array ` of (` string `) | Yes | Exact app command ids, intersected with the app catalog by the runtime. |  |
| ` entries ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | Yes |  |  |
| ` limits ` | [` Limits `](#output-json-schema-type-limits) | Yes |  | default: ` {"deadline_ms": 5000, "fuel": 10000000, "memory_mib": 64} ` |
| ` module ` | ` string ` | Yes | A single file name within the package, never a directory or absolute path. |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes |  | default: ` {"clock": false, "command_groups": [], "files": [], "input_folder": false, "net": false} ` |
| ` data_format ` | ` integer \| null ` | No | The format number of the data the plugin keeps in a design (capability \`storage@0.1\`), 1 or more. The app stamps it on what the plugin saves; data saved with a higher number (by a newer version of the plugin) is read-only to this version, and a lower one tells the plugin to migrate it. | minimum: ` 0 `; format: ` "uint32" ` |


#### Output JSON Schema type UiSlot

` object ` \| ` object `

Apps decide which named slots exist. Plugins only declare placement preferences.

- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "menu" ` (required in this object)
    - ` name ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` name ` — ` string ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Effect": {
      "oneOf": [
        {
          "const": "read",
          "description": "Reads the open design and changes nothing.",
          "type": "string"
        },
        {
          "const": "edit",
          "description": "Changes the open design.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Opens a file as a new design and leaves the open one as it is: every importer's effect.",
          "type": "string"
        }
      ]
    },
    "Entry": {
      "properties": {
        "effect": {
          "$ref": "#/$defs/Effect"
        },
        "extensions": {
          "description": "The file extensions an importer claims: lowercase, without the dot. Empty for a command.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "input_schema": true,
        "kind": {
          "$ref": "#/$defs/EntryKind"
        },
        "name": {
          "type": "string"
        },
        "slots": {
          "items": {
            "$ref": "#/$defs/UiSlot"
          },
          "type": "array"
        }
      },
      "required": [
        "name",
        "kind",
        "extensions",
        "effect",
        "input_schema",
        "slots"
      ],
      "type": "object"
    },
    "EntryKind": {
      "description": "What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design.",
      "enum": [
        "command",
        "importer"
      ],
      "type": "string"
    },
    "FilePermission": {
      "additionalProperties": false,
      "properties": {
        "name": {
          "type": "string"
        },
        "read": {
          "default": false,
          "type": "boolean"
        },
        "write": {
          "default": false,
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "read",
        "write"
      ],
      "type": "object"
    },
    "ImporterInfo": {
      "description": "An installed importer entry.",
      "properties": {
        "extensions": {
          "description": "The file extensions it claims, lowercase, without the dot.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "id": {
          "description": "`plugin_id.entry`: what `format` names.",
          "type": "string"
        },
        "input_schema": {
          "description": "Its options, as a JSON schema."
        },
        "name": {
          "description": "The plugin's name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "extensions",
        "input_schema"
      ],
      "type": "object"
    },
    "Limits": {
      "additionalProperties": false,
      "properties": {
        "deadline_ms": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "fuel": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "memory_mib": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "stack_kib": {
          "description": "The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB).",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "fuel",
        "memory_mib",
        "deadline_ms"
      ],
      "type": "object"
    },
    "ListedPlugin": {
      "properties": {
        "commands": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "disabled": {
          "type": "boolean"
        },
        "manifest": {
          "$ref": "#/$defs/Manifest"
        }
      },
      "required": [
        "manifest",
        "commands",
        "disabled"
      ],
      "type": "object"
    },
    "Manifest": {
      "additionalProperties": false,
      "description": "Metadata is inert; executing its runtime still requires the app's explicit approval.",
      "properties": {
        "capabilities": {
          "default": [],
          "description": "The host capabilities the plugin needs, as `name@major.minor` (`commands@0.1`). A runtime\nneeds `commands`. The host refuses a capability it does not serve, before any code runs.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "description": {
          "default": "",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "runtime": {
          "anyOf": [
            {
              "$ref": "#/$defs/RuntimeManifest"
            },
            {
              "type": "null"
            }
          ]
        },
        "version": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "version",
        "description",
        "capabilities"
      ],
      "type": "object"
    },
    "Permissions": {
      "additionalProperties": false,
      "properties": {
        "clock": {
          "default": false,
          "type": "boolean"
        },
        "command_groups": {
          "default": [],
          "description": "Sensitive command groups the plugin asks for, such as `file` or `doc`. Each is refused\nunless the app grants it too; which groups exist is the app's.",
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "files": {
          "default": [],
          "items": {
            "$ref": "#/$defs/FilePermission"
          },
          "type": "array"
        },
        "input_folder": {
          "default": false,
          "description": "An importer may read the other files in the folder of the file it imports (an assembly's\nparts), through `source`. Nothing outside that folder, and only during that one import.",
          "type": "boolean"
        },
        "net": {
          "default": false,
          "description": "Reserved: refused in this API regardless of app grants.",
          "type": "boolean"
        }
      },
      "required": [
        "files",
        "clock",
        "command_groups",
        "input_folder",
        "net"
      ],
      "type": "object"
    },
    "RuntimeManifest": {
      "additionalProperties": false,
      "properties": {
        "commands": {
          "description": "Exact app command ids, intersected with the app catalog by the runtime.",
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "data_format": {
          "description": "The format number of the data the plugin keeps in a design (capability `storage@0.1`),\n1 or more. The app stamps it on what the plugin saves; data saved with a higher number\n(by a newer version of the plugin) is read-only to this version, and a lower one tells the\nplugin to migrate it.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "entries": {
          "items": {
            "$ref": "#/$defs/Entry"
          },
          "type": "array"
        },
        "limits": {
          "$ref": "#/$defs/Limits",
          "default": {
            "deadline_ms": 5000,
            "fuel": 10000000,
            "memory_mib": 64
          }
        },
        "module": {
          "description": "A single file name within the package, never a directory or absolute path.",
          "type": "string"
        },
        "permissions": {
          "$ref": "#/$defs/Permissions",
          "default": {
            "clock": false,
            "command_groups": [],
            "files": [],
            "input_folder": false,
            "net": false
          }
        }
      },
      "required": [
        "module",
        "entries",
        "commands",
        "limits",
        "permissions"
      ],
      "type": "object"
    },
    "UiSlot": {
      "description": "Apps decide which named slots exist. Plugins only declare placement preferences.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "menu",
              "type": "string"
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "name"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "ribbon",
              "type": "string"
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "name"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "importers": {
      "description": "The installed, enabled importers: the files `doc.open` and `file.import` open with them.",
      "items": {
        "$ref": "#/$defs/ImporterInfo"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plugins": {
      "items": {
        "$ref": "#/$defs/ListedPlugin"
      },
      "type": "array"
    }
  },
  "required": [
    "plugins"
  ],
  "title": "ListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
List inspected and installed plugin manifests, namespaced entries, declared effects and input schemas; no plugin code runs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.list",
  "label": "List Plugins",
  "panel": "",
  "params": "List inspected and installed plugin manifests, namespaced entries, declared effects and input schemas; no plugin code runs",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/plugin.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.list.md) | unchanged | output: modified |
| [0.53.0](../../0.53.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/plugin.list.md) | unchanged | output: modified |
| 0.45.0 (current) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/plugin.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
