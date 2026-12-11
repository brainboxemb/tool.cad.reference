{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.environment.set",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.environment.set.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.environment.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.environment.set.json)

Set Render Environment

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` intensity ` | ` number \| null ` | No | Linear intensity: 0..64 for CPU and 0..100 for GPU. | format: ` "double" ` |
| ` rotation_deg ` | ` number \| null ` | No | Finite degrees within +/- one million; wrapped to \[-180, 180). | format: ` "double" ` |
| ` set ` | ` not specified ` | No | Complete numerical draft, validated before applying the requested edit. | default: ` {} ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "intensity": {
      "description": "Linear intensity: 0..64 for CPU and 0..100 for GPU.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "name": {
      "type": "string"
    },
    "rotation_deg": {
      "description": "Finite degrees within +/- one million; wrapped to [-180, 180).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "set": {
      "default": {},
      "description": "Complete numerical draft, validated before applying the requested edit."
    }
  },
  "required": [
    "name"
  ],
  "title": "EnvironmentParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` setup ` | ` any ` | Yes |  |  |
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
    "name": {
      "type": "string"
    },
    "setup": true
  },
  "required": [
    "name",
    "setup"
  ],
  "title": "EnvironmentResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name; set?: numerical setup patch; rotation_deg?: finite degrees within +/-1000000, wrapped to [-180,180); intensity?: finite linear intensity 0..64 CPU HDR/constant or 0..100 CPU/GPU Sky and GPU HDR. Edits the existing HDR, sky or constant environment in one undo, without selecting a source, moving the camera or starting a render. Absent environments and raster refuse.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "render.environment.set",
  "label": "Set Render Environment",
  "panel": "",
  "params": "name; set?: numerical setup patch; rotation_deg?: finite degrees within +/-1000000, wrapped to [-180,180); intensity?: finite linear intensity 0..64 CPU HDR/constant or 0..100 CPU/GPU Sky and GPU HDR. Edits the existing HDR, sky or constant environment in one undo, without selecting a source, moving the camera or starting a render. Absent environments and raster refuse.",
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
| [0.61.0](../../0.61.0/commands/render.environment.set.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.environment.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.environment.set.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.environment.set.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.environment.set.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
