{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "file.import",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/file.import.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/file.import.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/file.import.json)

## Input JSON Schema

Open a file with an installed importer plugin, as a new, unsaved design. Never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | [` OpenPath `](#input-json-schema-type-openpath) | Yes | The file to import; subject to the caller's file scope. |  |
| ` format ` | ` string \| null ` | No | The importer, as \`plugin\_id.entry\` (see \`plugin.list\`'s \`importers\`). Default: the one that claims the file's extension. | default: ` null ` |
| ` named ` | ` boolean ` | No | Called as the importer's tool: a missing grant comes back naming the plugin, the grant and how to approve it. | default: ` false ` |
| ` options ` | ` not specified ` | No | The importer's declared options. Default: its defaults. | default: ` {} ` |


### Referenced types

#### Input JSON Schema type OpenPath

` string `

A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters). minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "OpenPath": {
      "description": "A file path: text with a character that is not white space, under 4096 bytes long (the schema's maxLength counts characters).",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Open a file with an installed importer plugin, as a new, unsaved design. Never opens a dialog.",
  "properties": {
    "format": {
      "default": null,
      "description": "The importer, as `plugin_id.entry` (see `plugin.list`'s `importers`). Default: the one that\nclaims the file's extension.",
      "type": [
        "string",
        "null"
      ]
    },
    "named": {
      "default": false,
      "description": "Called as the importer's tool: a missing grant comes back naming the plugin, the grant and\nhow to approve it.",
      "type": "boolean"
    },
    "options": {
      "default": {},
      "description": "The importer's declared options. Default: its defaults."
    },
    "path": {
      "$ref": "#/$defs/OpenPath",
      "description": "The file to import; subject to the caller's file scope."
    }
  },
  "required": [
    "path"
  ],
  "title": "ImportParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What an importer made: the new design, and what it could not carry over.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes | How many bodies it has. | minimum: ` 0 `; format: ` "uint" ` |
| ` errors ` | ` integer ` | Yes | How many of them failed to evaluate. | minimum: ` 0 `; format: ` "uint" ` |
| ` features ` | ` integer ` | Yes | How many features the design has. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | The importer that read it, as \`plugin\_id.entry\`. |  |
| ` loss_report ` | [` LossReport `](#output-json-schema-type-lossreport) | Yes | What could not be carried over: a summary and one item per loss. |  |
| ` name ` | ` string ` | Yes | The new design's name. |  |
| ` path ` | ` string ` | Yes | The file imported. |  |
| ` plugin ` | ` string ` | Yes | That importer plugin's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type LossItem

` object `

One thing an importer could not carry over as it was.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` message ` | ` string ` | Yes |  |  |
| ` severity ` | [` LossSeverity `](#output-json-schema-type-lossseverity) | Yes |  |  |
| ` subject ` | ` string ` | Yes | What it is about: a feature, body or part name. May be empty. | default: ` "" ` |
| ` code ` | ` string ` | No | The importer's stable code for this kind of loss, for bug reports. Shown under Details. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` title ` | ` string ` | No | What kind of loss it is, in the user's words, the same for every item of that kind ("Parts of the file kept as they are"): the host shows one line per title with its count. May be empty; the item then stands on its own. |  |


#### Output JSON Schema type LossReport

` object `

What an importer returns besides the design: what it could not carry over. The host shows the summary and items to the user; \`details\` is the importer's own data, kept for programs.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array ` of ([` LossItem `](#output-json-schema-type-lossitem)) | Yes |  | default: ` [] ` |
| ` summary ` | ` string ` | Yes |  | default: ` "" ` |
| ` details ` | ` any ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LossSeverity

` string `

How bad one loss is: kept with a note, carried over in a lesser form, or left out. enum: ` ["info", "degraded", "dropped"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "LossItem": {
      "additionalProperties": false,
      "description": "One thing an importer could not carry over as it was.",
      "properties": {
        "code": {
          "description": "The importer's stable code for this kind of loss, for bug reports. Shown under Details.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": "string"
        },
        "severity": {
          "$ref": "#/$defs/LossSeverity"
        },
        "subject": {
          "default": "",
          "description": "What it is about: a feature, body or part name. May be empty.",
          "type": "string"
        },
        "title": {
          "description": "What kind of loss it is, in the user's words, the same for every item of that kind\n(\"Parts of the file kept as they are\"): the host shows one line per title with its count.\nMay be empty; the item then stands on its own.",
          "type": "string"
        }
      },
      "required": [
        "severity",
        "subject",
        "message"
      ],
      "type": "object"
    },
    "LossReport": {
      "additionalProperties": false,
      "description": "What an importer returns besides the design: what it could not carry over. The host shows\nthe summary and items to the user; `details` is the importer's own data, kept for programs.",
      "properties": {
        "details": true,
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "items": {
          "default": [],
          "items": {
            "$ref": "#/$defs/LossItem"
          },
          "type": "array"
        },
        "summary": {
          "default": "",
          "type": "string"
        }
      },
      "required": [
        "summary",
        "items"
      ],
      "type": "object"
    },
    "LossSeverity": {
      "description": "How bad one loss is: kept with a note, carried over in a lesser form, or left out.",
      "enum": [
        "info",
        "degraded",
        "dropped"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What an importer made: the new design, and what it could not carry over.",
  "properties": {
    "bodies": {
      "description": "How many bodies it has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "errors": {
      "description": "How many of them failed to evaluate.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "features": {
      "description": "How many features the design has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The importer that read it, as `plugin_id.entry`.",
      "type": "string"
    },
    "loss_report": {
      "$ref": "#/$defs/LossReport",
      "description": "What could not be carried over: a summary and one item per loss."
    },
    "name": {
      "description": "The new design's name.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file imported.",
      "type": "string"
    },
    "plugin": {
      "description": "That importer plugin's name.",
      "type": "string"
    }
  },
  "required": [
    "path",
    "format",
    "plugin",
    "name",
    "features",
    "errors",
    "bodies",
    "loss_report"
  ],
  "title": "ImportedDesign",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path, format?: installed importer plugin_id.entry (default: the one claiming the file's extension; see plugin.list importers), options?: the importer's declared options, named?: bool (refusals name the missing grant and how to approve it); opens the file as a new, unsaved design made by the importer plugin and returns its loss_report; never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "import",
  "id": "file.import",
  "label": "Import with Plugin",
  "panel": "",
  "params": "path, format?: installed importer plugin_id.entry (default: the one claiming the file's extension; see plugin.list importers), options?: the importer's declared options, named?: bool (refusals name the missing grant and how to approve it); opens the file as a new, unsaved design made by the importer plugin and returns its loss_report; never opens a dialog",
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
| [0.61.0](../../0.61.0/commands/file.import.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.import.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.import.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.import.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.import.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.import.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.import.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.import.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.import.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
