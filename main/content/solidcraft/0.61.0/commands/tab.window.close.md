{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.window.close",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.window.close.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.window.close.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.window.close.json)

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

The checked request from the engine or the returned views from its host.

- ` anyOf 1 ` — [` TabWindowCloseResult `](#output-json-schema-type-tabwindowcloseresult)
- ` anyOf 2 ` — [` TabWindowIdParams `](#output-json-schema-type-tabwindowidparams)

### Referenced types

#### Output JSON Schema type TabWindowCloseResult

` object `

The views a closed window returned to the main window, in strip order.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` returned ` | ` array ` of (` integer `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowIdParams

` object `

A request naming a window of the active design. The main window has id 0.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` window ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabWindowCloseResult": {
      "description": "The views a closed window returned to the main window, in strip order.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "returned": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "returned"
      ],
      "type": "object"
    },
    "TabWindowIdParams": {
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
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/TabWindowCloseResult"
    },
    {
      "$ref": "#/$defs/TabWindowIdParams"
    }
  ],
  "description": "The checked request from the engine or the returned views from its host.",
  "title": "TabWindowCloseReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window: a pop-out id → returned: view ids sent back to the main window, in order
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "close",
  "id": "tab.window.close",
  "label": "Close Window",
  "panel": "",
  "params": "window: a pop-out id → returned: view ids sent back to the main window, in order",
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
| [0.57.0](../../0.57.0/commands/tab.window.close.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.close.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.close.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.close.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.close.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.close.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.close.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.close.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
