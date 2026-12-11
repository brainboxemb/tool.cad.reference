{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "parameters.rename",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/parameters.rename.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/parameters.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/parameters.rename.json)

## Input JSON Schema

Rename a parameter, a user parameter or a feature's named input. The expressions, feature inputs and dimensions that use it follow. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The parameter, by name. | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name, as for a new parameter. Spaces at either end are dropped. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a parameter, a user parameter or a feature's named input. The expressions, feature\ninputs and dimensions that use it follow. One undo step.",
  "properties": {
    "name": {
      "description": "The parameter, by name.",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "Its new name, as for a new parameter. Spaces at either end are dropped.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "new_name"
  ],
  "title": "ParamRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` string ` | Yes | The old name. |  |
| ` references_updated ` | ` integer ` | Yes | How many expressions, feature inputs and dimensions were changed to use the new name. | minimum: ` 0 `; format: ` "uint" ` |
| ` to ` | ` string ` | Yes | The new name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.rename` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "from": {
      "description": "The old name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "references_updated": {
      "description": "How many expressions, feature inputs and dimensions were changed to use the new name.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "to": {
      "description": "The new name.",
      "type": "string"
    }
  },
  "required": [
    "from",
    "to",
    "references_updated"
  ],
  "title": "ParamRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, new_name (expressions, feature inputs and dimensions that use it follow)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "parameters.rename",
  "label": "Rename Parameter",
  "panel": "",
  "params": "name, new_name (expressions, feature inputs and dimensions that use it follow)",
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
| [0.61.0](../../0.61.0/commands/parameters.rename.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.rename.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.rename.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.rename.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
