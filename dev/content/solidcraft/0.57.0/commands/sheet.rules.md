{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sheet.rules",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sheet.rules.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sheet.rules.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sheet.rules.json)

## Input JSON Schema

List the design's sheet metal rules (the built-in steel rule if none are saved).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the design's sheet metal rules (the built-in steel rule if none are saved).",
  "title": "RulesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The rule list and effective active name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string ` | Yes |  |  |
| ` rules ` | ` array ` of ([` ListedRule `](#output-json-schema-type-listedrule)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rules `

- ` Array item ` — [` ListedRule `](#output-json-schema-type-listedrule)

### Referenced types

#### Output JSON Schema type ListedRule

` object `

A rule and its evaluated values, or null values if its expressions no longer evaluate.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` rule ` | [` RuleReply `](#output-json-schema-type-rulereply) | Yes |  |  |
| ` values ` | [` RuleValuesReply `](#output-json-schema-type-rulevaluesreply) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RuleReply

` object `

A saved rule's expressions, including the default bend-angle display and unfold method which the saved design omits. These are expressions, not evaluated values.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_display ` | ` string ` | Yes |  |  |
| ` bend_radius ` | ` string ` | Yes |  |  |
| ` bend_relief_shape ` | ` string ` | Yes |  |  |
| ` corner_relief ` | ` string ` | Yes |  |  |
| ` corner_relief_shape ` | ` string ` | Yes |  |  |
| ` gap ` | ` string ` | Yes |  |  |
| ` hem_gap ` | ` string ` | Yes |  |  |
| ` k_factor ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` relief_depth ` | ` string ` | Yes |  |  |
| ` relief_width ` | ` string ` | Yes |  |  |
| ` thickness ` | ` string ` | Yes |  |  |
| ` unfold_method ` | ` string ` | Yes |  |  |
| ` unfold_value ` | ` string ` | Yes | Empty unless the rule has a 90° bend deduction or allowance. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` material ` | ` string ` | No | The material the rule is for; left out when none is set. |  |


#### Output JSON Schema type RuleValuesReply

` object `

Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices. A rule that unfolds by bend deduction or allowance gives the K-factor its 90° value works out to.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_display ` | ` string ` | Yes |  |  |
| ` bend_radius ` | ` number ` | Yes |  | format: ` "double" ` |
| ` bend_relief_shape ` | ` string ` | Yes |  |  |
| ` corner_relief ` | ` number ` | Yes |  | format: ` "double" ` |
| ` corner_relief_shape ` | ` string ` | Yes |  |  |
| ` gap ` | ` number ` | Yes |  | format: ` "double" ` |
| ` hem_gap ` | ` number ` | Yes |  | format: ` "double" ` |
| ` k_factor ` | ` number ` | Yes |  | format: ` "double" ` |
| ` relief_depth ` | ` number ` | Yes |  | format: ` "double" ` |
| ` relief_width ` | ` number ` | Yes |  | format: ` "double" ` |
| ` thickness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ListedRule": {
      "description": "A rule and its evaluated values, or null values if its expressions no longer evaluate.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "rule": {
          "$ref": "#/$defs/RuleReply"
        },
        "values": {
          "anyOf": [
            {
              "$ref": "#/$defs/RuleValuesReply"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "rule",
        "values"
      ],
      "type": "object"
    },
    "RuleReply": {
      "description": "A saved rule's expressions, including the default bend-angle display and unfold method which\nthe saved design omits. These are expressions, not evaluated values.",
      "properties": {
        "angle_display": {
          "type": "string"
        },
        "bend_radius": {
          "type": "string"
        },
        "bend_relief_shape": {
          "type": "string"
        },
        "corner_relief": {
          "type": "string"
        },
        "corner_relief_shape": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "type": "string"
        },
        "hem_gap": {
          "type": "string"
        },
        "k_factor": {
          "type": "string"
        },
        "material": {
          "description": "The material the rule is for; left out when none is set.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "relief_depth": {
          "type": "string"
        },
        "relief_width": {
          "type": "string"
        },
        "thickness": {
          "type": "string"
        },
        "unfold_method": {
          "type": "string"
        },
        "unfold_value": {
          "description": "Empty unless the rule has a 90° bend deduction or allowance.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "thickness",
        "k_factor",
        "bend_radius",
        "relief_width",
        "relief_depth",
        "corner_relief",
        "corner_relief_shape",
        "bend_relief_shape",
        "hem_gap",
        "gap",
        "angle_display",
        "unfold_method",
        "unfold_value"
      ],
      "type": "object"
    },
    "RuleValuesReply": {
      "description": "Evaluated rule values: lengths in millimetres, dimensionless K-factor and canonical choices.\nA rule that unfolds by bend deduction or allowance gives the K-factor its 90° value works out to.",
      "properties": {
        "angle_display": {
          "type": "string"
        },
        "bend_radius": {
          "format": "double",
          "type": "number"
        },
        "bend_relief_shape": {
          "type": "string"
        },
        "corner_relief": {
          "format": "double",
          "type": "number"
        },
        "corner_relief_shape": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "format": "double",
          "type": "number"
        },
        "hem_gap": {
          "format": "double",
          "type": "number"
        },
        "k_factor": {
          "format": "double",
          "type": "number"
        },
        "relief_depth": {
          "format": "double",
          "type": "number"
        },
        "relief_width": {
          "format": "double",
          "type": "number"
        },
        "thickness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "thickness",
        "k_factor",
        "bend_radius",
        "relief_width",
        "relief_depth",
        "corner_relief",
        "corner_relief_shape",
        "bend_relief_shape",
        "hem_gap",
        "gap",
        "angle_display"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The rule list and effective active name.",
  "properties": {
    "active": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rules": {
      "items": {
        "$ref": "#/$defs/ListedRule"
      },
      "type": "array"
    }
  },
  "required": [
    "rules",
    "active"
  ],
  "title": "RulesResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ rules with their expressions and values, and the active one
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sheet_rules",
  "id": "sheet.rules",
  "label": "List Sheet Metal Rules",
  "panel": "",
  "params": "→ rules with their expressions and values, and the active one",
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
| [0.61.0](../../0.61.0/commands/sheet.rules.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sheet.rules.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sheet.rules.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sheet.rules.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sheet.rules.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/sheet.rules.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/sheet.rules.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sheet.rules.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sheet.rules.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/sheet.rules.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sheet.rules.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
