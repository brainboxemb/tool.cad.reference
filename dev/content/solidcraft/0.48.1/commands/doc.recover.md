{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "doc.recover",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/doc.recover.html"
}

[Registry JSON](../../../../solidcraft/0.48.1/commands/doc.recover.json) · [Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/doc.recover.json)

## Input JSON Schema

Open an autosaved design, replacing the open design, with its file path and as unsaved.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | The entry to open: an \`id\` from \`doc.recovery\_list\`. |  |
| ` dir ` | ` string \| null ` | No | The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value. | default: ` null ` |
| ` discard ` | ` boolean \| null ` | No | Delete the entry once the design is open. Default: false. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open an autosaved design, replacing the open design, with its file path and as unsaved.",
  "properties": {
    "dir": {
      "default": null,
      "description": "The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value.",
      "type": [
        "string",
        "null"
      ]
    },
    "discard": {
      "default": null,
      "description": "Delete the entry once the design is open. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "id": {
      "description": "The entry to open: an `id` from `doc.recovery_list`.",
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "title": "RecoverParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.recover\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` id ` | ` string ` | Yes | The entry opened. |  |
| ` name ` | ` string ` | Yes | The name the entry was saved under. |  |
| ` path ` | ` string \| null ` | Yes | The design's file, or null when it never had one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `doc.recover` returns.",
  "properties": {
    "errors": {
      "description": "How many of them failed to evaluate.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "How many features the design has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "description": "The entry opened.",
      "type": "string"
    },
    "name": {
      "description": "The name the entry was saved under.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The design's file, or null when it never had one.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "id",
    "path",
    "name",
    "features",
    "errors"
  ],
  "title": "RecoverResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open) — opens it with its file path, unsaved
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "doc.recover",
  "label": "Recover Design",
  "panel": "",
  "params": "id (from doc.recovery_list); dir?; discard?: bool (delete the entry once open) — opens it with its file path, unsaved",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/doc.recover.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/doc.recover.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/doc.recover.md) | metadata changed | input: modified, output: modified |
| 0.48.1 (current) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/doc.recover.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/doc.recover.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
