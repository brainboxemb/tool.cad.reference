{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "sketch.finish",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/sketch.finish.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/sketch.finish.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/sketch.finish.json)

Finish Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` restore_marker ` | ` boolean ` | No | Restore the temporary editor marker (default true). False transfers it directly to another editor without rebuilding the intermediate timeline. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "restore_marker": {
      "description": "Restore the temporary editor marker (default true). False transfers it directly to\nanother editor without rebuilding the intermediate timeline.",
      "type": "boolean"
    }
  },
  "title": "ExitParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` profiles ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "profiles": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "sketch",
    "profiles"
  ],
  "title": "FinishResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "finish",
  "id": "sketch.finish",
  "label": "Finish Sketch",
  "panel": "FINISH SKETCH",
  "params": "restore_marker?: bool (default true); false transfers the temporary marker directly to another editor without rebuilding the intervening timeline",
  "shortcut": null,
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.finish.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.finish.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.finish.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.finish.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.finish.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/sketch.finish.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.finish.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.finish.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.finish.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.finish.md) | unchanged | output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.finish.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
