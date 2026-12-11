{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "plugin.inspect",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/plugin.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/plugin.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/plugin.inspect.json)

Inspect Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | Package folder containing plugin.json and its component; subject to the caller's file scope. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "path": {
      "description": "Package folder containing plugin.json and its component; subject to the caller's file scope.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "InspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | SHA-256 of the exact manifest bytes and component. Review the manifest before using it. |  |
| ` host_limits ` | [` HostLimits `](#output-json-schema-type-hostlimits) | Yes |  |  |
| ` manifest ` | [` Manifest `](#output-json-schema-type-manifest) | Yes |  |  |
| ` within_host_limits ` | ` boolean ` | Yes | Whether the requested resources fit the current user ceilings; not an execution grant. |  |
| ` limits_error ` | ` string \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Effect

` string `

enum: ` ["read", "edit"] `


#### Output JSON Schema type Entry

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` input_schema ` | ` any ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` slots ` | ` array ` of ([` UiSlot `](#output-json-schema-type-uislot)) | Yes |  |  |


#### Output JSON Schema type FilePermission

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` read ` | ` boolean ` | Yes |  | default: ` false ` |
| ` write ` | ` boolean ` | Yes |  | default: ` false ` |


#### Output JSON Schema type HostLimits

` object `

User-owned ceilings, separate from the package's exact content-approved request.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max_fuel ` | ` integer ` | Yes |  | default: ` 100000000000 `; minimum: ` 0 `; format: ` "uint64" ` |
| ` max_memory_mib ` | ` integer ` | Yes |  | default: ` 128 `; minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type Limits

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_mib ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |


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
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants. | default: ` false ` |


#### Output JSON Schema type RuntimeManifest

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` commands ` | ` array ` of (` string `) | Yes | Exact app command ids, intersected with the app catalog by the runtime. |  |
| ` entries ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | Yes |  |  |
| ` limits ` | [` Limits `](#output-json-schema-type-limits) | Yes |  | default: ` {"deadline_ms": 5000, "fuel": 10000000, "memory_mib": 64} ` |
| ` module ` | ` string ` | Yes | A single file name within the package, never a directory or absolute path. |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes |  | default: ` {"clock": false, "command_groups": [], "files": [], "net": false} ` |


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
    "HostLimits": {
      "additionalProperties": false,
      "description": "User-owned ceilings, separate from the package's exact content-approved request.",
      "properties": {
        "max_fuel": {
          "default": 100000000000,
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "max_memory_mib": {
          "default": 128,
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "max_fuel",
        "max_memory_mib"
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
    "approval": {
      "description": "SHA-256 of the exact manifest bytes and component. Review the manifest before using it.",
      "type": "string"
    },
    "host_limits": {
      "$ref": "#/$defs/HostLimits"
    },
    "limits_error": {
      "type": [
        "string",
        "null"
      ]
    },
    "manifest": {
      "$ref": "#/$defs/Manifest"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "within_host_limits": {
      "description": "Whether the requested resources fit the current user ceilings; not an execution grant.",
      "type": "boolean"
    }
  },
  "required": [
    "manifest",
    "approval",
    "host_limits",
    "within_host_limits"
  ],
  "title": "InspectResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: plugin package folder; returns inert manifest and approval hash covering manifest and component; runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.inspect",
  "label": "Inspect Plugin",
  "panel": "",
  "params": "path: plugin package folder; returns inert manifest and approval hash covering manifest and component; runs no plugin code",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/plugin.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.53.0](../../0.53.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.inspect.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/plugin.inspect.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
