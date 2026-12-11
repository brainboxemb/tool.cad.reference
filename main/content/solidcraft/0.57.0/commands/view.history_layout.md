{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.history_layout",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.history_layout.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.history_layout.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.history_layout.json)

## Input JSON Schema

\`view.history\_layout\`: the history's width, dock and whether it is collapsed; each given key is checked and echoed, and a key left out stays as it is. A display preference the app keeps; the design is not changed and it never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collapsed ` | ` boolean ` | No | True collapses the history, false opens it. |  |
| ` dock ` | [` HistoryDock `](#input-json-schema-type-historydock) | No | Where the history sits. |  |
| ` width ` | ` number ` | No | The history's width, 1 to 1000000. | minimum: ` 1.0 `; maximum: ` 1000000.0 `; format: ` "double" ` |


### Referenced types

#### Input JSON Schema type HistoryDock

` string ` \| ` "browser" `

Where the history sits.

- ` oneOf 1 ` — ` string `: enum: ` ["bottom", "left", "under_browser"] `
- ` oneOf 2 ` — ` "browser" `: The history in the browser, with no timeline.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "HistoryDock": {
      "description": "Where the history sits.",
      "oneOf": [
        {
          "enum": [
            "bottom",
            "left",
            "under_browser"
          ],
          "type": "string"
        },
        {
          "const": "browser",
          "description": "The history in the browser, with no timeline.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.history_layout`: the history's width, dock and whether it is collapsed; each given\nkey is checked and echoed, and a key left out stays as it is. A display preference the app\nkeeps; the design is not changed and it never opens a dialog.",
  "properties": {
    "collapsed": {
      "description": "True collapses the history, false opens it.",
      "type": "boolean"
    },
    "dock": {
      "$ref": "#/$defs/HistoryDock",
      "description": "Where the history sits."
    },
    "width": {
      "description": "The history's width, 1 to 1000000.",
      "format": "double",
      "maximum": 1000000.0,
      "minimum": 1.0,
      "type": "number"
    }
  },
  "title": "HistoryLayoutParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.history\_layout\` returns: the keys given, checked.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collapsed ` | ` boolean \| null ` | No |  |  |
| ` dock ` | [` HistoryDock `](#output-json-schema-type-historydock) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` width ` | ` number \| null ` | No |  | format: ` "double" ` |


### Structure: ` dock `

- ` anyOf 1 ` — [` HistoryDock `](#output-json-schema-type-historydock)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type HistoryDock

` string ` \| ` "browser" `

Where the history sits.

- ` oneOf 1 ` — ` string `: enum: ` ["bottom", "left", "under_browser"] `
- ` oneOf 2 ` — ` "browser" `: The history in the browser, with no timeline.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "HistoryDock": {
      "description": "Where the history sits.",
      "oneOf": [
        {
          "enum": [
            "bottom",
            "left",
            "under_browser"
          ],
          "type": "string"
        },
        {
          "const": "browser",
          "description": "The history in the browser, with no timeline.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.history_layout` returns: the keys given, checked.",
  "properties": {
    "collapsed": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "dock": {
      "anyOf": [
        {
          "$ref": "#/$defs/HistoryDock"
        },
        {
          "type": "null"
        }
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "width": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "HistoryLayoutResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
width?: 1..1000000; dock?: bottom|left|under_browser|browser (browser: the history in the browser, no timeline); collapsed?: bool → validated layout request; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "view.history_layout",
  "label": "History layout",
  "panel": "",
  "params": "width?: 1..1000000; dock?: bottom|left|under_browser|browser (browser: the history in the browser, no timeline); collapsed?: bool → validated layout request; display only, never opens a dialog",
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
| [0.61.0](../../0.61.0/commands/view.history_layout.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.history_layout.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.history_layout.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.history_layout.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.history_layout.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
