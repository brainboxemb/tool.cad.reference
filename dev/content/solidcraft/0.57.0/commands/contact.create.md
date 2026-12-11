{
  "referenceBackend": "solidcraft",
  "referenceCategory": "contact",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "contact.create",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/contact.create.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/contact.create.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/contact.create.json)

## Input JSON Schema

Make a contact set: occurrences whose bodies may touch but not pass through each other while joints move. Contact sets are turned on. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrences ` | [` OccurrenceKeys `](#input-json-schema-type-occurrencekeys) | Yes |  |  |
| ` name ` | ` string \| null ` | No | The set's name. Default: "Contact Set" and the first number no set's name has. | default: ` null ` |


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
  "description": "Make a contact set: occurrences whose bodies may touch but not pass through each other while\njoints move. Contact sets are turned on. One undo step.",
  "properties": {
    "name": {
      "default": null,
      "description": "The set's name. Default: \"Contact Set\" and the first number no set's name has.",
      "type": [
        "string",
        "null"
      ]
    },
    "occurrences": {
      "$ref": "#/$defs/OccurrenceKeys"
    }
  },
  "required": [
    "occurrences"
  ],
  "title": "ContactCreateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`contact.create\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` set ` | ` integer ` | Yes | The new set's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `contact.create` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "set": {
      "description": "The new set's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "set",
    "name"
  ],
  "title": "ContactSetCreated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrences: [ids or names] (two or more); name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "contact_new",
  "id": "contact.create",
  "label": "New Contact Set",
  "panel": "ASSEMBLE",
  "params": "occurrences: [ids or names] (two or more); name?",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/contact.create.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/contact.create.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/contact.create.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/contact.create.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/contact.create.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/contact.create.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/contact.create.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/contact.create.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/contact.create.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/contact.create.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/contact.create.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
