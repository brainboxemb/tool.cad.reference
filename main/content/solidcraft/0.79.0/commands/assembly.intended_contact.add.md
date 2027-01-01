{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.intended_contact.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.intended_contact.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.intended_contact.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.intended_contact.add.json)

## Input JSON Schema

Save a pair of parts as touching or overlapping by design, with why: Interference and Clearance then list the pair as intended, apart from the clashes to fix. A pair saved again takes the new reason. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` PartRef `](#input-json-schema-type-partref) | Yes | One side: a body's name, or an occurrence's id or name, which means every body under it. |  |
| ` b ` | [` PartRef `](#input-json-schema-type-partref) | Yes | The other side, in the same forms. |  |
| ` reason ` | ` string ` | Yes | Why the two are meant to meet, such as "soldered to its pad". Not blank. | minLength: ` 1 `; maxLength: ` 500 ` |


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
  "description": "Save a pair of parts as touching or overlapping by design, with why: Interference and\nClearance then list the pair as intended, apart from the clashes to fix. A pair saved again\ntakes the new reason. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/PartRef",
      "description": "One side: a body's name, or an occurrence's id or name, which means every body under it."
    },
    "b": {
      "$ref": "#/$defs/PartRef",
      "description": "The other side, in the same forms."
    },
    "reason": {
      "description": "Why the two are meant to meet, such as \"soldered to its pad\". Not blank.",
      "maxLength": 500,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "a",
    "b",
    "reason"
  ],
  "title": "IntendedContactAddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.intended\_contact.add\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` contact ` | [` IntendedContactInfo `](#output-json-schema-type-intendedcontactinfo) | Yes | The pair as saved. |  |
| ` count ` | ` integer ` | Yes | How many pairs the design saves now. | minimum: ` 0 `; format: ` "uint" ` |
| ` replaced ` | ` boolean ` | Yes | Whether the pair was saved already and took the new reason. |  |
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
  "description": "What `assembly.intended_contact.add` returns.",
  "properties": {
    "contact": {
      "$ref": "#/$defs/IntendedContactInfo",
      "description": "The pair as saved."
    },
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
    "replaced": {
      "description": "Whether the pair was saved already and took the new reason.",
      "type": "boolean"
    }
  },
  "required": [
    "contact",
    "replaced",
    "count"
  ],
  "title": "IntendedContactSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: a body's name, or an occurrence's id or name (every body under it); reason: why the two are meant to touch or overlap (not blank, at most 500 characters) → contact {a, b: {body? | occurrence?, name, found}, reason}, replaced (the pair was saved already and took the new reason), count. Saved in the design: inspect.interference then gives the pair the intent "intended: declared (reason)" and inspect.clearance lists it under `intended`, apart from the clashes to fix. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.intended_contact.add",
  "label": "Mark Contact Intended",
  "panel": "",
  "params": "a, b: a body's name, or an occurrence's id or name (every body under it); reason: why the two are meant to touch or overlap (not blank, at most 500 characters) → contact {a, b: {body? | occurrence?, name, found}, reason}, replaced (the pair was saved already and took the new reason), count. Saved in the design: inspect.interference then gives the pair the intent \"intended: declared (reason)\" and inspect.clearance lists it under `intended`, apart from the clashes to fix. One undo step",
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
