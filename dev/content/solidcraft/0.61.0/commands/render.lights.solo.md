{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.lights.solo",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.lights.solo.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.lights.solo.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.lights.solo.json)

Solo Light

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` solo ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "id": {
      "type": [
        "string",
        "null"
      ]
    },
    "solo": {
      "type": "boolean"
    }
  },
  "required": [
    "solo"
  ],
  "title": "SoloParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string \| null ` | Yes |  |  |
| ` solo ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": [
        "string",
        "null"
      ]
    },
    "solo": {
      "type": "boolean"
    }
  },
  "required": [
    "id",
    "solo"
  ],
  "title": "SoloParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id?: kind:slot light address; solo:bool. Enabling requires an id; false clears solo. Validates and echoes per-document UI view state. Never saves settings, evaluates geometry, opens an editor or changes history.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.lights.solo",
  "label": "Solo Light",
  "panel": "LIGHTS",
  "params": "id?: kind:slot light address; solo:bool. Enabling requires an id; false clears solo. Validates and echoes per-document UI view state. Never saves settings, evaluates geometry, opens an editor or changes history.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER SCENE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.lights.solo.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.lights.solo.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.lights.solo.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.lights.solo.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
