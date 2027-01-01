{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.compute_all",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.compute_all.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.compute_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.compute_all.json)

## Input JSON Schema

\`timeline.compute\_all\` takes no parameters: it throws away every cached result and computes the whole timeline again.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`timeline.compute_all` takes no parameters: it throws away every cached result and computes\nthe whole timeline again.",
  "title": "TimelineComputeAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.compute\_all\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` integer ` | Yes | How many of them failed to compute. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the timeline holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.compute_all` returns.",
  "properties": {
    "errors": {
      "description": "How many of them failed to compute.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "How many features the timeline holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "features",
    "errors"
  ],
  "title": "TimelineComputeAllResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → features: how many features the timeline holds, errors: how many of them failed. Throws away every cached result and computes again the features before the history marker; features past it and suppressed ones are skipped, and count in features but never in errors
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compute",
  "id": "timeline.compute_all",
  "label": "Compute All",
  "panel": "MODIFY",
  "params": "no parameters → features: how many features the timeline holds, errors: how many of them failed. Throws away every cached result and computes again the features before the history marker; features past it and suppressed ones are skipped, and count in features but never in errors",
  "ribbon": [
    {
      "group": "Design",
      "in_menu": false,
      "label": "Compute All",
      "tab": "Manage"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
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
