{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.window.clean",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.window.clean.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.window.clean.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.window.clean.json)

## Input JSON Schema

Show or hide a design window's chrome for presentation.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean \| null ` | No | True enters presentation mode. If omitted, toggle the current mode. |  |
| ` window ` | ` integer \| null ` | No | The target window. Defaults to the last focused window. | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide a design window's chrome for presentation.",
  "properties": {
    "on": {
      "description": "True enters presentation mode. If omitted, toggle the current mode.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "window": {
      "description": "The target window. Defaults to the last focused window.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "TabWindowCleanParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Show or hide a design window's chrome for presentation.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` on ` | ` boolean \| null ` | No | True enters presentation mode. If omitted, toggle the current mode. |  |
| ` window ` | ` integer \| null ` | No | The target window. Defaults to the last focused window. | minimum: ` 0 `; format: ` "uint32" ` |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide a design window's chrome for presentation.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "description": "True enters presentation mode. If omitted, toggle the current mode.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "window": {
      "description": "The target window. Defaults to the last focused window.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "TabWindowCleanParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window?: id (default: last focused); on?: bool (default: toggle) → window, on; hide or restore window chrome; never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "panel_float",
  "id": "tab.window.clean",
  "label": "Clean Window (Present)",
  "panel": "",
  "params": "window?: id (default: last focused); on?: bool (default: toggle) → window, on; hide or restore window chrome; never opens a dialog",
  "shortcut": "F11",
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
| [0.57.0](../../0.57.0/commands/tab.window.clean.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.clean.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.clean.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
