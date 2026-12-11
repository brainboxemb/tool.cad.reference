{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "plugin.grants",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/plugin.grants.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/plugin.grants.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/plugin.grants.json)

Plugin Approvals

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "GrantsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` grants ` | ` array ` of ([` StoredGrant `](#output-json-schema-type-storedgrant)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` grants `

- ` Array item ` — [` StoredGrant `](#output-json-schema-type-storedgrant)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FileGrant

` object `

A named folder resolved by the app after user approval, never a guest-supplied root.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` folder ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` read ` | ` boolean ` | Yes |  |  |
| ` write ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type GrantStatus

` "current" ` \| ` "changed" ` \| ` "not_installed" ` \| ` "unreadable" `

Whether a stored approval still applies to the installed plugin.

- ` oneOf 1 ` — ` "current" `: It was approved for the installed manifest and component.
- ` oneOf 2 ` — ` "changed" `: The installed plugin changed since: it runs only after it is installed and approved again.
- ` oneOf 3 ` — ` "not_installed" `: No plugin of this id is installed.
- ` oneOf 4 ` — ` "unreadable" `: The installed plugin could not be read (the caller's file scope, a damaged package).

#### Output JSON Schema type StoredGrant

` object `

What the user approved for one plugin.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command_groups ` | ` array ` of (` string `) | Yes |  |  |
| ` folders ` | ` array ` of ([` FileGrant `](#output-json-schema-type-filegrant)) | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` package_hash ` | ` string \| null ` | Yes | The exact manifest and component approved (\`approval\` of \`plugin.install\`); none for a record from before approvals were bound to a package, which needs approval again. |  |
| ` status ` | [` GrantStatus `](#output-json-schema-type-grantstatus) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fuel ` | ` integer \| null ` | No | Fuel approved above Max plugin fuel for this exact package, up to \`MAX\_APPROVED\_FUEL\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` input_folder ` | ` boolean ` | No | Whether an importer may read the files beside the one it opens. |  |
| ` memory_mib ` | ` integer \| null ` | No | Memory in MiB approved above the app's ceiling for plugins. | minimum: ` 0 `; format: ` "uint" ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FileGrant": {
      "additionalProperties": false,
      "description": "A named folder resolved by the app after user approval, never a guest-supplied root.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folder": {
          "type": "string"
        },
        "name": {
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
        "folder",
        "read",
        "write"
      ],
      "type": "object"
    },
    "GrantStatus": {
      "description": "Whether a stored approval still applies to the installed plugin.",
      "oneOf": [
        {
          "const": "current",
          "description": "It was approved for the installed manifest and component.",
          "type": "string"
        },
        {
          "const": "changed",
          "description": "The installed plugin changed since: it runs only after it is installed and approved again.",
          "type": "string"
        },
        {
          "const": "not_installed",
          "description": "No plugin of this id is installed.",
          "type": "string"
        },
        {
          "const": "unreadable",
          "description": "The installed plugin could not be read (the caller's file scope, a damaged package).",
          "type": "string"
        }
      ]
    },
    "StoredGrant": {
      "description": "What the user approved for one plugin.",
      "properties": {
        "command_groups": {
          "items": {
            "type": "string"
          },
          "type": "array",
          "uniqueItems": true
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folders": {
          "items": {
            "$ref": "#/$defs/FileGrant"
          },
          "type": "array"
        },
        "fuel": {
          "description": "Fuel approved above Max plugin fuel for this exact package, up to `MAX_APPROVED_FUEL`.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "id": {
          "type": "string"
        },
        "input_folder": {
          "description": "Whether an importer may read the files beside the one it opens.",
          "type": "boolean"
        },
        "memory_mib": {
          "description": "Memory in MiB approved above the app's ceiling for plugins.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "package_hash": {
          "description": "The exact manifest and component approved (`approval` of `plugin.install`); none for a\nrecord from before approvals were bound to a package, which needs approval again.",
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/GrantStatus"
        }
      },
      "required": [
        "id",
        "status",
        "package_hash",
        "command_groups",
        "folders"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "grants": {
      "items": {
        "$ref": "#/$defs/StoredGrant"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "grants"
  ],
  "title": "GrantsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
What the user approved for each plugin (command groups, folders, memory, input_folder), the package each approval is bound to and its status: current, changed (install and approve again), not_installed or unreadable; runs no plugin code
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.grants",
  "label": "Plugin Approvals",
  "panel": "",
  "params": "What the user approved for each plugin (command groups, folders, memory, input_folder), the package each approval is bound to and its status: current, changed (install and approve again), not_installed or unreadable; runs no plugin code",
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
| [0.57.0](../../0.57.0/commands/plugin.grants.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.grants.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plugin.grants.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.grants.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.grants.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plugin.grants.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plugin.grants.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.grants.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.grants.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
