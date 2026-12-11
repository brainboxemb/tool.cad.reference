{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.colored_components",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.colored_components.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.colored_components.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.colored_components.json)

## Input JSON Schema

Show or hide the temporary component colours (\`inspect.colored\_components\`): the one flag the command reads, as its handler reads it (\`cmd/inspect.rs\`'s \`colored\_components\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | No | True shows the colours, false hides them; left out, the command toggles them. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the temporary component colours (`inspect.colored_components`): the one flag\nthe command reads, as its handler reads it (`cmd/inspect.rs`'s `colored_components`).",
  "properties": {
    "enabled": {
      "description": "True shows the colours, false hides them; left out, the command toggles them.",
      "type": "boolean"
    }
  },
  "title": "ColoredComponentsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.colored\_components\` returns: whether the colours are shown now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether the temporary component colours are shown. They are a view setting: never saved with the design, and no appearance is changed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `inspect.colored_components` returns: whether the colours are shown now.",
  "properties": {
    "enabled": {
      "description": "Whether the temporary component colours are shown. They are a view setting: never saved\nwith the design, and no appearance is changed.",
      "type": "boolean"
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
    "enabled"
  ],
  "title": "ColoredComponentsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled?: bool (omitted: toggle); temporary component colours, without changing appearances
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "colored_components",
  "id": "inspect.colored_components",
  "label": "Component Colors",
  "panel": "INSPECT",
  "params": "enabled?: bool (omitted: toggle); temporary component colours, without changing appearances",
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.colored_components.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.colored_components.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.colored_components.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
