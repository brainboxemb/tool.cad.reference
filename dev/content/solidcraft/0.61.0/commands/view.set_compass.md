{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.set_compass",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.set_compass.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.set_compass.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.set_compass.json)

## Input JSON Schema

Set visibility of the orientation compass in one 3D view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes |  |  |
| ` view ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set visibility of the orientation compass in one 3D view.",
  "properties": {
    "on": {
      "type": "boolean"
    },
    "view": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "view",
    "on"
  ],
  "title": "ViewCompassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Set visibility of the orientation compass in one 3D view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes |  |  |
| ` view ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set visibility of the orientation compass in one 3D view.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "type": "boolean"
    },
    "view": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "view",
    "on"
  ],
  "title": "ViewCompassParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: the id of an open 3D view; on: whether its compass is visible → view, on
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "orbit",
  "id": "view.set_compass",
  "label": "Set View Compass",
  "panel": "",
  "params": "view: the id of an open 3D view; on: whether its compass is visible → view, on",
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
| [0.57.0](../../0.57.0/commands/view.set_compass.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.set_compass.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.set_compass.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.set_compass.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.set_compass.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.set_compass.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.set_compass.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.set_compass.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
