{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.window.move_to_display",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.window.move_to_display.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.window.move_to_display.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.window.move_to_display.json)

## Input JSON Schema

Move a native view window to a numbered display.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` display ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a native view window to a numbered display.",
  "properties": {
    "display": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "window",
    "display"
  ],
  "title": "TabWindowDisplayParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Move a native view window to a numbered display.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` display ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a native view window to a numbered display.",
  "properties": {
    "display": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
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
    "window",
    "display"
  ],
  "title": "TabWindowDisplayParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window: a pop-out id; display: a zero-based display index → window, display
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "window_other",
  "id": "tab.window.move_to_display",
  "label": "Move Window to Display",
  "panel": "",
  "params": "window: a pop-out id; display: a zero-based display index → window, display",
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
| [0.61.0](../../0.61.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.move_to_display.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.move_to_display.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
