{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.50.0",
  "title": "plugin.edit",
  "type": "reference",
  "url": "/solidcraft/0.50.0/commands/plugin.edit.html"
}

[Registry JSON](../../../../solidcraft/0.50.0/commands/plugin.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.50.0/describe/plugin.edit.json)

Edit Plugin Operation

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` params ` | ` not specified ` | No |  | default: ` {} ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "entry": {
      "type": "string"
    },
    "params": {
      "default": {}
    },
    "plugin": {
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "entry"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` result ` | ` any ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` form_validation ` | [` FormValidation `](#output-json-schema-type-formvalidation) \| ` null ` | No |  |  |
| ` forms ` | ` array ` of ([` FormRequest `](#output-json-schema-type-formrequest)) | No |  |  |
| ` messages ` | ` array ` of ([` PluginMessage `](#output-json-schema-type-pluginmessage)) | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` sketch_exits ` | ` array ` of (` integer \| null `) | No | Sketches closed by accepted guest commands, for the caller's authoring-state cleanup. |  |
| ` view ` | [` PluginView `](#output-json-schema-type-pluginview) \| ` null ` | No | The last view command the plugin called. The window moves the camera from this after the run is accepted. Omitted when the plugin called none. |  |


### Structure: ` form_validation `

- ` anyOf 1 ` — [` FormValidation `](#output-json-schema-type-formvalidation)
- ` anyOf 2 ` — ` null `

### Structure: ` forms `

- ` Array item ` — [` FormRequest `](#output-json-schema-type-formrequest)

### Structure: ` messages `

- ` Array item ` — [` PluginMessage `](#output-json-schema-type-pluginmessage)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch_exits `

- ` Array item ` — ` integer \| null `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` view `

- ` anyOf 1 ` — [` PluginView `](#output-json-schema-type-pluginview)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type FormFieldError

` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "invalid_value" ` (required in this object)
    - ` reason ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "missing_pick" ` (required in this object)

#### Output JSON Schema type FormRequest

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entry ` | ` string ` | Yes |  |  |
| ` params ` | ` any ` | Yes |  |  |
| ` plugin ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FormValidation

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` boolean ` | Yes |  |  |
| ` errors ` | ` object ` | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LogLevel

` string `

The severity level of a message logged by a plugin guest. enum: ` ["debug", "info", "warn", "error"] `


#### Output JSON Schema type PluginMessage

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` level ` | [` LogLevel `](#output-json-schema-type-loglevel) | Yes |  |  |
| ` message ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PluginView

` object ` \| ` object ` \| ` object ` \| ` object `

A view command a plugin called, for the window to apply after the run lands. The last one in call order is the only one kept.

- ` oneOf 1 ` — ` object `: \`view.fit\`: frame the model, keeping the view direction.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "fit" ` (required in this object)
- ` oneOf 2 ` — ` object `: \`view.home\`: frame the model from the home direction.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "home" ` (required in this object)
- ` oneOf 3 ` — ` object `: A command stored this camera on its session (\`view.apply\` and the others that do). \`null\` when the command cleared it.
    - ` camera ` — ` any ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "camera" ` (required in this object)
- ` oneOf 4 ` — ` object `: \`view.navigate\`: the window applies this reply the way the navigator does. The command does not store a camera on the session.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "navigate" ` (required in this object)
    - ` reply ` — ` any ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "FormFieldError": {
      "oneOf": [
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "invalid_value",
              "type": "string"
            },
            "reason": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "reason"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "missing_pick",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        }
      ]
    },
    "FormRequest": {
      "properties": {
        "entry": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "params": true,
        "plugin": {
          "type": "string"
        }
      },
      "required": [
        "plugin",
        "entry",
        "params"
      ],
      "type": "object"
    },
    "FormValidation": {
      "properties": {
        "changed": {
          "type": "boolean"
        },
        "errors": {
          "additionalProperties": {
            "$ref": "#/$defs/FormFieldError"
          },
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "revision": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "revision",
        "changed",
        "errors"
      ],
      "type": "object"
    },
    "LogLevel": {
      "description": "The severity level of a message logged by a plugin guest.",
      "enum": [
        "debug",
        "info",
        "warn",
        "error"
      ],
      "type": "string"
    },
    "PluginMessage": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "level": {
          "$ref": "#/$defs/LogLevel"
        },
        "message": {
          "type": "string"
        }
      },
      "required": [
        "level",
        "message"
      ],
      "type": "object"
    },
    "PluginView": {
      "description": "A view command a plugin called, for the window to apply after the run lands.\nThe last one in call order is the only one kept.",
      "oneOf": [
        {
          "description": "`view.fit`: frame the model, keeping the view direction.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "fit",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "description": "`view.home`: frame the model from the home direction.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "home",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "description": "A command stored this camera on its session (`view.apply` and the others that do).\n`null` when the command cleared it.",
          "properties": {
            "camera": true,
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "camera",
              "type": "string"
            }
          },
          "required": [
            "kind",
            "camera"
          ],
          "type": "object"
        },
        {
          "description": "`view.navigate`: the window applies this reply the way the navigator does.\nThe command does not store a camera on the session.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "navigate",
              "type": "string"
            },
            "reply": true
          },
          "required": [
            "kind",
            "reply"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "form_validation": {
      "anyOf": [
        {
          "$ref": "#/$defs/FormValidation"
        },
        {
          "type": "null"
        }
      ]
    },
    "forms": {
      "items": {
        "$ref": "#/$defs/FormRequest"
      },
      "type": "array"
    },
    "messages": {
      "items": {
        "$ref": "#/$defs/PluginMessage"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "result": true,
    "sketch_exits": {
      "description": "Sketches closed by accepted guest commands, for the caller's authoring-state cleanup.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "type": "array"
    },
    "view": {
      "anyOf": [
        {
          "$ref": "#/$defs/PluginView"
        },
        {
          "type": "null"
        }
      ],
      "description": "The last view command the plugin called. The window moves the camera from this after\nthe run is accepted. Omitted when the plugin called none."
    }
  },
  "required": [
    "result"
  ],
  "title": "RunResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plugin, entry, params: open the normal form through ui.start; scripts and MCP receive interactive_required; call the entry with params instead
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "plugin.edit",
  "label": "Edit Plugin Operation",
  "panel": "",
  "params": "plugin, entry, params: open the normal form through ui.start; scripts and MCP receive interactive_required; call the entry with params instead",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.edit.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plugin.edit.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.edit.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.edit.md) | unchanged | unchanged |
| 0.50.0 (current) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.edit.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
