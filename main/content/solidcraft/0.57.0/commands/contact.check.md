{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "contact.check",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/contact.check.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/contact.check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/contact.check.json)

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

What \`contact.check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` collisions ` | ` array ` of ([` ContactCollision `](#output-json-schema-type-contactcollision)) | Yes | The pairs of occurrences in one contact set whose bodies pass through each other now; none while contact is off. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` collisions `

- ` Array item ` — [` ContactCollision `](#output-json-schema-type-contactcollision)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ContactCollision

` object `

Two occurrences whose bodies pass through each other.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The occurrences' names. |  |
| ` b ` | ` string ` | Yes |  |  |
| ` depth_mm ` | ` number ` | Yes | How deep (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactCollision": {
      "description": "Two occurrences whose bodies pass through each other.",
      "properties": {
        "a": {
          "description": "The occurrences' names.",
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "depth_mm": {
          "description": "How deep (mm).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "depth_mm"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `contact.check` returns.",
  "properties": {
    "collisions": {
      "description": "The pairs of occurrences in one contact set whose bodies pass through each other now;\nnone while contact is off.",
      "items": {
        "$ref": "#/$defs/ContactCollision"
      },
      "type": "array"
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
    }
  },
  "required": [
    "collisions"
  ],
  "title": "ContactCheck",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ pairs in contact sets that pass through each other now
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "contact.check",
  "label": "Check Contact",
  "panel": "",
  "params": "→ pairs in contact sets that pass through each other now",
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
| [0.61.0](../../0.61.0/commands/contact.check.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/contact.check.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/contact.check.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/contact.check.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/contact.check.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/contact.check.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/contact.check.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/contact.check.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/contact.check.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/contact.check.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/contact.check.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
