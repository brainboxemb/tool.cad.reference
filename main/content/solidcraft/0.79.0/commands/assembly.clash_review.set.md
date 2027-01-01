{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.clash_review.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.clash_review.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.clash_review.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.clash_review.set.json)

## Input JSON Schema

Save what was decided about a pair of parts that clash or come too close: accepted (they are meant to meet), to fix, or open (not settled). The overlap or gap the pair has now is saved with it, so a later check says when it is another one. A pair decided again takes the new decision and the new values. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` PartRef `](#input-json-schema-type-partref) | Yes | One side: a body's name, or an occurrence's id or name, which means every body under it. |  |
| ` b ` | [` PartRef `](#input-json-schema-type-partref) | Yes | The other side, in the same forms. |  |
| ` state ` | [` ClashDecisionState `](#input-json-schema-type-clashdecisionstate) | Yes |  |  |
| ` clearance ` | ` number \| null ` | No | Gaps below this are saved with the decision, in mm: 0 to 1 000 000 (default: the last saved check's, else 0). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` reason ` | ` string \| null ` | No | Why, such as "press fit". Needed to accept a pair; left out, a pair decided the same way before keeps its reason. | default: ` null `; maxLength: ` 500 ` |


### Referenced types

#### Input JSON Schema type ClashDecisionState

` "accepted" ` \| ` "to_fix" ` \| ` "open" `

What a person decided about a pair.

- ` oneOf 1 ` — ` "accepted" `: They are meant to meet. The same as an intended contact (\`assembly.intended\_contact.add\`).
- ` oneOf 2 ` — ` "to_fix" `: A clash to be fixed.
- ` oneOf 3 ` — ` "open" `: Not settled yet.

#### Input JSON Schema type PartRef

` number \| string `

An occurrence's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ClashDecisionState": {
      "description": "What a person decided about a pair.",
      "oneOf": [
        {
          "const": "accepted",
          "description": "They are meant to meet. The same as an intended contact (`assembly.intended_contact.add`).",
          "type": "string"
        },
        {
          "const": "to_fix",
          "description": "A clash to be fixed.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Not settled yet.",
          "type": "string"
        }
      ]
    },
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
  "description": "Save what was decided about a pair of parts that clash or come too close: accepted (they are\nmeant to meet), to fix, or open (not settled). The overlap or gap the pair has now is saved with\nit, so a later check says when it is another one. A pair decided again takes the new decision\nand the new values. One undo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/PartRef",
      "description": "One side: a body's name, or an occurrence's id or name, which means every body under it."
    },
    "b": {
      "$ref": "#/$defs/PartRef",
      "description": "The other side, in the same forms."
    },
    "clearance": {
      "default": null,
      "description": "Gaps below this are saved with the decision, in mm: 0 to 1 000 000 (default: the last saved\ncheck's, else 0).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "reason": {
      "default": null,
      "description": "Why, such as \"press fit\". Needed to accept a pair; left out, a pair decided the same way\nbefore keeps its reason.",
      "maxLength": 500,
      "type": [
        "string",
        "null"
      ]
    },
    "state": {
      "$ref": "#/$defs/ClashDecisionState"
    }
  },
  "required": [
    "a",
    "b",
    "state"
  ],
  "title": "ClashReviewSetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.clash\_review.set\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many decisions the design saves now, the intended contacts among them. | minimum: ` 0 `; format: ` "uint" ` |
| ` decision ` | [` ClashDecisionInfo `](#output-json-schema-type-clashdecisioninfo) | Yes | The decision as saved. |  |
| ` findings ` | ` integer ` | Yes | How many overlaps and gaps the two sides have now. | minimum: ` 0 `; format: ` "uint" ` |
| ` replaced ` | ` boolean ` | Yes | Whether the pair had a decision before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` removed ` | ` boolean ` | No | Whether the decision was taken out: a pair whose part is gone, set to open. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ClashDecisionInfo

` object `

A saved decision.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` ContactSideInfo `](#output-json-schema-type-contactsideinfo) | Yes |  |  |
| ` b ` | [` ContactSideInfo `](#output-json-schema-type-contactsideinfo) | Yes |  |  |
| ` state ` | [` ClashDecisionState `](#output-json-schema-type-clashdecisionstate) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type ClashDecisionState

` "accepted" ` \| ` "to_fix" ` \| ` "open" `

What a person decided about a pair.

- ` oneOf 1 ` — ` "accepted" `: They are meant to meet. The same as an intended contact (\`assembly.intended\_contact.add\`).
- ` oneOf 2 ` — ` "to_fix" `: A clash to be fixed.
- ` oneOf 3 ` — ` "open" `: Not settled yet.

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


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ClashDecisionInfo": {
      "description": "A saved decision.",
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
          "type": [
            "string",
            "null"
          ]
        },
        "state": {
          "$ref": "#/$defs/ClashDecisionState"
        }
      },
      "required": [
        "a",
        "b",
        "state"
      ],
      "type": "object"
    },
    "ClashDecisionState": {
      "description": "What a person decided about a pair.",
      "oneOf": [
        {
          "const": "accepted",
          "description": "They are meant to meet. The same as an intended contact (`assembly.intended_contact.add`).",
          "type": "string"
        },
        {
          "const": "to_fix",
          "description": "A clash to be fixed.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "Not settled yet.",
          "type": "string"
        }
      ]
    },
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.clash_review.set` returns.",
  "properties": {
    "count": {
      "description": "How many decisions the design saves now, the intended contacts among them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "decision": {
      "$ref": "#/$defs/ClashDecisionInfo",
      "description": "The decision as saved."
    },
    "findings": {
      "description": "How many overlaps and gaps the two sides have now.",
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
      "description": "Whether the decision was taken out: a pair whose part is gone, set to open.",
      "type": "boolean"
    },
    "replaced": {
      "description": "Whether the pair had a decision before.",
      "type": "boolean"
    }
  },
  "required": [
    "decision",
    "replaced",
    "findings",
    "count"
  ],
  "title": "ClashReviewSet",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: a body's name, or an occurrence's id or name (every body under it); state: "accepted" (meant to meet: the pair becomes an intended contact, as assembly.intended_contact.add saves it) | "to_fix" | "open" (not settled); reason?: why (at most 500 characters; needed to accept a pair; left out, a pair decided the same way before keeps its reason); clearance?: mm (gaps below this are saved with the decision; default the last saved check's, else 0) → decision {a, b: {body? | occurrence?, name, found}, state, reason?}, replaced (the pair had a decision before), removed? (a pair whose part is gone can only be set to open, which takes its decision out), findings (how many overlaps and gaps the two sides have now), count. The overlap or gap the pair has now is saved with the decision: inspect.clearance with review: true says "changed" once it is another one, until the pair is decided again. A decision for two bodies counts over one for an occurrence they are in. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.clash_review.set",
  "label": "Decide on Clash",
  "panel": "",
  "params": "a, b: a body's name, or an occurrence's id or name (every body under it); state: \"accepted\" (meant to meet: the pair becomes an intended contact, as assembly.intended_contact.add saves it) | \"to_fix\" | \"open\" (not settled); reason?: why (at most 500 characters; needed to accept a pair; left out, a pair decided the same way before keeps its reason); clearance?: mm (gaps below this are saved with the decision; default the last saved check's, else 0) → decision {a, b: {body? | occurrence?, name, found}, state, reason?}, replaced (the pair had a decision before), removed? (a pair whose part is gone can only be set to open, which takes its decision out), findings (how many overlaps and gaps the two sides have now), count. The overlap or gap the pair has now is saved with the decision: inspect.clearance with review: true says \"changed\" once it is another one, until the pair is decided again. A decision for two bodies counts over one for an occurrence they are in. One undo step",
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
| 0.76.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
