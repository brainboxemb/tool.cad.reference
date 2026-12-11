{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "contact.edit",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/contact.edit.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/contact.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/contact.edit.json)

## Input JSON Schema

Change a contact set: its occurrences, its name, or whether it's suppressed; or delete it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` set ` | ` number \| string ` | Yes | The contact set, by id (a number) or name. |  |
| ` delete ` | ` boolean \| null ` | No | Delete the set instead; the other keys are then not used. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The set's new name; blank text keeps the name. | default: ` null ` |
| ` occurrences ` | [` OccurrenceKeys `](#input-json-schema-type-occurrencekeys) | No | The set's new occurrences, replacing them all. |  |
| ` suppressed ` | ` boolean \| null ` | No | Suppress the set (it stops nothing) or not. | default: ` null ` |


### Referenced types

#### Input JSON Schema type OccurrenceKeys

` array ` of (` number \| string `)

Two or more occurrences, each by id (a number) or name; not the root. minItems: ` 2 `; maxItems: ` 10000 `

- ` Array item ` — ` number \| string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "OccurrenceKeys": {
      "description": "Two or more occurrences, each by id (a number) or name; not the root.",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 10000,
      "minItems": 2,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a contact set: its occurrences, its name, or whether it's suppressed; or delete it. One\nundo step.",
  "properties": {
    "delete": {
      "default": null,
      "description": "Delete the set instead; the other keys are then not used. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The set's new name; blank text keeps the name.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrences": {
      "$ref": "#/$defs/OccurrenceKeys",
      "description": "The set's new occurrences, replacing them all."
    },
    "set": {
      "description": "The contact set, by id (a number) or name.",
      "type": [
        "number",
        "string"
      ]
    },
    "suppressed": {
      "default": null,
      "description": "Suppress the set (it stops nothing) or not.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "set"
  ],
  "title": "ContactEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`contact.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "The set was deleted.",
      "properties": {
        "deleted": {
          "description": "Always true.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "deleted"
      ],
      "type": "object"
    },
    {
      "description": "The set was changed.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "set": {
          "description": "The set's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "set"
      ],
      "type": "object"
    }
  ],
  "description": "What `contact.edit` returns.",
  "properties": {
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
    }
  },
  "title": "ContactSetEdited",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
set: id|name; occurrences?; name?; suppressed?: bool; delete?: bool
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "contact.edit",
  "label": "Edit Contact Set",
  "panel": "",
  "params": "set: id|name; occurrences?; name?; suppressed?: bool; delete?: bool",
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
| [0.61.0](../../0.61.0/commands/contact.edit.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/contact.edit.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/contact.edit.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/contact.edit.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/contact.edit.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
