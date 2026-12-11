{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.window.list",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.window.list.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.window.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.window.list.json)

## Input JSON Schema

List the windows of the active design.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the windows of the active design.",
  "title": "TabWindowListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The checked request from the engine or the current windows from its host.

- ` anyOf 1 ` — [` TabWindowListResult `](#output-json-schema-type-tabwindowlistresult)
- ` anyOf 2 ` — [` TabWindowListParams `](#output-json-schema-type-tabwindowlistparams)

### Referenced types

#### Output JSON Schema type TabWindowGeometry

` object `

The geometry of a native window in logical points.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fullscreen ` | ` boolean ` | Yes |  |  |
| ` h ` | ` number ` | Yes |  | format: ` "float" ` |
| ` maximised ` | ` boolean ` | Yes |  |  |
| ` w ` | ` number ` | Yes |  | format: ` "float" ` |
| ` x ` | ` number ` | Yes |  | format: ` "float" ` |
| ` y ` | ` number ` | Yes |  | format: ` "float" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowInfo

` object `

One window in \`tab.window.list\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` display ` | ` string \| null ` | Yes |  |  |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` layout ` | ` string ` | Yes | The layout name, or \`custom\` for a layout that is not a preset. |  |
| ` level ` | ` string ` | Yes | The window's chrome level. |  |
| ` placement ` | [` TabWindowGeometry `](#output-json-schema-type-tabwindowgeometry) \| ` null ` | Yes |  |  |
| ` tool_window ` | ` boolean ` | Yes |  |  |
| ` views ` | ` array ` of (` integer `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowListParams

` object `

List the windows of the active design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TabWindowListResult

` object `

The windows that currently belong to the active design.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` windows ` | ` array ` of ([` TabWindowInfo `](#output-json-schema-type-tabwindowinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TabWindowGeometry": {
      "description": "The geometry of a native window in logical points.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fullscreen": {
          "type": "boolean"
        },
        "h": {
          "format": "float",
          "type": "number"
        },
        "maximised": {
          "type": "boolean"
        },
        "w": {
          "format": "float",
          "type": "number"
        },
        "x": {
          "format": "float",
          "type": "number"
        },
        "y": {
          "format": "float",
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "w",
        "h",
        "maximised",
        "fullscreen"
      ],
      "type": "object"
    },
    "TabWindowInfo": {
      "description": "One window in `tab.window.list`.",
      "properties": {
        "active": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "display": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "layout": {
          "description": "The layout name, or `custom` for a layout that is not a preset.",
          "type": "string"
        },
        "level": {
          "description": "The window's chrome level.",
          "type": "string"
        },
        "placement": {
          "anyOf": [
            {
              "$ref": "#/$defs/TabWindowGeometry"
            },
            {
              "type": "null"
            }
          ]
        },
        "tool_window": {
          "type": "boolean"
        },
        "views": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "level",
        "views",
        "active",
        "layout",
        "display",
        "placement",
        "tool_window"
      ],
      "type": "object"
    },
    "TabWindowListParams": {
      "additionalProperties": false,
      "description": "List the windows of the active design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "type": "object"
    },
    "TabWindowListResult": {
      "description": "The windows that currently belong to the active design.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "windows": {
          "items": {
            "$ref": "#/$defs/TabWindowInfo"
          },
          "type": "array"
        }
      },
      "required": [
        "windows"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/TabWindowListResult"
    },
    {
      "$ref": "#/$defs/TabWindowListParams"
    }
  ],
  "description": "The checked request from the engine or the current windows from its host.",
  "title": "TabWindowListReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → windows of the active design; main window is 0; read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "tab.window.list",
  "label": "List Windows",
  "panel": "",
  "params": "no parameters → windows of the active design; main window is 0; read-only",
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
| [0.57.0](../../0.57.0/commands/tab.window.list.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.list.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
