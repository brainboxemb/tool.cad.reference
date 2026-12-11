{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.tool.zoom",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.tool.zoom.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.tool.zoom.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.tool.zoom.json)

## Input JSON Schema

Latch or release the viewport's Zoom tool. With no flag, the UI toggles it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Latch or release the viewport's Zoom tool. With no flag, the UI toggles it.",
  "properties": {
    "on": {
      "type": "boolean"
    }
  },
  "title": "ZoomTool",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Latch or release the viewport's Zoom tool. With no flag, the UI toggles it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` on ` | ` boolean ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Latch or release the viewport's Zoom tool. With no flag, the UI toggles it.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "type": "boolean"
    }
  },
  "title": "ZoomTool",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on?: bool (omitted: toggle) → on?; latch the Zoom tool for left-button drags. A shortcut assigned in the UI zooms while held
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "zoom",
  "id": "view.tool.zoom",
  "label": "Drag to Zoom",
  "panel": "",
  "params": "on?: bool (omitted: toggle) → on?; latch the Zoom tool for left-button drags. A shortcut assigned in the UI zooms while held",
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
| [0.57.0](../../0.57.0/commands/view.tool.zoom.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.tool.zoom.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.tool.zoom.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.tool.zoom.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
