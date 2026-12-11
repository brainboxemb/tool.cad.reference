{
  "referenceBackend": "solidcraft",
  "referenceCategory": "select",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "select.clear",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/select.clear.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/select.clear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/select.clear.json)

## Input JSON Schema

\`select.clear\` takes no parameters: it deselects everything. Not an undo step.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`select.clear` takes no parameters: it deselects everything. Not an undo step.",
  "title": "SelectClearParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`select.clear\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now: always 0. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `select.clear` returns.",
  "properties": {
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
    },
    "selected": {
      "description": "How many items are selected now: always 0.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selected"
  ],
  "title": "SelectClearResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text

```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.clear",
  "label": "Clear Selection",
  "panel": "",
  "params": "",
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
| [0.57.0](../../0.57.0/commands/select.clear.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/select.clear.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/select.clear.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/select.clear.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/select.clear.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/select.clear.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/select.clear.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/select.clear.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/select.clear.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/select.clear.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/select.clear.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
