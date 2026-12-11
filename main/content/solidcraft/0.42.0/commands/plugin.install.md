{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "plugin.install",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/plugin.install.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/plugin.install.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/plugin.install.json)

## Input JSON Schema

Install a plugin from a \`.zip\`: \`plugin.json\` and its component at the top or in one folder.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The \`.zip\` to install; subject to the caller's file scope. |  |
| ` dry_run ` | ` boolean ` | No | Check the \`.zip\` and describe the plugin; write nothing. | default: ` false ` |
| ` replace ` | ` boolean ` | No | Replace an installed plugin with the same id. Without it, that is refused. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Install a plugin from a `.zip`: `plugin.json` and its component at the top or in one folder.",
  "properties": {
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
| ` capabilities ` | ` array ` of (` string `) | Yes | Host capabilities it needs, as \`name@major.minor\`. |  |
| ` commands ` | ` array ` of (` string `) | Yes | App commands it calls. |  |
| ` description ` | ` string ` | Yes |  |  |
| ` entries ` | ` array ` of (` string `) | Yes | Its entries, as namespaced commands (\`id.entry\`). |  |
| ` folder ` | ` string ` | Yes | Its folder. |  |
| ` id ` | ` string ` | Yes |  |  |
| ` installed ` | ` boolean ` | Yes | Whether it was written (false for a dry run). |  |
| ` name ` | ` string ` | Yes |  |  |
| ` permissions ` | [` Permissions `](#output-json-schema-type-permissions) | Yes | What it asks for: command groups, named folders, the clock. |  |
| ` version ` | ` string ` | Yes |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` replaces ` | ` string \| null ` | No | The installed plugin of the same id, \`name version\`, when there is one. |  |


### Structure: ` capabilities `

- ` Array item ` — ` string `

### Structure: ` commands `

- ` Array item ` — ` string `

### Structure: ` entries `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FilePermission

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` read ` | ` boolean ` | Yes |  | default: ` false ` |
| ` write ` | ` boolean ` | Yes |  | default: ` false ` |


#### Output JSON Schema type Permissions

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clock ` | ` boolean ` | Yes |  | default: ` false ` |
| ` command_groups ` | ` array ` of (` string `) | Yes | Sensitive command groups the plugin asks for, such as \`file\` or \`doc\`. Each is refused unless the app grants it too; which groups exist is the app's. | default: ` [] ` |
| ` files ` | ` array ` of ([` FilePermission `](#output-json-schema-type-filepermission)) | Yes |  | default: ` [] ` |
| ` net ` | ` boolean ` | Yes | Reserved: refused in this API regardless of app grants. | default: ` false ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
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
    "folder": {
      "description": "Its folder.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "installed": {
      "description": "Whether it was written (false for a dry run).",
      "type": "boolean"
    },
    "name": {
      "type": "string"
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
    "id",
    "name",
    "version",
    "description",
    "capabilities",
    "permissions",
    "commands",
    "entries",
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
path: plugin .zip, replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool; checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "plugin.install",
  "label": "Install Plugin",
  "panel": "",
  "params": "path: plugin .zip, replace?: bool (required to replace an installed plugin of the same id), dry_run?: bool; checks the .zip (one plugin, safe paths, size caps, manifest) and unpacks it into the plugins folder; runs no plugin code",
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
| [0.45.0](../../0.45.0/commands/plugin.install.md) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/plugin.install.md) | metadata changed | input: modified, output: modified |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
