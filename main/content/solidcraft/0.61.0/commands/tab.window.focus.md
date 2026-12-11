{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.window.focus",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.window.focus.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.window.focus.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.window.focus.json)

## Input JSON Schema

A request naming a window of the active design. The main window has id 0.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A request naming a window of the active design. The main window has id 0.",
  "properties": {
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "window"
  ],
  "title": "TabWindowIdParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A request naming a window of the active design. The main window has id 0.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A request naming a window of the active design. The main window has id 0.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "window"
  ],
  "title": "TabWindowIdParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window: a window id, including 0 for the main window → window; brings it forward
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "panel_float",
  "id": "tab.window.focus",
  "label": "Show Window",
  "panel": "",
  "params": "window: a window id, including 0 for the main window → window; brings it forward",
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
| [0.57.0](../../0.57.0/commands/tab.window.focus.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.focus.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.focus.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
