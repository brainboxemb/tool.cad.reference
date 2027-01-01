{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.clash_review.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.clash_review.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.clash_review.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.clash_review.list.json)

## Input JSON Schema

No parameters: \`assembly.clash\_review.list\` lists every decision.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "No parameters: `assembly.clash_review.list` lists every decision.",
  "title": "ClashReviewListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.clash\_review.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` decisions ` | ` array ` of ([` ClashDecisionInfo `](#output-json-schema-type-clashdecisioninfo)) | Yes | Every decision: the intended contacts as accepted ones, then those to fix and open, each in the order saved. |  |
| ` check ` | [` SavedCheck `](#output-json-schema-type-savedcheck) \| ` null ` | No | The last saved check. Absent when there is none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` check `

- ` anyOf 1 ` — [` SavedCheck `](#output-json-schema-type-savedcheck)
- ` anyOf 2 ` — ` null `

### Structure: ` decisions `

- ` Array item ` — [` ClashDecisionInfo `](#output-json-schema-type-clashdecisioninfo)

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


#### Output JSON Schema type SavedCheck

` object `

The saved check: its settings, as \`inspect.clearance\` takes them, and how much it found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` findings ` | ` integer ` | Yes | How many findings are saved to compare with. | minimum: ` 0 `; format: ` "uint" ` |
| ` min_volume ` | ` number ` | Yes |  | format: ` "double" ` |
| ` tolerance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` configuration ` | ` string \| null ` | No | The configuration that was active. Absent for none. |  |
| ` envelopes ` | ` boolean ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` ignore_thread_engagement ` | ` boolean ` | No |  |  |
| ` skip_within ` | ` string \| null ` | No |  |  |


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
    },
    "SavedCheck": {
      "description": "The saved check: its settings, as `inspect.clearance` takes them, and how much it found.",
      "properties": {
        "clearance": {
          "format": "double",
          "type": "number"
        },
        "configuration": {
          "description": "The configuration that was active. Absent for none.",
          "type": [
            "string",
            "null"
          ]
        },
        "envelopes": {
          "type": "boolean"
        },
        "findings": {
          "description": "How many findings are saved to compare with.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ignore_thread_engagement": {
          "type": "boolean"
        },
        "min_volume": {
          "format": "double",
          "type": "number"
        },
        "skip_within": {
          "type": [
            "string",
            "null"
          ]
        },
        "tolerance": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "clearance",
        "min_volume",
        "tolerance",
        "findings"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `assembly.clash_review.list` returns.",
  "properties": {
    "check": {
      "anyOf": [
        {
          "$ref": "#/$defs/SavedCheck"
        },
        {
          "type": "null"
        }
      ],
      "description": "The last saved check. Absent when there is none."
    },
    "decisions": {
      "description": "Every decision: the intended contacts as accepted ones, then those to fix and open, each in\nthe order saved.",
      "items": {
        "$ref": "#/$defs/ClashDecisionInfo"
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
    "decisions"
  ],
  "title": "ClashReviewList",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ decisions: [{a, b: {body? | occurrence?, name, found}, state: accepted | to_fix | open, reason?}] (the intended contacts as accepted ones, then the others, in the order saved; a side the design no longer has is found: false and matches nothing), check? {clearance, min_volume, tolerance, …, findings} (the last saved check)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "assembly.clash_review.list",
  "label": "List Clash Decisions",
  "panel": "",
  "params": "→ decisions: [{a, b: {body? | occurrence?, name, found}, state: accepted | to_fix | open, reason?}] (the intended contacts as accepted ones, then the others, in the order saved; a side the design no longer has is found: false and matches nothing), check? {clearance, min_volume, tolerance, …, findings} (the last saved check)",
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
