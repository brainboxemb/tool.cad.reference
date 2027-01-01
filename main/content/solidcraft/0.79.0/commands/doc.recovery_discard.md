{
  "referenceBackend": "solidcraft",
  "referenceCategory": "doc",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "doc.recovery_discard",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/doc.recovery_discard.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/doc.recovery_discard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/doc.recovery_discard.json)

## Input JSON Schema

Delete one autosaved design, or all of them.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all ` | ` boolean \| null ` | No | Delete every entry left by an app that is no longer running. Default: false. | default: ` null ` |
| ` dir ` | ` string \| null ` | No | The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value. | default: ` null ` |
| ` id ` | ` string \| null ` | No | The entry to delete: an \`id\` from \`doc.recovery\_list\`. Needed unless \`all\` is true, and ignored then. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete one autosaved design, or all of them.",
  "properties": {
    "all": {
      "default": null,
      "description": "Delete every entry left by an app that is no longer running. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "dir": {
      "default": null,
      "description": "The recovery folder. Default: the app's own; a blank value, or one of 4096 bytes or more, counts as no value.",
      "type": [
        "string",
        "null"
      ]
    },
    "id": {
      "default": null,
      "description": "The entry to delete: an `id` from `doc.recovery_list`. Needed unless `all` is true, and\nignored then.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "RecoveryDiscardParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`doc.recovery\_discard\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` discarded ` | ` array ` of (` string `) | Yes | The ids deleted. |  |
| ` after_batch ` | ` array ` of (` string `) | No | The ids that are deleted once the batch this is a step of stands. One taken back keeps them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` after_batch `

- ` Array item ` — ` string `

### Structure: ` discarded `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `doc.recovery_discard` returns.",
  "properties": {
    "after_batch": {
      "description": "The ids that are deleted once the batch this is a step of stands. One taken back keeps them.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "discarded": {
      "description": "The ids deleted.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "discarded"
  ],
  "title": "RecoveryDiscardResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id, or all: true; dir?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "doc.recovery_discard",
  "label": "Discard Recovered Design",
  "panel": "",
  "params": "id, or all: true; dir?",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
