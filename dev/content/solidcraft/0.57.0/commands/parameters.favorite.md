{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "parameters.favorite",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/parameters.favorite.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/parameters.favorite.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/parameters.favorite.json)

## Input JSON Schema

Mark a parameter as a favourite, listed first, or unmark it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The parameter, by name. | minLength: ` 1 ` |
| ` favorite ` | ` boolean \| null ` | No | Whether it's a favourite. Default: true. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Mark a parameter as a favourite, listed first, or unmark it. One undo step.",
  "properties": {
    "favorite": {
      "default": null,
      "description": "Whether it's a favourite. Default: true.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "description": "The parameter, by name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "ParamFavoriteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.favorite\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` favorite ` | ` boolean ` | Yes | Whether it's now a favourite. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.favorite` returns.",
  "properties": {
    "favorite": {
      "description": "Whether it's now a favourite.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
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
    "name",
    "favorite"
  ],
  "title": "ParamFavorited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, favorite?: bool (default true)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "star",
  "id": "parameters.favorite",
  "label": "Favorite Parameter",
  "panel": "",
  "params": "name, favorite?: bool (default true)",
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
| [0.61.0](../../0.61.0/commands/parameters.favorite.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.favorite.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.favorite.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.favorite.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
