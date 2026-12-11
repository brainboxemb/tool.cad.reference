{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "contact.list",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/contact.list.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/contact.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/contact.list.json)

## Input JSON Schema

No parameters: \`contact.enable\_all\` (every occurrence takes part in contact, as one set), \`contact.disable\_all\` (contact off), \`contact.list\` and \`contact.check\` (read only).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: `contact.enable_all` (every occurrence takes part in contact, as one set),\n`contact.disable_all` (contact off), `contact.list` and `contact.check` (read only).",
  "title": "ContactNoParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`contact.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all ` | ` boolean ` | Yes | Whether every occurrence takes part, as one set, instead of \`sets\`. |  |
| ` enabled ` | ` boolean ` | Yes | Whether contact is on. |  |
| ` sets ` | ` array ` of ([` ContactSetInfo `](#output-json-schema-type-contactsetinfo)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sets `

- ` Array item ` — [` ContactSetInfo `](#output-json-schema-type-contactsetinfo)

### Referenced types

#### Output JSON Schema type ContactSetInfo

` object `

A contact set, as the design saves it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` integer `) | Yes | Its occurrences' ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` suppressed ` | ` boolean ` | No | Present, and true, when the set is suppressed. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactSetInfo": {
      "description": "A contact set, as the design saves it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "occurrences": {
          "description": "Its occurrences' ids.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "suppressed": {
          "description": "Present, and true, when the set is suppressed.",
          "type": "boolean"
        }
      },
      "required": [
        "id",
        "name",
        "occurrences"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `contact.list` returns.",
  "properties": {
    "all": {
      "description": "Whether every occurrence takes part, as one set, instead of `sets`.",
      "type": "boolean"
    },
    "enabled": {
      "description": "Whether contact is on.",
      "type": "boolean"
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
    "sets": {
      "items": {
        "$ref": "#/$defs/ContactSetInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "enabled",
    "all",
    "sets"
  ],
  "title": "ContactSets",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ sets, enabled, all
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "contact.list",
  "label": "List Contact Sets",
  "panel": "",
  "params": "→ sets, enabled, all",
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
| [0.61.0](../../0.61.0/commands/contact.list.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/contact.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/contact.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/contact.list.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/contact.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/contact.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/contact.list.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/contact.list.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/contact.list.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/contact.list.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/contact.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
