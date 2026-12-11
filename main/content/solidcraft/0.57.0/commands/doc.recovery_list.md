{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "doc.recovery_list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/doc.recovery_list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/doc.recovery_list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/doc.recovery_list.json)

## Input JSON Schema

List the designs that apps which crashed, or closed with unsaved changes, autosaved. Nothing is changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dir ` | ` string \| null ` | No | The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the designs that apps which crashed, or closed with unsaved changes, autosaved. Nothing is\nchanged.",
  "properties": {
    "dir": {
      "default": null,
      "description": "The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "RecoveryListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.recovery\_list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` designs ` | ` array ` of ([` RecoveredDesign `](#output-json-schema-type-recovereddesign)) | Yes | The designs, the newest first (at most 1000). |  |
| ` dir ` | ` string ` | Yes | The recovery folder that was read. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` designs `

- ` Array item ` — [` RecoveredDesign `](#output-json-schema-type-recovereddesign)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RecoveredDesign

` object `

One autosaved design that can be recovered.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` integer ` | Yes | How many features the design had. | minimum: ` 0 `; format: ` "uint" ` |
| ` id ` | ` string ` | Yes | The entry's id, for \`doc.recover\` and \`doc.recovery\_discard\`. |  |
| ` name ` | ` string ` | Yes | The design's name. |  |
| ` path ` | ` string \| null ` | Yes | The design's file, or null when it never had one. |  |
| ` saved_at ` | ` integer ` | Yes | When it was autosaved (Unix seconds). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RecoveredDesign": {
      "description": "One autosaved design that can be recovered.",
      "properties": {
        "features": {
          "description": "How many features the design had.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The entry's id, for `doc.recover` and `doc.recovery_discard`.",
          "type": "string"
        },
        "name": {
          "description": "The design's name.",
          "type": "string"
        },
        "path": {
          "description": "The design's file, or null when it never had one.",
          "type": [
            "string",
            "null"
          ]
        },
        "saved_at": {
          "description": "When it was autosaved (Unix seconds).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "id",
        "path",
        "name",
        "saved_at",
        "features"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `doc.recovery_list` returns.",
  "properties": {
    "designs": {
      "description": "The designs, the newest first (at most 1000).",
      "items": {
        "$ref": "#/$defs/RecoveredDesign"
      },
      "type": "array"
    },
    "dir": {
      "description": "The recovery folder that was read.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "dir",
    "designs"
  ],
  "title": "RecoveryListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
dir? (default: the recovery folder) → designs autosaved by apps that crashed or closed with unsaved changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "doc.recovery_list",
  "label": "Recoverable Designs",
  "panel": "",
  "params": "dir? (default: the recovery folder) → designs autosaved by apps that crashed or closed with unsaved changes",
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
| [0.61.0](../../0.61.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/doc.recovery_list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/doc.recovery_list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/doc.recovery_list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
