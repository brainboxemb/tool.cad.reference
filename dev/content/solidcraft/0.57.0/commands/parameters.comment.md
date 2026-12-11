{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "parameters.comment",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/parameters.comment.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/parameters.comment.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/parameters.comment.json)

## Input JSON Schema

Set a parameter's comment, a note shown with it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` comment ` | ` string ` | Yes | The comment; empty text clears it. |  |
| ` name ` | ` string ` | Yes | The parameter, by name. | minLength: ` 1 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set a parameter's comment, a note shown with it. One undo step.",
  "properties": {
    "comment": {
      "description": "The comment; empty text clears it.",
      "type": "string"
    },
    "name": {
      "description": "The parameter, by name.",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "name",
    "comment"
  ],
  "title": "ParamCommentParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.comment\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` comment ` | ` string ` | Yes | The comment as given. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.comment` returns.",
  "properties": {
    "comment": {
      "description": "The comment as given.",
      "type": "string"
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
    "comment"
  ],
  "title": "ParamCommented",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name, comment
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "text",
  "id": "parameters.comment",
  "label": "Comment Parameter",
  "panel": "",
  "params": "name, comment",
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
| [0.61.0](../../0.61.0/commands/parameters.comment.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.comment.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.comment.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.comment.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.comment.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
