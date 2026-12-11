{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "plugin.install",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/plugin.install.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/plugin.install.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/plugin.install.json)

## Input JSON Schema

Install a plugin from a \`.zip\`: \`plugin.json\` and its component at the top or in one folder.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.zip\` to install; subject to the caller's file scope. |  |
| ` approval ` | ` string \| null ` | No | Exact manifest-and-component hash from a reviewed dry run; a mismatch refuses installation. | default: ` null ` |
| ` approve ` | [` InstallApproval `](#input-json-schema-type-installapproval) \| ` null ` | No | Permissions approved by the host user. Omission grants nothing, even on replacement. |  |
| ` archive ` | ` string \| null ` | No | Exact \`.zip\` hash (\`archive\`) from a reviewed dry run; any changed file in the archive refuses installation. | default: ` null ` |
| ` dry_run ` | ` boolean ` | No | Check the \`.zip\` and describe the plugin; write nothing. | default: ` false ` |
| ` replace ` | ` boolean ` | No | Replace an installed plugin with the same id. Without it, that is refused. | default: ` false ` |


### Structure: ` approve `

- ` anyOf 1 ` — [` InstallApproval `](#input-json-schema-type-installapproval)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ApprovedFolder

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes | An existing absolute folder selected by the host user. |  |
| ` read ` | ` boolean ` | Yes |  |  |
| ` write ` | ` boolean ` | Yes |  |  |


#### Input JSON Schema type InstallApproval

` object `

A subset of the manifest's requested permissions; no unrequested access is accepted.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command_groups ` | ` array ` of (` string `) | No |  | default: ` [] ` |
| ` folders ` | ` array ` of ([` ApprovedFolder `](#input-json-schema-type-approvedfolder)) | No |  |  |
| ` input_folder ` | ` boolean ` | No | Let an importer read the other files in the folder of the file it opens; only when its manifest asks for \`input\_folder\`. | default: ` false ` |
| ` memory_mib ` | ` integer \| null ` | No | Memory in MiB to allow above the app's ceiling for plugins: exactly the manifest's \`runtime.limits.memory\_mib\`. Omitted: the plugin runs under the app's ceiling. | default: ` null `; minimum: ` 0 `; format: ` "uint" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ApprovedFolder": {
      "additionalProperties": false,
      "properties": {
        "name": {
          "type": "string"
        },
        "path": {
          "description": "An existing absolute folder selected by the host user.",
          "type": "string"
        },
        "read": {
          "type": "boolean"
        },
        "write": {
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "path",
        "read",
        "write"
      ],
      "type": "object"
    },
    "InstallApproval": {
      "additionalProperties": false,
      "description": "A subset of the manifest's requested permissions; no unrequested access is accepted.",
      "properties": {
        "command_groups": {
          "default": [],
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "folders": {
          "items": {
            "$ref": "#/$defs/ApprovedFolder"
          },
          "type": "array"
        },
        "input_folder": {
          "default": false,
          "description": "Let an importer read the other files in the folder of the file it opens; only when its\nmanifest asks for `input_folder`.",
          "type": "boolean"
        },
        "memory_mib": {
          "default": null,
          "description": "Memory in MiB to allow above the app's ceiling for plugins: exactly the manifest's\n`runtime.limits.memory_mib`. Omitted: the plugin runs under the app's ceiling.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Install a plugin from a `.zip`: `plugin.json` and its component at the top or in one folder.",
  "properties": {
    "approval": {
      "default": null,
      "description": "Exact manifest-and-component hash from a reviewed dry run; a mismatch refuses installation.",
      "type": [
        "string",
        "null"
      ]
    },
    "approve": {
      "anyOf": [
        {
          "$ref": "#/$defs/InstallApproval"
        },
        {
          "type": "null"
        }
      ],
      "description": "Permissions approved by the host user. Omission grants nothing, even on replacement."
    },
    "archive": {
      "default": null,
      "description": "Exact `.zip` hash (`archive`) from a reviewed dry run; any changed file in the archive refuses installation.",
      "type": [
        "string",
        "null"
      ]
    },
    "dry_run": {
      "default": false,
      "description": "Check the `.zip` and describe the plugin; write nothing.",
      "type": "boolean"
    },
    "path": {
      "description": "The `.zip` to install; subject to the caller's file scope.",
      "type": "string"
    },
    "replace": {
      "default": false,
      "description": "Replace an installed plugin with the same id. Without it, that is refused.",
      "type": "boolean"
    }
  },
  "required": [
    "path"
  ],
  "title": "InstallParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | SHA-256 of the exact manifest and component. Send it as \`approval\` after reviewing this reply. |  |
| ` archive ` | ` string ` | Yes | SHA-256 of the whole \`.zip\`. Send it as \`archive\` after reviewing this reply. |  |
| ` capabilities ` | ` array ` of (` string `) | Yes | Host capabilities it needs, as \`name@major.minor\`. |  |
| ` commands ` | ` array ` of (` string `) | Yes | App commands it calls. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` entries ` | ` array ` of (` string `) | Yes | Its entries, as namespaced commands (\`id.entry\`). |  |
| ` entry_points ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | Yes | Entry declarations, including where the host will show them. |  |
| ` folder ` | ` string ` | Yes | Its folder. |  |
| ` host_limits ` | [` HostLimits `](#output-json-schema-type-hostlimits) | Yes | The app's ceilings for plugins, before any approval. |  |
| ` id ` | ` string ` | Yes |  |  |
| ` installed ` | ` boolean ` | Yes | Whether it was written (false for a dry run). |  |
| ` name ` | ` string ` | Yes |  |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes | What it asks for: command groups, named folders, the clock. |  |
| ` version ` | ` string ` | Yes |  |  |
| ` limits ` | [` Limits `](#output-json-schema-type-limits) \| ` null ` | No | The fuel, memory and time it asks for. Memory above \`host\_limits\` is approved at install (\`approve.memory\_mib\`); fuel is not, and must fit \`host\_limits\`. |  |
| ` opens ` | ` array ` of (` string `) | No | For an importer: the file extensions it opens, lowercase, without the dot. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` replaces ` | ` string \| null ` | No | The installed plugin of the same id, \`name version\`, when there is one. |  |


### Structure: ` capabilities `

- ` Array item ` — ` string `

### Structure: ` commands `

- ` Array item ` — ` string `

### Structure: ` entries `

- ` Array item ` — ` string `

### Structure: ` entry_points `

- ` Array item ` — [` Entry `](#output-json-schema-type-entry)

### Structure: ` limits `

- ` anyOf 1 ` — [` Limits `](#output-json-schema-type-limits)
- ` anyOf 2 ` — ` null `

### Structure: ` opens `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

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
| ` stack_kib ` | ` integer \| null ` | No | The guest stack in KiB, when the default is too small (a real decoder needed about 16 MiB). | minimum: ` 0 `; format: ` "uint32" ` |


#### Output JSON Schema type Permissions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes |  | default: ` false ` |
| ` command_groups ` | ` array ` of (` string `) | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's. | default: ` [] ` |
| ` files ` | ` array ` of ([` FilePermission `](#output-json-schema-type-filepermission)) | Yes |  | default: ` [] ` |
| ` input_folder ` | ` boolean ` | Yes | An importer may read the other files in the folder of the file it imports (an assembly's parts), through \`source\`. Nothing outside that folder, and only during that one import. | default: ` false ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants. | default: ` false ` |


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
      "description": "SHA-256 of the exact manifest and component. Send it as `approval` after reviewing this reply.",
      "type": "string"
    },
    "archive": {
      "description": "SHA-256 of the whole `.zip`. Send it as `archive` after reviewing this reply.",
      "type": "string"
    },
    "capabilities": {
      "description": "Host capabilities it needs, as `name@major.minor`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "commands": {
      "description": "App commands it calls.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "description": {
      "type": "string"
    },
    "entries": {
      "description": "Its entries, as namespaced commands (`id.entry`).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "entry_points": {
      "description": "Entry declarations, including where the host will show them.",
      "items": {
        "$ref": "#/$defs/Entry"
      },
      "type": "array"
    },
    "folder": {
      "description": "Its folder.",
      "type": "string"
    },
    "host_limits": {
      "$ref": "#/$defs/HostLimits",
      "description": "The app's ceilings for plugins, before any approval."
    },
    "id": {
      "type": "string"
    },
    "installed": {
      "description": "Whether it was written (false for a dry run).",
      "type": "boolean"
    },
    "limits": {
      "anyOf": [
        {
          "$ref": "#/$defs/Limits"
        },
        {
          "type": "null"
        }
      ],
      "description": "The fuel, memory and time it asks for. Memory above `host_limits` is approved at install\n(`approve.memory_mib`); fuel is not, and must fit `host_limits`."
    },
    "name": {
      "type": "string"
    },
    "opens": {
      "description": "For an importer: the file extensions it opens, lowercase, without the dot.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "permissions": {
      "$ref": "#/$defs/Permissions",
      "description": "What it asks for: command groups, named folders, the clock."
    },
    "replaces": {
      "description": "The installed plugin of the same id, `name version`, when there is one.",
      "type": [
        "string",
        "null"
      ]
    },
    "version": {
      "type": "string"
    }
  },
  "required": [
    "approval",
    "archive",
    "id",
    "name",
    "version",
    "description",
    "capabilities",
    "permissions",
    "host_limits",
    "commands",
    "entries",
    "entry_points",
    "installed",
    "folder"
  ],
  "title": "InstallResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: plugin .zip, approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "plugin.install",
  "label": "Install Plugin",
  "panel": "",
  "params": "path: plugin .zip, approval?: exact hash from a reviewed dry run (mismatch refuses installation), archive?: exact .zip hash from that dry run (any changed file refuses installation), replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool, approve?: {command_groups, folders: [{name, path, read, write}], memory_mib?: exactly the manifest's limits.memory_mib, allowed above the user's ceiling for this package, input_folder?: bool, only for an importer that asks for it}; validates requested approvals and checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.install.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/plugin.install.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.install.md) | metadata changed | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.install.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.install.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/plugin.install.md) | metadata changed | input: modified, output: modified |
| [0.50.0](../../0.50.0/commands/plugin.install.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.install.md) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/plugin.install.md) | metadata changed | input: modified, output: modified |
| 0.45.0 (current) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/plugin.install.md) | metadata changed | input: modified, output: modified |
| [0.42.0](../../0.42.0/commands/plugin.install.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
