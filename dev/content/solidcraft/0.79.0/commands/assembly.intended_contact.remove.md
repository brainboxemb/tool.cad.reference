{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.intended_contact.remove",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.intended_contact.remove.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.intended_contact.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.intended_contact.remove.json)

## Input JSON Schema

Remove a saved pair: the two sides as they were saved, in either order. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` PartRef `](#input-json-schema-type-partref) | Yes | One side: a body's name, or an occurrence's id or name. |  |
| ` b ` | [` PartRef `](#input-json-schema-type-partref) | Yes | The other side. |  |


### Referenced types

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "PartRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove a saved pair: the two sides as they were saved, in either order. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/PartRef",
      "description": "One side: a body's name, or an occurrence's id or name."
    },
    "b": {
      "$ref": "#/$defs/PartRef",
      "description": "The other side."
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "IntendedContactRemoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.intended\_contact.remove\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many pairs the design saves now. | minimum: ` 0 `; format: ` "uint" ` |
| ` removed ` | [` IntendedContactInfo `](#output-json-schema-type-intendedcontactinfo) | Yes | The pair removed. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ContactSideInfo

` object `

One side of a saved pair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` found ` | ` boolean ` | Yes | Whether the design still has it. A pair with a side it no longer has matches nothing. |  |
| ` name ` | ` string ` | Yes | The body's or the occurrence's name as the design shows it now. |  |
| ` body ` | ` string \| null ` | No | The body, by its name in the design, when the side is a body. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` occurrence ` | ` integer \| null ` | No | The occurrence's id, when the side is an occurrence (every body under it). | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type IntendedContactInfo

` object `

A saved pair.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` ContactSideInfo `](#output-json-schema-type-contactsideinfo) | Yes |  |  |
| ` b ` | [` ContactSideInfo `](#output-json-schema-type-contactsideinfo) | Yes |  |  |
| ` reason ` | ` string ` | Yes | Why the two are meant to meet. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ContactSideInfo": {
      "description": "One side of a saved pair.",
      "properties": {
        "body": {
          "description": "The body, by its name in the design, when the side is a body.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "found": {
          "description": "Whether the design still has it. A pair with a side it no longer has matches nothing.",
          "type": "boolean"
        },
        "name": {
          "description": "The body's or the occurrence's name as the design shows it now.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence's id, when the side is an occurrence (every body under it).",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "found"
      ],
      "type": "object"
    },
    "IntendedContactInfo": {
      "description": "A saved pair.",
      "properties": {
        "a": {
          "$ref": "#/$defs/ContactSideInfo"
        },
        "b": {
          "$ref": "#/$defs/ContactSideInfo"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why the two are meant to meet.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.intended_contact.remove` returns.",
  "properties": {
    "count": {
      "description": "How many pairs the design saves now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "removed": {
      "$ref": "#/$defs/IntendedContactInfo",
      "description": "The pair removed."
    }
  },
  "required": [
    "removed",
    "count"
  ],
  "title": "IntendedContactRemoved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: the pair as saved, in either order: a body by the name saved, an occurrence by its id or its name (each side is read first as add reads it, a body's name before an occurrence's; a side the design no longer has is named by what was saved, so a broken contact can be removed) → removed {a, b, reason}, count. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "assembly.intended_contact.remove",
  "label": "Remove Intended Contact",
  "panel": "",
  "params": "a, b: the pair as saved, in either order: a body by the name saved, an occurrence by its id or its name (each side is read first as add reads it, a body's name before an occurrence's; a side the design no longer has is named by what was saved, so a broken contact can be removed) → removed {a, b, reason}, count. One undo step",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
