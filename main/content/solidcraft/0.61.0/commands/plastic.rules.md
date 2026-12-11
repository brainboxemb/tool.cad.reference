{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plastic",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "plastic.rules",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/plastic.rules.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/plastic.rules.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/plastic.rules.json)

## Input JSON Schema

List the plastic rules (the library's and the design's), the active rule and the rules assigned to bodies. No parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the plastic rules (the library's and the design's), the active rule and the rules\nassigned to bodies. No parameters.",
  "title": "RulesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`plastic.rules\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active rule, if any. |  |
| ` assigned ` | ` object ` | Yes | Each body with a rule of its own: body name to rule name. |  |
| ` rules ` | ` array ` of ([` RuleInfo `](#output-json-schema-type-ruleinfo)) | Yes | The library's rules, as this design has edited them, then the design's own. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rules `

- ` Array item ` — [` RuleInfo `](#output-json-schema-type-ruleinfo)

### Referenced types

#### Output JSON Schema type RuleExpressions

` object `

A rule's values as written: numbers or expressions, as text.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` string ` | Yes |  |  |
| ` draft ` | ` string ` | Yes |  |  |
| ` knife_edge ` | ` string ` | Yes |  |  |
| ` max_thickness ` | ` string ` | Yes |  |  |
| ` min_draft ` | ` string ` | Yes |  |  |
| ` min_thickness ` | ` string ` | Yes |  |  |
| ` nominal_radius ` | ` string ` | Yes |  |  |
| ` reveal_height ` | ` string ` | Yes |  |  |
| ` thickness ` | ` string ` | Yes |  |  |
| ` thickness_variation ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuleInfo

` object `

A plastic rule, as the rule commands give it back.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expressions ` | [` RuleExpressions `](#output-json-schema-type-ruleexpressions) | Yes |  |  |
| ` library ` | ` boolean ` | Yes | Whether the rule is one of the library's (edited in this design, or not). |  |
| ` material ` | ` string ` | Yes | The material the rule is for, as a note; may be empty. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` values ` | [` RuleValuesOrError `](#output-json-schema-type-rulevaluesorerror) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuleValues

` object `

A rule's values, evaluated: lengths in mm, angles in degrees.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` number ` | Yes |  | format: ` "double" ` |
| ` draft_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` knife_edge ` | ` number ` | Yes |  | format: ` "double" ` |
| ` max_thickness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` min_draft_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` min_thickness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` nominal_radius ` | ` number ` | Yes |  | format: ` "double" ` |
| ` reveal_height ` | ` number ` | Yes |  | format: ` "double" ` |
| ` thickness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` thickness_variation ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuleValuesOrError

[` RuleValues `](#output-json-schema-type-rulevalues) \| ` object `

A rule's evaluated values, or why they don't evaluate (an expression naming a parameter the design no longer has, say).

- ` anyOf 1 ` — [` RuleValues `](#output-json-schema-type-rulevalues)
- ` anyOf 2 ` — ` object `
    - ` error ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "RuleExpressions": {
      "description": "A rule's values as written: numbers or expressions, as text.",
      "properties": {
        "clearance": {
          "type": "string"
        },
        "draft": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "knife_edge": {
          "type": "string"
        },
        "max_thickness": {
          "type": "string"
        },
        "min_draft": {
          "type": "string"
        },
        "min_thickness": {
          "type": "string"
        },
        "nominal_radius": {
          "type": "string"
        },
        "reveal_height": {
          "type": "string"
        },
        "thickness": {
          "type": "string"
        },
        "thickness_variation": {
          "type": "string"
        }
      },
      "required": [
        "thickness",
        "nominal_radius",
        "clearance",
        "knife_edge",
        "reveal_height",
        "thickness_variation",
        "draft",
        "max_thickness",
        "min_thickness",
        "min_draft"
      ],
      "type": "object"
    },
    "RuleInfo": {
      "description": "A plastic rule, as the rule commands give it back.",
      "properties": {
        "expressions": {
          "$ref": "#/$defs/RuleExpressions"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "library": {
          "description": "Whether the rule is one of the library's (edited in this design, or not).",
          "type": "boolean"
        },
        "material": {
          "description": "The material the rule is for, as a note; may be empty.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "values": {
          "$ref": "#/$defs/RuleValuesOrError"
        }
      },
      "required": [
        "name",
        "material",
        "library",
        "expressions",
        "values"
      ],
      "type": "object"
    },
    "RuleValues": {
      "description": "A rule's values, evaluated: lengths in mm, angles in degrees.",
      "properties": {
        "clearance": {
          "format": "double",
          "type": "number"
        },
        "draft_deg": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "knife_edge": {
          "format": "double",
          "type": "number"
        },
        "max_thickness": {
          "format": "double",
          "type": "number"
        },
        "min_draft_deg": {
          "format": "double",
          "type": "number"
        },
        "min_thickness": {
          "format": "double",
          "type": "number"
        },
        "nominal_radius": {
          "format": "double",
          "type": "number"
        },
        "reveal_height": {
          "format": "double",
          "type": "number"
        },
        "thickness": {
          "format": "double",
          "type": "number"
        },
        "thickness_variation": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "thickness",
        "nominal_radius",
        "clearance",
        "knife_edge",
        "reveal_height",
        "thickness_variation",
        "draft_deg",
        "max_thickness",
        "min_thickness",
        "min_draft_deg"
      ],
      "type": "object"
    },
    "RuleValuesOrError": {
      "anyOf": [
        {
          "$ref": "#/$defs/RuleValues"
        },
        {
          "properties": {
            "error": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "error"
          ],
          "type": "object"
        }
      ],
      "description": "A rule's evaluated values, or why they don't evaluate (an expression naming a parameter the\ndesign no longer has, say)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `plastic.rules` returns.",
  "properties": {
    "active": {
      "description": "The active rule, if any.",
      "type": [
        "string",
        "null"
      ]
    },
    "assigned": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Each body with a rule of its own: body name to rule name.",
      "type": "object"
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
    "rules": {
      "description": "The library's rules, as this design has edited them, then the design's own.",
      "items": {
        "$ref": "#/$defs/RuleInfo"
      },
      "type": "array"
    }
  },
  "required": [
    "rules",
    "active",
    "assigned"
  ],
  "title": "RulesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ rules with their expressions and values, the active rule and the rules assigned to bodies
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plastic_rule",
  "id": "plastic.rules",
  "label": "List Plastic Rules",
  "panel": "",
  "params": "→ rules with their expressions and values, the active rule and the rules assigned to bodies",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plastic.rules.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plastic.rules.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plastic.rules.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/plastic.rules.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plastic.rules.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
