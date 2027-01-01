{
  "referenceBackend": "solidcraft",
  "referenceCategory": "engine",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "engine.commands",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/engine.commands.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/engine.commands.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/engine.commands.json)

## Input JSON Schema

List every command: its id, label, category, ribbon placements, icon, shortcut, parameter prose and whether it can run now.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List every command: its id, label, category, ribbon placements, icon, shortcut, parameter prose and\nwhether it can run now.",
  "title": "CommandsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

- ` Array item ` — [` CommandEntry `](#output-json-schema-type-commandentry)

### Referenced types

#### Output JSON Schema type CommandEntry

` object `

One command of \`engine.commands\`' list.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` disabled_reason ` | ` string \| null ` | Yes | Why it can't; \`null\` when it can. |  |
| ` enabled ` | ` boolean ` | Yes | Whether it can run in the session's state now. |  |
| ` icon ` | ` string ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The command's id, such as \`solid.extrude\`. |  |
| ` label ` | ` string ` | Yes | The command’s own label, not its ribbon caption. |  |
| ` panel ` | ` string ` | Yes | The command’s own category, not its ribbon placement. |  |
| ` params ` | ` string ` | Yes | The parameter documentation, as prose (\`engine.describe\` has the schemas). |  |
| ` ribbon ` | ` array ` of ([` Placement `](#output-json-schema-type-placement)) | Yes | Default built-in ribbon placements, in English; empty when absent. |  |
| ` shortcut ` | ` string \| null ` | Yes |  |  |
| ` state ` | [` CommandState `](#output-json-schema-type-commandstate) | Yes |  |  |
| ` tab ` | ` string ` | Yes | The command’s legacy tab category, not its ribbon placement. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planned ` | ` string \| null ` | No | For a command that is planned and not built yet: what is planned. |  |


#### Output JSON Schema type CommandState

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checked ` | ` boolean \| null ` | Yes | The toggle's value, or None for a command without a single check mark. |  |
| ` pressed ` | ` boolean ` | Yes | A tool is running, a window is open, or the command's effect is active. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Placement

` object `

One default placement, before user customisation or responsive overflow.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` string ` | Yes |  |  |
| ` in_menu ` | ` boolean ` | Yes | True for a group menu entry rather than a promoted button. |  |
| ` label ` | ` string ` | Yes |  |  |
| ` tab ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CommandEntry": {
      "description": "One command of `engine.commands`' list.",
      "properties": {
        "disabled_reason": {
          "description": "Why it can't; `null` when it can.",
          "type": [
            "string",
            "null"
          ]
        },
        "enabled": {
          "description": "Whether it can run in the session's state now.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "icon": {
          "type": "string"
        },
        "id": {
          "description": "The command's id, such as `solid.extrude`.",
          "type": "string"
        },
        "label": {
          "description": "The command’s own label, not its ribbon caption.",
          "type": "string"
        },
        "panel": {
          "description": "The command’s own category, not its ribbon placement.",
          "type": "string"
        },
        "params": {
          "description": "The parameter documentation, as prose (`engine.describe` has the schemas).",
          "type": "string"
        },
        "planned": {
          "description": "For a command that is planned and not built yet: what is planned.",
          "type": [
            "string",
            "null"
          ]
        },
        "ribbon": {
          "description": "Default built-in ribbon placements, in English; empty when absent.",
          "items": {
            "$ref": "#/$defs/Placement"
          },
          "type": "array"
        },
        "shortcut": {
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/CommandState"
        },
        "tab": {
          "description": "The command’s legacy tab category, not its ribbon placement.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "label",
        "tab",
        "panel",
        "ribbon",
        "icon",
        "shortcut",
        "params",
        "enabled",
        "state",
        "disabled_reason"
      ],
      "type": "object"
    },
    "CommandState": {
      "properties": {
        "checked": {
          "description": "The toggle's value, or None for a command without a single check mark.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "pressed": {
          "description": "A tool is running, a window is open, or the command's effect is active.",
          "type": "boolean"
        }
      },
      "required": [
        "checked",
        "pressed"
      ],
      "type": "object"
    },
    "Placement": {
      "description": "One default placement, before user customisation or responsive overflow.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "group": {
          "type": "string"
        },
        "in_menu": {
          "description": "True for a group menu entry rather than a promoted button.",
          "type": "boolean"
        },
        "label": {
          "type": "string"
        },
        "tab": {
          "type": "string"
        }
      },
      "required": [
        "tab",
        "group",
        "label",
        "in_menu"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "items": {
    "$ref": "#/$defs/CommandEntry"
  },
  "title": "Array_of_CommandEntry",
  "type": "array"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → [{id, label, tab, panel, icon, shortcut, params, enabled, state: {checked, pressed}, disabled_reason, planned?}]: every command in toolbar order, then the runtime entries of the installed plugins. params is the command's description as prose; enabled says whether it can run now, and disabled_reason why not (null when it can). engine.describe gives one command's schemas
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "engine.commands",
  "label": "List Commands",
  "panel": "",
  "params": "no parameters → [{id, label, tab, panel, icon, shortcut, params, enabled, state: {checked, pressed}, disabled_reason, planned?}]: every command in toolbar order, then the runtime entries of the installed plugins. params is the command's description as prose; enabled says whether it can run now, and disabled_reason why not (null when it can). engine.describe gives one command's schemas",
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
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
