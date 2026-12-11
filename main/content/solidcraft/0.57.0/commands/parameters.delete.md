{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "parameters.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/parameters.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/parameters.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/parameters.delete.json)

## Input JSON Schema

Delete a user parameter. It's refused while an expression, a feature input or a dimension uses it; the message lists them. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The parameter, by name. | minLength: ` 1 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a user parameter. It's refused while an expression, a feature input or a dimension\nuses it; the message lists them. One undo step.",
  "properties": {
    "name": {
      "description": "The parameter, by name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamNameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The deleted parameter's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The deleted parameter's name.",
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
    "deleted"
  ],
  "title": "ParamDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name (refused while something uses it; the error lists the users)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "parameters.delete",
  "label": "Delete Parameter",
  "panel": "",
  "params": "name (refused while something uses it; the error lists the users)",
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
| [0.61.0](../../0.61.0/commands/parameters.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
