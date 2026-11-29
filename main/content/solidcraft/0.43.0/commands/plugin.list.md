{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "plugin.list",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/plugin.list.html"
}

List Plugins

[Registry JSON](../../../../solidcraft/0.43.0/commands/plugin.list.json)

[Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/plugin.list.json)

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

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` plugins ` | ` array<ListedPlugin> ` | Yes |  |
| ` param_warnings ` | ` array<string> ` | No |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` plugins `

- ` Array item ` — ` ListedPlugin `

### Referenced types

#### ` Effect `

` string `

enum: ` ["read", "edit"] `


#### ` Entry `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` effect ` | ` Effect ` | Yes |  |
| ` input_schema ` | ` any ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` slots ` | ` array<UiSlot> ` | Yes |  |


#### ` FilePermission `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |
| ` read ` | ` boolean ` | Yes | default: ` false ` |
| ` write ` | ` boolean ` | Yes | default: ` false ` |


#### ` Limits `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_mib ` | ` integer ` | Yes | minimum: ` 0 `; format: ` "uint" ` |


#### ` ListedPlugin `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` commands ` | ` array<string> ` | Yes |  |
| ` disabled ` | ` boolean ` | Yes |  |
| ` manifest ` | ` Manifest ` | Yes |  |


#### ` Manifest `

` object `

Metadata is inert; executing its runtime still requires the app's explicit approval.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` capabilities ` | ` array<string> ` | Yes | The host capabilities the plugin needs, as \`name@major.minor\` (\`commands@0.1\`). A runtime needs \`commands\`. The host refuses a capability it does not serve, before any code runs.; default: ` [] ` |
| ` description ` | ` string ` | Yes | default: ` "" ` |
| ` id ` | ` string ` | Yes |  |
| ` name ` | ` string ` | Yes |  |
| ` version ` | ` string ` | Yes |  |
| ` runtime ` | ` RuntimeManifest \| null ` | No |  |


#### ` Permissions `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes | default: ` false ` |
| ` command_groups ` | ` array<string> ` | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's.; default: ` [] ` |
| ` files ` | ` array<FilePermission> ` | Yes | default: ` [] ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants.; default: ` false ` |


#### ` RuntimeManifest `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` commands ` | ` array<string> ` | Yes | Exact app command ids, intersected with the app catalog by the runtime. |
| ` entries ` | ` array<Entry> ` | Yes |  |
| ` limits ` | ` Limits ` | Yes | default: ` {"deadline_ms": 5000, "fuel": 10000000, "memory_mib": 64} ` |
| ` module ` | ` string ` | Yes | A single file name within the package, never a directory or absolute path. |
| ` permissions ` | ` Permissions ` | Yes | default: ` {"clock": false, "command_groups": [], "files": [], "net": false} ` |


#### ` UiSlot `

` object \| object `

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
      "enum": [
        "read",
        "edit"
      ],
      "type": "string"
    },
    "Entry": {
      "properties": {
        "effect": {
          "$ref": "#/$defs/Effect"
        },
        "input_schema": true,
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
        "effect",
        "input_schema",
        "slots"
      ],
      "type": "object"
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
| [0.50.0](../../0.50.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.list.md) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/plugin.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.list.md) | unchanged | output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
