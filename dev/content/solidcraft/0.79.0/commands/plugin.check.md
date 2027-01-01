{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "plugin.check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/plugin.check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/plugin.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/plugin.check.json)

## Input JSON Schema

Check a plugin package without running it: what Install and a call would check.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | A package folder (\`plugin.json\` and its component; its \`tests\` folder is left out) or a plugin \`.zip\`; subject to the caller's file scope. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check a plugin package without running it: what Install and a call would check.",
  "properties": {
    "path": {
      "description": "A package folder (`plugin.json` and its component; its `tests` folder is left out) or a\nplugin `.zip`; subject to the caller's file scope.",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "CheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ok ` | ` boolean ` | Yes | Whether the package has no errors: it installs, and its component links to this app. |  |
| ` path ` | ` string ` | Yes |  |  |
| ` problems ` | ` array ` of ([` CheckProblem `](#output-json-schema-type-checkproblem)) | Yes | Every problem found, errors first. |  |
| ` approval ` | ` string \| null ` | No | SHA-256 of the exact manifest and component, as \`plugin.inspect\` and \`plugin.install\` report it. |  |
| ` entries ` | ` array ` of ([` Entry `](#output-json-schema-type-entry)) | No | The entries it declares. |  |
| ` extensions ` | ` object ` | No | Optional metadata reserved for future hosts; never grants permissions. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` granted_capabilities ` | ` array ` of (` string `) | No | Required capabilities and the optional capabilities this host supports; grants no permissions. |  |
| ` id ` | ` string \| null ` | No |  |  |
| ` kind ` | ` string \| null ` | No | \`command\`, \`importer\`, or \`metadata\` for a manifest with no runtime. |  |
| ` min_host_version ` | ` string \| null ` | No | Oldest SolidCraft version it supports, when declared. |  |
| ` name ` | ` string \| null ` | No |  |  |
| ` optional_capabilities ` | ` array ` of (` string `) | No | Capabilities it uses when available, as \`name@major.minor\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` version ` | ` string \| null ` | No |  |  |


### Structure: ` entries `

- ` Array item ` — [` Entry `](#output-json-schema-type-entry)

### Structure: ` granted_capabilities `

- ` Array item ` — ` string `

### Structure: ` optional_capabilities `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` problems `

- ` Array item ` — [` CheckProblem `](#output-json-schema-type-checkproblem)

### Referenced types

#### Output JSON Schema type CheckProblem

` object `

One thing wrong with a package, and how to fix it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` field ` | ` string ` | Yes | The manifest field (\`runtime.limits.fuel\`), \`plugin.json\`, \`package\` or \`component\`. |  |
| ` fix ` | ` string ` | Yes | What to change. |  |
| ` problem ` | ` string ` | Yes | What is wrong, as the app says it when it refuses the package. |  |
| ` severity ` | [` Severity `](#output-json-schema-type-severity) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Effect

` "read" ` \| ` "edit" ` \| ` "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### Output JSON Schema type Entry

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dialog_hook ` | ` boolean ` | Yes | Opt in to the read-only dialog-provider export (dialog@0.1). |  |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions an import or export slot claims: lowercase, without the dot. Empty for a command. |  |
| ` input_schema ` | ` not specified ` | Yes | The entry's options, as an object schema. A format slot's options are drawn as a form before the import or export. |  |
| ` job ` | ` boolean ` | Yes | A long job: it runs for up to \[\`JOB\_DEADLINE\_SECONDS\`\] instead of the runtime's \`deadline\_ms\`, and shows its progress in the app's operations. |  |
| ` kind ` | [` EntryKind `](#output-json-schema-type-entrykind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` output ` | [` ExportOutput `](#output-json-schema-type-exportoutput) | Yes | Export slots returning multiple files return a zip archive of relative paths. |  |
| ` slots ` | ` array ` of ([` UiSlot `](#output-json-schema-type-uislot)) | Yes |  |  |
| ` description ` | ` string \| null ` | No | Plain text summary shown in the install review. | maxLength: ` 240 ` |
| ` file_first ` | ` boolean ` | No | Importers only: File \> Open, a drop and the importer's menu entry choose the file first and then show the options, so they can match it. Absent or false shows the options first. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` host_ui ` | ` boolean \| null ` | No | \`Some(false)\`: the entry has no item in the Model tab's Plugins group or the Plugins menu, and declares no slots. It stays a \`\<plugin\>.\<entry\>\` command for MCP, scripts and panels. None and \`Some(true)\` follow slot placement. |  |
| ` input_property_order ` | ` object ` | No | Property names in declaration order, keyed by the object schema's JSON Pointer (the empty string for the root). Host metadata keeps that order across entry round trips; ordinary JSON maps remain sorted. Missing keys use the dialog's usual field order. |  |
| ` label ` | ` string ` | No | A format slot's name in the app's Open and Export lists ("Sample mesh"). Empty: the plugin's name. |  |
| ` model_group ` | ` boolean \| null ` | No | Whether this entry appears in the Model tab's default Plugins group. None follows slot placement. |  |
| ` needs_plugin_data ` | ` boolean ` | No | Export slots only: the export also reads the design's own data of this plugin (RFC 0015 §5). Accepted now; the data is passed once per-design plugin data lands. |  |
| ` title ` | ` string \| null ` | No | Plain text shown in the install review; absent uses the entry id. | minLength: ` 1 `; maxLength: ` 80 ` |


#### Output JSON Schema type EntryKind

` string `

What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC 0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter writes the open design as a file of a claimed extension. enum: ` ["command", "importer", "exporter"] `


#### Output JSON Schema type ExportOutput

` string `

What an export slot returns through \`export-file\`: one file, or a zip of relative paths. enum: ` ["file", "files"] `


#### Output JSON Schema type Severity

` string `

How bad a problem is: an error stops the plugin installing or running; a warning does not. enum: ` ["error", "warning"] `


#### Output JSON Schema type UiSlot

` object ` \| ` object `

Apps decide which named slots exist. Plugins only declare placement preferences.

- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "menu" ` (required in this object)
    - ` label ` — ` string \| null `
    - ` name ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "ribbon" ` (required in this object)
    - ` label ` — ` string \| null `
    - ` model_group ` — ` boolean \| null `
    - ` name ` — ` string ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckProblem": {
      "description": "One thing wrong with a package, and how to fix it.",
      "properties": {
        "field": {
          "description": "The manifest field (`runtime.limits.fuel`), `plugin.json`, `package` or `component`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fix": {
          "description": "What to change.",
          "type": "string"
        },
        "problem": {
          "description": "What is wrong, as the app says it when it refuses the package.",
          "type": "string"
        },
        "severity": {
          "$ref": "#/$defs/Severity"
        }
      },
      "required": [
        "severity",
        "field",
        "problem",
        "fix"
      ],
      "type": "object"
    },
    "Effect": {
      "oneOf": [
        {
          "const": "read",
          "description": "Reads the open design and changes nothing.",
          "type": "string"
        },
        {
          "const": "edit",
          "description": "Changes the open design.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Opens a file as a new design and leaves the open one as it is: every importer's effect.",
          "type": "string"
        }
      ]
    },
    "Entry": {
      "properties": {
        "description": {
          "description": "Plain text summary shown in the install review.",
          "maxLength": 240,
          "type": [
            "string",
            "null"
          ]
        },
        "dialog_hook": {
          "description": "Opt in to the read-only dialog-provider export (dialog@0.1).",
          "type": "boolean"
        },
        "effect": {
          "$ref": "#/$defs/Effect"
        },
        "extensions": {
          "description": "The file extensions an import or export slot claims: lowercase, without the dot. Empty for\na command.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "file_first": {
          "description": "Importers only: File > Open, a drop and the importer's menu entry choose the file first and\nthen show the options, so they can match it. Absent or false shows the options first.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "host_ui": {
          "description": "`Some(false)`: the entry has no item in the Model tab's Plugins group or the Plugins menu, and\ndeclares no slots. It stays a `<plugin>.<entry>` command for MCP, scripts and panels. None\nand `Some(true)` follow slot placement.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "input_property_order": {
          "additionalProperties": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "description": "Property names in declaration order, keyed by the object schema's JSON Pointer (the\nempty string for the root). Host metadata keeps that order across entry round trips;\nordinary JSON maps remain sorted. Missing keys use the dialog's usual field order.",
          "type": "object"
        },
        "input_schema": {
          "description": "The entry's options, as an object schema. A format slot's options are drawn as a form\nbefore the import or export."
        },
        "job": {
          "description": "A long job: it runs for up to [`JOB_DEADLINE_SECONDS`] instead of the runtime's `deadline_ms`,\nand shows its progress in the app's operations.",
          "type": "boolean"
        },
        "kind": {
          "$ref": "#/$defs/EntryKind"
        },
        "label": {
          "description": "A format slot's name in the app's Open and Export lists (\"Sample mesh\"). Empty: the\nplugin's name.",
          "type": "string"
        },
        "model_group": {
          "description": "Whether this entry appears in the Model tab's default Plugins group. None follows slot placement.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "name": {
          "type": "string"
        },
        "needs_plugin_data": {
          "description": "Export slots only: the export also reads the design's own data of this plugin (RFC 0015\n§5). Accepted now; the data is passed once per-design plugin data lands.",
          "type": "boolean"
        },
        "output": {
          "$ref": "#/$defs/ExportOutput",
          "description": "Export slots returning multiple files return a zip archive of relative paths."
        },
        "slots": {
          "items": {
            "$ref": "#/$defs/UiSlot"
          },
          "type": "array"
        },
        "title": {
          "description": "Plain text shown in the install review; absent uses the entry id.",
          "maxLength": 80,
          "minLength": 1,
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "kind",
        "extensions",
        "output",
        "effect",
        "input_schema",
        "dialog_hook",
        "slots",
        "job"
      ],
      "type": "object"
    },
    "EntryKind": {
      "description": "What an entry is: a command the plugin runs on the open design, or a file-format slot (RFC\n0015 §4): an importer turns a file of a claimed extension into a new design, and an exporter\nwrites the open design as a file of a claimed extension.",
      "enum": [
        "command",
        "importer",
        "exporter"
      ],
      "type": "string"
    },
    "ExportOutput": {
      "description": "What an export slot returns through `export-file`: one file, or a zip of relative paths.",
      "enum": [
        "file",
        "files"
      ],
      "type": "string"
    },
    "Severity": {
      "description": "How bad a problem is: an error stops the plugin installing or running; a warning does not.",
      "enum": [
        "error",
        "warning"
      ],
      "type": "string"
    },
    "UiSlot": {
      "description": "Apps decide which named slots exist. Plugins only declare placement preferences.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "menu",
              "type": "string"
            },
            "label": {
              "type": [
                "string",
                "null"
              ]
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "name"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "ribbon",
              "type": "string"
            },
            "label": {
              "type": [
                "string",
                "null"
              ]
            },
            "model_group": {
              "type": [
                "boolean",
                "null"
              ]
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "kind",
            "name"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "approval": {
      "description": "SHA-256 of the exact manifest and component, as `plugin.inspect` and `plugin.install` report it.",
      "type": [
        "string",
        "null"
      ]
    },
    "entries": {
      "description": "The entries it declares.",
      "items": {
        "$ref": "#/$defs/Entry"
      },
      "type": "array"
    },
    "extensions": {
      "additionalProperties": true,
      "description": "Optional metadata reserved for future hosts; never grants permissions.",
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "granted_capabilities": {
      "description": "Required capabilities and the optional capabilities this host supports; grants no permissions.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "id": {
      "type": [
        "string",
        "null"
      ]
    },
    "kind": {
      "description": "`command`, `importer`, or `metadata` for a manifest with no runtime.",
      "type": [
        "string",
        "null"
      ]
    },
    "min_host_version": {
      "description": "Oldest SolidCraft version it supports, when declared.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "type": [
        "string",
        "null"
      ]
    },
    "ok": {
      "description": "Whether the package has no errors: it installs, and its component links to this app.",
      "type": "boolean"
    },
    "optional_capabilities": {
      "description": "Capabilities it uses when available, as `name@major.minor`.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "type": "string"
    },
    "problems": {
      "description": "Every problem found, errors first.",
      "items": {
        "$ref": "#/$defs/CheckProblem"
      },
      "type": "array"
    },
    "version": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "ok",
    "path",
    "problems"
  ],
  "title": "CheckResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: plugin package folder or .zip; checks it as Install and a call would (manifest, size limits, permissions, the component's WIT world and version) and lists each problem with how to fix it; runs no plugin code and installs nothing
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "plugin.check",
  "label": "Check Plugin",
  "panel": "",
  "params": "path: plugin package folder or .zip; checks it as Install and a call would (manifest, size limits, permissions, the component's WIT world and version) and lists each problem with how to fix it; runs no plugin code and installs nothing",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
