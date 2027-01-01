{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "assembly.clash_review.save_check",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/assembly.clash_review.save_check.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/assembly.clash_review.save_check.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/assembly.clash_review.save_check.json)

## Input JSON Schema

Check the whole design and save what it finds as the check to compare later ones with. A decided pair keeps the values it was decided on, so a changed one stays changed until it is decided again; a finding that could not be checked is kept as it was. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` number \| null ` | No | Pairs closer than this are findings, in mm: 0 to 1 000 000. As every setting here, it is the last saved check's when left out, else the default of \`inspect.clearance\` (0). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` envelopes ` | ` boolean \| null ` | No | True checks each component envelope instead of the bodies inside it (false). | default: ` null ` |
| ` ignore_thread_engagement ` | ` boolean \| null ` | No | True leaves out a threaded part in a tapped hole of its own thread (false). | default: ` null ` |
| ` min_volume ` | ` number \| null ` | No | Smaller overlaps count as contact, in mm³ (0.01). | default: ` null `; minimum: ` 0 `; maximum: ` 1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` skip_within ` | ` enum ` | No | Pairs not to check: of bodies of one occurrence (\`occurrence\`), or inside one placed component, its subcomponents included (\`component\`). null checks every pair. | enum: ` ["occurrence", "component", null] ` |
| ` tolerance ` | ` number \| null ` | No | A gap below this is contact, in mm: 0 to 1 (1e-6). | default: ` null `; minimum: ` 0 `; maximum: ` 1.0 `; exclusiveMaximum: ` 1000000000.0 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check the whole design and save what it finds as the check to compare later ones with. A\ndecided pair keeps the values it was decided on, so a changed one stays changed until it is\ndecided again; a finding that could not be checked is kept as it was. One undo step.",
  "properties": {
    "clearance": {
      "default": null,
      "description": "Pairs closer than this are findings, in mm: 0 to 1 000 000. As every setting here, it is\nthe last saved check's when left out, else the default of `inspect.clearance` (0).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "envelopes": {
      "default": null,
      "description": "True checks each component envelope instead of the bodies inside it (false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ignore_thread_engagement": {
      "default": null,
      "description": "True leaves out a threaded part in a tapped hole of its own thread (false).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "min_volume": {
      "default": null,
      "description": "Smaller overlaps count as contact, in mm³ (0.01).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1000000000.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "skip_within": {
      "description": "Pairs not to check: of bodies of one occurrence (`occurrence`), or inside one placed component, its subcomponents included (`component`). null checks every pair.",
      "enum": [
        "occurrence",
        "component",
        null
      ]
    },
    "tolerance": {
      "default": null,
      "description": "A gap below this is contact, in mm: 0 to 1 (1e-6).",
      "exclusiveMaximum": 1000000000.0,
      "maximum": 1.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "ClashReviewSaveCheckParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`assembly.clash\_review.save\_check\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` check ` | [` SavedCheck `](#output-json-schema-type-savedcheck) | Yes | The check as saved. |  |
| ` counts ` | [` ReviewCounts `](#output-json-schema-type-reviewcounts) | Yes | How the design compared with the check saved before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ReviewCounts

` object `

How many pairs are in each state.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` accepted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` changed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` fixed ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` new ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` not_checked ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` open ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` to_fix ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "ReviewCounts": {
      "description": "How many pairs are in each state.",
      "properties": {
        "accepted": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "changed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fixed": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "new": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "not_checked": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "open": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "to_fix": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "new",
        "changed",
        "open",
        "to_fix",
        "accepted",
        "fixed",
        "not_checked"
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
  "description": "What `assembly.clash_review.save_check` returns.",
  "properties": {
    "check": {
      "$ref": "#/$defs/SavedCheck",
      "description": "The check as saved."
    },
    "counts": {
      "$ref": "#/$defs/ReviewCounts",
      "description": "How the design compared with the check saved before."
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
    "check",
    "counts"
  ],
  "title": "ClashReviewSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
clearance?, min_volume?, tolerance?, skip_within?, envelopes?, ignore_thread_engagement?: as inspect.clearance takes them (default: the last saved check's, else inspect.clearance's) → check {clearance, min_volume, tolerance, skip_within?, envelopes?, ignore_thread_engagement?, configuration?, findings: how many are saved}, counts {new, changed, open, to_fix, accepted, fixed, not_checked} (how the design compared with the check saved before). Checks every solid body and saves the overlaps and gaps found, at most 10000, as what later checks are compared with. A decided pair keeps the values it was decided on, so a changed one stays changed until it is decided again; a finding that could not be checked is kept as it was; a fixed one is taken out, its decision stays. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "assembly.clash_review.save_check",
  "label": "Save Clash Check",
  "panel": "",
  "params": "clearance?, min_volume?, tolerance?, skip_within?, envelopes?, ignore_thread_engagement?: as inspect.clearance takes them (default: the last saved check's, else inspect.clearance's) → check {clearance, min_volume, tolerance, skip_within?, envelopes?, ignore_thread_engagement?, configuration?, findings: how many are saved}, counts {new, changed, open, to_fix, accepted, fixed, not_checked} (how the design compared with the check saved before). Checks every solid body and saves the overlaps and gaps found, at most 10000, as what later checks are compared with. A decided pair keeps the values it was decided on, so a changed one stays changed until it is decided again; a finding that could not be checked is kept as it was; a fixed one is taken out, its decision stays. One undo step",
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
