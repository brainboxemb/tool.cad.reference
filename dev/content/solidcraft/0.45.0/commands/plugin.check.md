{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "plugin.check",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/plugin.check.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/plugin.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/plugin.check.json)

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
| ` id ` | ` string \| null ` | No |  |  |
| ` kind ` | ` string \| null ` | No | \`command\`, \`importer\`, or \`metadata\` for a manifest with no runtime. |  |
| ` name ` | ` string \| null ` | No |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` version ` | ` string \| null ` | No |  |  |


### Structure: ` entries `

- ` Array item ` — [` Entry `](#output-json-schema-type-entry)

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


#### Output JSON Schema type Effect

` "read" ` \| ` "edit" ` \| ` "open" `



- ` oneOf 1 ` — ` "read" `: Reads the open design and changes nothing.
- ` oneOf 2 ` — ` "edit" `: Changes the open design.
- ` oneOf 3 ` — ` "open" `: Opens a file as a new design and leaves the open one as it is: every importer's effect.

#### Output JSON Schema type Entry

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` effect ` | [` Effect `](#output-json-schema-type-effect) | Yes |  |  |
| ` extensions ` | ` array ` of (` string `) | Yes | The file extensions an importer claims: lowercase, without the dot. Empty for a command. |  |
| ` input_schema ` | ` any ` | Yes |  |  |
| ` kind ` | [` EntryKind `](#output-json-schema-type-entrykind) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` slots ` | ` array ` of ([` UiSlot `](#output-json-schema-type-uislot)) | Yes |  |  |


#### Output JSON Schema type EntryKind

` string `

What an entry is: a command the plugin runs on the open design, or an importer that turns a file of a claimed extension into a new design. enum: ` ["command", "importer"] `


#### Output JSON Schema type Severity

` string `

How bad a problem is: an error stops the plugin installing or running; a warning does not. enum: ` ["error", "warning"] `


#### Output JSON Schema type UiSlot

` object ` \| ` object `

Apps decide which named slots exist. Plugins only declare placement preferences.

- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "menu" ` (required in this object)
    - ` name ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "ribbon" ` (required in this object)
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
        "effect": {
          "$ref": "#/$defs/Effect"
        },
        "extensions": {
          "description": "The file extensions an importer claims: lowercase, without the dot. Empty for a command.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "input_schema": true,
        "kind": {
          "$ref": "#/$defs/EntryKind"
        },
        "name": {
          "type": "string"
        },
        "slots": {
          "items": {
            "$ref": "#/$defs/UiSlot"
          },
          "type": "array"
        }
      },
      "required": [
        "name",
        "kind",
        "extensions",
        "effect",
        "input_schema",
        "slots"
      ],
      "type": "object"
    },
    "EntryKind": {
      "description": "What an entry is: a command the plugin runs on the open design, or an importer that turns a\nfile of a claimed extension into a new design.",
      "enum": [
        "command",
        "importer"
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
            "kind": {
              "const": "menu",
              "type": "string"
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
            "kind": {
              "const": "ribbon",
              "type": "string"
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
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.check.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plugin.check.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.check.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plugin.check.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.check.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.check.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/plugin.check.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.check.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.check.md) | unchanged | output: modified |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
