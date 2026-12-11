{
  "referenceBackend": "solidcraft",
  "referenceCategory": "engine",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "engine.describe",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/engine.describe.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/engine.describe.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/engine.describe.json)

## Input JSON Schema

Which command to describe.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id, such as \`solid.extrude\`. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Which command to describe.",
  "properties": {
    "command": {
      "description": "The command's id, such as `solid.extrude`.",
      "type": "string"
    }
  },
  "required": [
    "command"
  ],
  "title": "DescribeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`engine.describe\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` input ` | ` not specified ` | Yes | The parameters' JSON Schema, or \`null\` when the command has no contract yet. |  |
| ` label ` | ` string ` | Yes |  |  |
| ` output ` | ` not specified ` | Yes | The successful result's JSON Schema, or \`null\` when not described yet. |  |
| ` params ` | ` string ` | Yes | The command's parameter documentation, as prose. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `engine.describe` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "input": {
      "description": "The parameters' JSON Schema, or `null` when the command has no contract yet."
    },
    "label": {
      "type": "string"
    },
    "output": {
      "description": "The successful result's JSON Schema, or `null` when not described yet."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "params": {
      "description": "The command's parameter documentation, as prose.",
      "type": "string"
    }
  },
  "required": [
    "id",
    "label",
    "params",
    "input",
    "output"
  ],
  "title": "DescribeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
command: a command id. Returns {id, label, params, input, output} (and param_warnings in the warn parameter-check mode): the command's parameter documentation and, once the command has a typed contract, the JSON Schemas (2020-12) of its parameters and of a successful result (null otherwise). Read-only.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "engine.describe",
  "label": "Describe Command",
  "panel": "",
  "params": "command: a command id. Returns {id, label, params, input, output} (and param_warnings in the warn parameter-check mode): the command's parameter documentation and, once the command has a typed contract, the JSON Schemas (2020-12) of its parameters and of a successful result (null otherwise). Read-only.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/engine.describe.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/engine.describe.md) | unchanged | unchanged |
| 0.53.0 (current) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/engine.describe.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/engine.describe.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/engine.describe.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
