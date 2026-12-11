{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.render_browser",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.render_browser.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.render_browser.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.render_browser.json)

Render Browser

## Input JSON Schema

- ` anyOf 1 ` — [` RenderBrowser `](#input-json-schema-type-renderbrowser)
- ` anyOf 2 ` — [` RenderBrowserControls `](#input-json-schema-type-renderbrowsercontrols)

### Referenced types

#### Input JSON Schema type RenderBrowser

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` open ` | ` boolean ` | Yes | Open the floating Browser card in a narrow Render window. |  |


#### Input JSON Schema type RenderBrowserControls

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_look ` | ` boolean \| null ` | No |  |  |
| ` query ` | ` string \| null ` | No |  |  |
| ` search ` | ` boolean \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RenderBrowser": {
      "additionalProperties": false,
      "properties": {
        "open": {
          "description": "Open the floating Browser card in a narrow Render window.",
          "type": "boolean"
        }
      },
      "required": [
        "open"
      ],
      "type": "object"
    },
    "RenderBrowserControls": {
      "additionalProperties": false,
      "properties": {
        "by_look": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "query": {
          "type": [
            "string",
            "null"
          ]
        },
        "search": {
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/RenderBrowser"
    },
    {
      "$ref": "#/$defs/RenderBrowserControls"
    }
  ],
  "title": "RenderBrowserRequest"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

- ` anyOf 1 ` — [` RenderBrowser `](#output-json-schema-type-renderbrowser)
- ` anyOf 2 ` — [` RenderBrowserControls `](#output-json-schema-type-renderbrowsercontrols)

### Referenced types

#### Output JSON Schema type RenderBrowser

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` open ` | ` boolean ` | Yes | Open the floating Browser card in a narrow Render window. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RenderBrowserControls

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_look ` | ` boolean \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` query ` | ` string \| null ` | No |  |  |
| ` search ` | ` boolean \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenderBrowser": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "open": {
          "description": "Open the floating Browser card in a narrow Render window.",
          "type": "boolean"
        }
      },
      "required": [
        "open"
      ],
      "type": "object"
    },
    "RenderBrowserControls": {
      "additionalProperties": false,
      "properties": {
        "by_look": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "query": {
          "type": [
            "string",
            "null"
          ]
        },
        "search": {
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/RenderBrowser"
    },
    {
      "$ref": "#/$defs/RenderBrowserControls"
    }
  ],
  "title": "RenderBrowserRequest"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
open: bool; or by_look?: bool; search?: bool; query?: string (up to 1024 bytes) → validated transient Browser controls; never edits the design or opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "view.render_browser",
  "label": "Render Browser",
  "panel": "",
  "params": "open: bool; or by_look?: bool; search?: bool; query?: string (up to 1024 bytes) → validated transient Browser controls; never edits the design or opens a dialog",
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
| [0.61.0](../../0.61.0/commands/view.render_browser.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_browser.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_browser.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_browser.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_browser.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
