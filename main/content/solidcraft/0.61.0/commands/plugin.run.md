{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "plugin.run",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/plugin.run.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/plugin.run.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/plugin.run.json)

Run Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | Exact approval hash returned by plugin.inspect, after permission review. |  |
| ` entry ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` expected_design ` | [` DesignToken `](#input-json-schema-type-designtoken) \| ` null ` | No | Refuse an edit unless this is still the design state the caller computed against. | default: ` null ` |
| ` form_guard ` | [` FormGuard `](#input-json-schema-type-formguard) \| ` null ` | No | Populated forms require explicit acknowledgement of this document revision. | default: ` null ` |
| ` named ` | ` boolean ` | No | Called by name (\`\<plugin\>.\<entry\>\`, as a tool): a missing grant or a read entry's refusal comes back naming the plugin, the grant and how to approve it, or the refused import. | default: ` false ` |
| ` params ` | ` not specified ` | No |  | default: ` {} ` |
| ` preview ` | ` boolean ` | No | Run the entry as a live preview: \`plugin.preview\` answers true inside it. A dialog's preview sets it on its scratch design; a script sets it to try that path. | default: ` false ` |
| ` ui_event ` | [` UiEvent `](#input-json-schema-type-uievent) \| ` null ` | No | Explicit panel action notification, separate from the entry's ordinary arguments. | default: ` null ` |


### Structure: ` expected_design `

- ` anyOf 1 ` — [` DesignToken `](#input-json-schema-type-designtoken)
- ` anyOf 2 ` — ` null `

### Structure: ` form_guard `

- ` anyOf 1 ` — [` FormGuard `](#input-json-schema-type-formguard)
- ` anyOf 2 ` — ` null `

### Structure: ` ui_event `

- ` anyOf 1 ` — [` UiEvent `](#input-json-schema-type-uievent)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type DesignToken

` object `

An open document session and its committed history state, kept outside authored document data. Saving preserves a token; committed edits, undo and redo each produce a fresh revision. Opening or importing a document creates a fresh identity, including reopening the same file. Both strings are opaque and must only be compared for equality within their open session.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes |  | minLength: ` 1 `; maxLength: ` 128 ` |
| ` revision ` | ` string ` | Yes |  | minLength: ` 1 `; maxLength: ` 128 ` |


#### Input JSON Schema type EventKind

` string `

enum: ` ["press", "select", "edit", "change", "enter", "exit"] `


#### Input JSON Schema type FormGuard

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes |  |  |
| ` revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |


#### Input JSON Schema type UiEvent

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` event ` | [` EventKind `](#input-json-schema-type-eventkind) | Yes |  |  |
| ` panel ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` row ` | ` string \| null ` | No | An opaque row id, separate from the slash path; it may itself contain slashes. |  |
| ` value ` | [` UiValue `](#input-json-schema-type-uivalue) \| ` null ` | No |  |  |


#### Input JSON Schema type UiValue

` string ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` string `: enum: ` ["none"] `
- ` oneOf 2 ` — ` object `
    - ` flag ` — ` boolean ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` integer ` — ` integer ` (required in this object): format: ` "int64" `
- ` oneOf 4 ` — ` object `
    - ` number ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 5 ` — ` object `
    - ` text ` — ` string ` (required in this object)
- ` oneOf 6 ` — ` object `
    - ` geometry-ref ` — ` string ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DesignToken": {
      "additionalProperties": false,
      "description": "An open document session and its committed history state, kept outside authored document data.\nSaving preserves a token; committed edits, undo and redo each produce a fresh revision.\nOpening or importing a document creates a fresh identity, including reopening the same file.\nBoth strings are opaque and must only be compared for equality within their open session.",
      "properties": {
        "document_id": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        },
        "revision": {
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "document_id",
        "revision"
      ],
      "type": "object"
    },
    "EventKind": {
      "enum": [
        "press",
        "select",
        "edit",
        "change",
        "enter",
        "exit"
      ],
      "type": "string"
    },
    "FormGuard": {
      "additionalProperties": false,
      "properties": {
        "document_id": {
          "type": "string"
        },
        "revision": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "document_id",
        "revision"
      ],
      "type": "object"
    },
    "UiEvent": {
      "additionalProperties": false,
      "properties": {
        "event": {
          "$ref": "#/$defs/EventKind"
        },
        "panel": {
          "type": "string"
        },
        "path": {
          "type": "string"
        },
        "row": {
          "description": "An opaque row id, separate from the slash path; it may itself contain slashes.",
          "type": [
            "string",
            "null"
          ]
        },
        "value": {
          "anyOf": [
            {
              "$ref": "#/$defs/UiValue"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "panel",
        "event",
        "path"
      ],
      "type": "object"
    },
    "UiValue": {
      "oneOf": [
        {
          "enum": [
            "none"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "flag": {
              "type": "boolean"
            }
          },
          "required": [
            "flag"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "integer": {
              "format": "int64",
              "type": "integer"
            }
          },
          "required": [
            "integer"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "number": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "number"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "text": {
              "type": "string"
            }
          },
          "required": [
            "text"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "geometry-ref": {
              "type": "string"
            }
          },
          "required": [
            "geometry-ref"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "approval": {
      "description": "Exact approval hash returned by plugin.inspect, after permission review.",
      "type": "string"
    },
    "entry": {
      "type": "string"
    },
    "expected_design": {
      "anyOf": [
        {
          "$ref": "#/$defs/DesignToken"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Refuse an edit unless this is still the design state the caller computed against."
    },
    "form_guard": {
      "anyOf": [
        {
          "$ref": "#/$defs/FormGuard"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Populated forms require explicit acknowledgement of this document revision."
    },
    "named": {
      "default": false,
      "description": "Called by name (`<plugin>.<entry>`, as a tool): a missing grant or a read entry's refusal\ncomes back naming the plugin, the grant and how to approve it, or the refused import.",
      "type": "boolean"
    },
    "params": {
      "default": {}
    },
    "path": {
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Run the entry as a live preview: `plugin.preview` answers true inside it. A dialog's\npreview sets it on its scratch design; a script sets it to try that path.",
      "type": "boolean"
    },
    "ui_event": {
      "anyOf": [
        {
          "$ref": "#/$defs/UiEvent"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Explicit panel action notification, separate from the entry's ordinary arguments."
    }
  },
  "required": [
    "path",
    "approval",
    "entry"
  ],
  "title": "RunParams",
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
| ` usage ` | [` RunUsage `](#output-json-schema-type-runusage) \| ` null ` | No | The fuel and host calls the entry used, each beside its limit. Omitted when no entry ran. |  |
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

### Structure: ` usage `

- ` anyOf 1 ` — [` RunUsage `](#output-json-schema-type-runusage)
- ` anyOf 2 ` — ` null `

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

#### Output JSON Schema type RunUsage

` object `

What one finished run used of its budgets, each beside the limit the run had. Every budget of \`runtime.limits\` has its pair of figures here.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deadline_ms ` | ` integer ` | Yes | The run's deadline for that time, in milliseconds. | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel_consumed ` | ` integer ` | Yes | Fuel the guest's code used. | minimum: ` 0 `; format: ` "uint64" ` |
| ` fuel_limit ` | ` integer ` | Yes | The run's fuel budget (\`runtime.limits.fuel\`, under the user's ceiling). | minimum: ` 0 `; format: ` "uint64" ` |
| ` host_calls ` | ` integer ` | Yes | Host calls the guest made. | minimum: ` 0 `; format: ` "uint64" ` |
| ` host_calls_limit ` | ` integer ` | Yes | The run's host-call budget. | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_limit_bytes ` | ` integer ` | Yes | The run's memory budget (\`runtime.limits.memory\_mib\`), in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` memory_peak_bytes ` | ` integer ` | Yes | The largest size the guest's memory reached, in bytes. | minimum: ` 0 `; format: ` "uint64" ` |
| ` running_ms ` | ` integer ` | Yes | The time the guest's own code ran, in whole milliseconds. Time inside host calls does not count, as for the deadline. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    },
    "RunUsage": {
      "description": "What one finished run used of its budgets, each beside the limit the run had.\nEvery budget of `runtime.limits` has its pair of figures here.",
      "properties": {
        "deadline_ms": {
          "description": "The run's deadline for that time, in milliseconds.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fuel_consumed": {
          "description": "Fuel the guest's code used.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "fuel_limit": {
          "description": "The run's fuel budget (`runtime.limits.fuel`, under the user's ceiling).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "host_calls": {
          "description": "Host calls the guest made.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "host_calls_limit": {
          "description": "The run's host-call budget.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "memory_limit_bytes": {
          "description": "The run's memory budget (`runtime.limits.memory_mib`), in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "memory_peak_bytes": {
          "description": "The largest size the guest's memory reached, in bytes.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "running_ms": {
          "description": "The time the guest's own code ran, in whole milliseconds. Time inside host calls does\nnot count, as for the deadline.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "fuel_consumed",
        "fuel_limit",
        "host_calls",
        "host_calls_limit",
        "memory_peak_bytes",
        "memory_limit_bytes",
        "running_ms",
        "deadline_ms"
      ],
      "type": "object"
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
    "usage": {
      "anyOf": [
        {
          "$ref": "#/$defs/RunUsage"
        },
        {
          "type": "null"
        }
      ],
      "description": "The fuel and host calls the entry used, each beside its limit. Omitted when no entry ran."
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
path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON, ui_event?: explicit typed panel action, expected_design?: {document_id, revision} (refuse stale edits with both expected and actual tokens), named?: bool (refusals name the missing grant and how to approve it); explicit native Wasm component execution, one undo step; errors discard all edits
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "plugin.run",
  "label": "Run Plugin",
  "panel": "",
  "params": "path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON, ui_event?: explicit typed panel action, expected_design?: {document_id, revision} (refuse stale edits with both expected and actual tokens), named?: bool (refusals name the missing grant and how to approve it); explicit native Wasm component execution, one undo step; errors discard all edits",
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
| [0.57.0](../../0.57.0/commands/plugin.run.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.run.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.run.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.run.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/plugin.run.md) | metadata changed | input: modified, output: modified |
| [0.43.0](../../0.43.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.run.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
