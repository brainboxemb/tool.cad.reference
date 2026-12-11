{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "parameters.move",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/parameters.move.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/parameters.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/parameters.move.json)

## Input JSON Schema

Move a user parameter just before or after another, in the order the user parameters are listed. Give exactly one of \`before\` and \`after\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The user parameter, by name. | minLength: ` 1 ` |
| ` after ` | ` string \| null ` | No | Another user parameter, by name: the parameter is listed just after it. | default: ` null ` |
| ` before ` | ` string \| null ` | No | Another user parameter, by name: the parameter is listed just before it. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a user parameter just before or after another, in the order the user parameters are\nlisted. Give exactly one of `before` and `after`. One undo step.",
  "oneOf": [
    {
      "properties": {
        "before": {
          "type": "string"
        }
      },
      "required": [
        "before"
      ]
    },
    {
      "properties": {
        "after": {
          "type": "string"
        }
      },
      "required": [
        "after"
      ]
    }
  ],
  "properties": {
    "after": {
      "default": null,
      "description": "Another user parameter, by name: the parameter is listed just after it.",
      "type": [
        "string",
        "null"
      ]
    },
    "before": {
      "default": null,
      "description": "Another user parameter, by name: the parameter is listed just before it.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "description": "The user parameter, by name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamMoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.move\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` order ` | ` array ` of (` string `) | Yes | The user parameters' names, in their new order. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` order `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.move` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "order": {
      "description": "The user parameters' names, in their new order.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "name",
    "order"
  ],
  "title": "ParamMoved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, before | after: another user parameter; the user parameter is listed just before or after it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "parameters.move",
  "label": "Move Parameter",
  "panel": "",
  "params": "name, before | after: another user parameter; the user parameter is listed just before or after it",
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
| [0.57.0](../../0.57.0/commands/parameters.move.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.move.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.move.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.move.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.move.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
