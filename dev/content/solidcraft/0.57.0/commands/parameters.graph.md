{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parameters",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "parameters.graph",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/parameters.graph.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/parameters.graph.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/parameters.graph.json)

## Input JSON Schema

\`parameters.graph\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`parameters.graph` takes no parameters.",
  "title": "ParamGraphParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`parameters.graph\` returns: the dependency graph of the parameters.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cycles ` | ` array ` of (` string `) | Yes | The names whose expressions refer to themselves, directly or through others. |  |
| ` edges ` | ` array ` of (` array ` of (` string `)) | Yes | \`\[user, used\]\`: the first's expression uses the second; a user may be \`Feature:\<name\>\`. |  |
| ` errors ` | ` object ` | Yes | The parameters that can't be worked out, with why, by name. |  |
| ` nodes ` | ` array ` of (` string `) | Yes | Every parameter name: the user's, the dimensions' and the feature inputs'. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` cycles `

- ` Array item ` — ` string `

### Structure: ` edges `

- ` Array item ` — ` array ` of (` string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` string `

### Structure: ` nodes `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `parameters.graph` returns: the dependency graph of the parameters.",
  "properties": {
    "cycles": {
      "description": "The names whose expressions refer to themselves, directly or through others.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "edges": {
      "description": "`[user, used]`: the first's expression uses the second; a user may be `Feature:<name>`.",
      "items": {
        "items": {
          "type": "string"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "type": "array"
    },
    "errors": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "The parameters that can't be worked out, with why, by name.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "nodes": {
      "description": "Every parameter name: the user's, the dimensions' and the feature inputs'.",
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
    "nodes",
    "edges",
    "cycles",
    "errors"
  ],
  "title": "ParamGraphResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ nodes, edges [user, used] (users include Feature:<name>), cycles, errors
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "graph",
  "id": "parameters.graph",
  "label": "Parameter Graph",
  "panel": "",
  "params": "→ nodes, edges [user, used] (users include Feature:<name>), cycles, errors",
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
| [0.61.0](../../0.61.0/commands/parameters.graph.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/parameters.graph.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/parameters.graph.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/parameters.graph.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/parameters.graph.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
