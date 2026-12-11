{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "tab.window.set_options",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/tab.window.set_options.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/tab.window.set_options.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/tab.window.set_options.json)

## Input JSON Schema

Update one or more of a pop-out's options.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` card_headers ` | [` CardHeaders `](#input-json-schema-type-cardheaders) \| ` null ` | No |  |  |
| ` interface_size ` | [` InterfaceSize `](#input-json-schema-type-interfacesize) \| ` null ` | No |  |  |
| ` keep_on_top ` | ` boolean \| null ` | No |  |  |
| ` panels ` | ` boolean \| null ` | No |  |  |
| ` ribbon ` | ` boolean \| null ` | No |  |  |
| ` ribbon_auto_hide ` | ` boolean \| null ` | No |  |  |
| ` top_bar ` | [` TopBar `](#input-json-schema-type-topbar) \| ` null ` | No |  |  |
| ` window ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint32" ` |


### Structure: ` card_headers `

- ` anyOf 1 ` — [` CardHeaders `](#input-json-schema-type-cardheaders)
- ` anyOf 2 ` — ` null `

### Structure: ` interface_size `

- ` anyOf 1 ` — [` InterfaceSize `](#input-json-schema-type-interfacesize)
- ` anyOf 2 ` — ` null `

### Structure: ` top_bar `

- ` anyOf 1 ` — [` TopBar `](#input-json-schema-type-topbar)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CardHeaders

` string `

enum: ` ["always", "hover", "hidden"] `


#### Input JSON Schema type InterfaceSize

` integer `

Logical interface size as a percentage of the workspace scale. enum: ` [90, 100, 125, 150, 200] `; minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" `


#### Input JSON Schema type TopBar

` string `

enum: ` ["always", "edge"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CardHeaders": {
      "enum": [
        "always",
        "hover",
        "hidden"
      ],
      "type": "string"
    },
    "InterfaceSize": {
      "description": "Logical interface size as a percentage of the workspace scale.",
      "enum": [
        90,
        100,
        125,
        150,
        200
      ],
      "format": "uint16",
      "maximum": 65535,
      "minimum": 0,
      "type": "integer"
    },
    "TopBar": {
      "enum": [
        "always",
        "edge"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Update one or more of a pop-out's options.",
  "properties": {
    "card_headers": {
      "anyOf": [
        {
          "$ref": "#/$defs/CardHeaders"
        },
        {
          "type": "null"
        }
      ]
    },
    "interface_size": {
      "anyOf": [
        {
          "$ref": "#/$defs/InterfaceSize"
        },
        {
          "type": "null"
        }
      ]
    },
    "keep_on_top": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "panels": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "ribbon": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "ribbon_auto_hide": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "top_bar": {
      "anyOf": [
        {
          "$ref": "#/$defs/TopBar"
        },
        {
          "type": "null"
        }
      ]
    },
    "window": {
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "TabWindowSetOptionsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The checked request from the engine or the current state from its host.

- ` anyOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` options ` — [` WindowOptions `](#output-json-schema-type-windowoptions) (required in this object)
    - ` window ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint32" `
- ` anyOf 2 ` — [` TabWindowSetOptionsParams `](#output-json-schema-type-tabwindowsetoptionsparams)

### Referenced types

#### Output JSON Schema type CardHeaders

` string `

enum: ` ["always", "hover", "hidden"] `


#### Output JSON Schema type InterfaceSize

` integer `

Logical interface size as a percentage of the workspace scale. enum: ` [90, 100, 125, 150, 200] `; minimum: ` 0 `; maximum: ` 65535 `; format: ` "uint16" `


#### Output JSON Schema type TabWindowSetOptionsParams

` object `

Update one or more of a pop-out's options.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` card_headers ` | [` CardHeaders `](#output-json-schema-type-cardheaders) \| ` null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` interface_size ` | [` InterfaceSize `](#output-json-schema-type-interfacesize) \| ` null ` | No |  |  |
| ` keep_on_top ` | ` boolean \| null ` | No |  |  |
| ` panels ` | ` boolean \| null ` | No |  |  |
| ` ribbon ` | ` boolean \| null ` | No |  |  |
| ` ribbon_auto_hide ` | ` boolean \| null ` | No |  |  |
| ` top_bar ` | [` TopBar `](#output-json-schema-type-topbar) \| ` null ` | No |  |  |
| ` window ` | ` integer \| null ` | No |  | minimum: ` 0 `; format: ` "uint32" ` |


#### Output JSON Schema type TopBar

` string `

enum: ` ["always", "edge"] `


#### Output JSON Schema type WindowOptions

` object `

A missing value in an older remembered arrangement gets the classic pop-out behaviour.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` card_headers ` | [` CardHeaders `](#output-json-schema-type-cardheaders) | Yes |  | default: ` "always" ` |
| ` interface_size ` | [` InterfaceSize `](#output-json-schema-type-interfacesize) | Yes |  | default: ` 100 ` |
| ` keep_on_top ` | ` boolean ` | Yes |  | default: ` false ` |
| ` panels ` | ` boolean ` | Yes |  | default: ` false ` |
| ` ribbon ` | ` boolean ` | Yes |  | default: ` false ` |
| ` ribbon_auto_hide ` | ` boolean ` | Yes |  | default: ` true ` |
| ` top_bar ` | [` TopBar `](#output-json-schema-type-topbar) | Yes |  | default: ` "always" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CardHeaders": {
      "enum": [
        "always",
        "hover",
        "hidden"
      ],
      "type": "string"
    },
    "InterfaceSize": {
      "description": "Logical interface size as a percentage of the workspace scale.",
      "enum": [
        90,
        100,
        125,
        150,
        200
      ],
      "format": "uint16",
      "maximum": 65535,
      "minimum": 0,
      "type": "integer"
    },
    "TabWindowSetOptionsParams": {
      "additionalProperties": false,
      "description": "Update one or more of a pop-out's options.",
      "properties": {
        "card_headers": {
          "anyOf": [
            {
              "$ref": "#/$defs/CardHeaders"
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
        "interface_size": {
          "anyOf": [
            {
              "$ref": "#/$defs/InterfaceSize"
            },
            {
              "type": "null"
            }
          ]
        },
        "keep_on_top": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "panels": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "ribbon": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "ribbon_auto_hide": {
          "type": [
            "boolean",
            "null"
          ]
        },
        "top_bar": {
          "anyOf": [
            {
              "$ref": "#/$defs/TopBar"
            },
            {
              "type": "null"
            }
          ]
        },
        "window": {
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "TopBar": {
      "enum": [
        "always",
        "edge"
      ],
      "type": "string"
    },
    "WindowOptions": {
      "description": "A missing value in an older remembered arrangement gets the classic pop-out behaviour.",
      "properties": {
        "card_headers": {
          "$ref": "#/$defs/CardHeaders",
          "default": "always"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "interface_size": {
          "$ref": "#/$defs/InterfaceSize",
          "default": 100
        },
        "keep_on_top": {
          "default": false,
          "type": "boolean"
        },
        "panels": {
          "default": false,
          "type": "boolean"
        },
        "ribbon": {
          "default": false,
          "type": "boolean"
        },
        "ribbon_auto_hide": {
          "default": true,
          "type": "boolean"
        },
        "top_bar": {
          "$ref": "#/$defs/TopBar",
          "default": "always"
        }
      },
      "required": [
        "card_headers",
        "keep_on_top",
        "interface_size",
        "panels",
        "ribbon",
        "ribbon_auto_hide",
        "top_bar"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "options": {
          "$ref": "#/$defs/WindowOptions"
        },
        "window": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "window",
        "options"
      ],
      "type": "object"
    },
    {
      "$ref": "#/$defs/TabWindowSetOptionsParams"
    }
  ],
  "description": "The checked request from the engine or the current state from its host.",
  "title": "TabWindowOptionsReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
window?: pop-out id; card_headers?: always|hover|hidden; keep_on_top?: bool; interface_size?: 90|100|125|150|200; ribbon?: bool; ribbon_auto_hide?: bool; panels?: bool; top_bar?: always|edge → window, options
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "panel_float",
  "id": "tab.window.set_options",
  "label": "Set Window Options",
  "panel": "",
  "params": "window?: pop-out id; card_headers?: always|hover|hidden; keep_on_top?: bool; interface_size?: 90|100|125|150|200; ribbon?: bool; ribbon_auto_hide?: bool; panels?: bool; top_bar?: always|edge → window, options",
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
| [0.61.0](../../0.61.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.window.set_options.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.window.set_options.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
