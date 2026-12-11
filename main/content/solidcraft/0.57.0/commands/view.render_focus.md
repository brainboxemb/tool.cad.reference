{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.render_focus",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.render_focus.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.render_focus.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.render_focus.json)

Render Focus View

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes | Hide the Render docks while retaining their layout and the current camera. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "on": {
      "description": "Hide the Render docks while retaining their layout and the current camera.",
      "type": "boolean"
    }
  },
  "required": [
    "on"
  ],
  "title": "RenderFocus",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean ` | Yes | Hide the Render docks while retaining their layout and the current camera. |  |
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
    "on": {
      "description": "Hide the Render docks while retaining their layout and the current camera.",
      "type": "boolean"
    }
  },
  "required": [
    "on"
  ],
  "title": "RenderFocus",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on: bool → {on}; per-window UI state, never saved in the design; headless validation only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "view.render_focus",
  "label": "Render Focus View",
  "panel": "",
  "params": "on: bool → {on}; per-window UI state, never saved in the design; headless validation only",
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
| [0.61.0](../../0.61.0/commands/view.render_focus.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_focus.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_focus.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_focus.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_focus.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
