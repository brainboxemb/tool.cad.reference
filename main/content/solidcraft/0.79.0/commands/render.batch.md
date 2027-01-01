{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.batch",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.batch.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.batch.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.batch.json)

Render All Shots

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` request ` | ` object \| null ` | No | Optional render.start request. Its setup is shared, with each saved shot's camera. Without either option, use the first saved shot's setup (name order). |  |
| ` saved_settings ` | ` boolean ` | No | Use each shot's own saved GPU path setup on Penumbra. Cannot be combined with request. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "request": {
      "additionalProperties": true,
      "description": "Optional render.start request. Its setup is shared, with each saved shot's camera.\nWithout either option, use the first saved shot's setup (name order).",
      "type": [
        "object",
        "null"
      ]
    },
    "saved_settings": {
      "default": false,
      "description": "Use each shot's own saved GPU path setup on Penumbra. Cannot be combined with request.",
      "type": "boolean"
    }
  },
  "title": "BatchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` queued ` | ` integer ` | Yes | Total accepted shots, including the first active job. At most 32. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "queued": {
      "description": "Total accepted shots, including the first active job. At most 32.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "queued"
  ],
  "title": "BatchResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
request?: render.start parameters, shared across all saved shots except camera. Alternatively saved_settings:true requires a saved GPU path job for each shot on Penumbra without a shared request. Default: first saved setup in name order. Captures up to 32 shot cameras and queues sequentially through render.start; returns {queued:n}. Refuses active renders, no shots or stale geometry. render.status (also with {}) and the UI tick advance the queue; Cancel on the active job drops waiting shots. No design/history/revision change.
```

```json
{
  "disabled_reason": "no saved shots to render",
  "enabled": false,
  "icon": "render_image",
  "id": "render.batch",
  "label": "Render All Shots",
  "panel": "BATCH",
  "params": "request?: render.start parameters, shared across all saved shots except camera. Alternatively saved_settings:true requires a saved GPU path job for each shot on Penumbra without a shared request. Default: first saved setup in name order. Captures up to 32 shot cameras and queues sequentially through render.start; returns {queued:n}. Refuses active renders, no shots or stale geometry. render.status (also with {}) and the UI tick advance the queue; Cancel on the active job drops waiting shots. No design/history/revision change.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "RENDER"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | input: modified |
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
