{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet.manage_rules",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sheet.manage_rules.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sheet.manage_rules.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sheet.manage_rules.json)

## Input JSON Schema

Create or edit a sheet metal rule, activate it, or delete it. Expressions may use design parameters; \`Thickness\` inside a rule's other expressions is that rule's thickness. The handler evaluates dimensions and ranges against the design after checking the contract.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | [` SheetRuleName `](#input-json-schema-type-sheetrulename) | Yes | The rule's name (trimmed, nonempty, at most 128 bytes). A new rule inherits the active rule's fields; an existing rule keeps fields not given here. |  |
| ` active ` | ` boolean \| null ` | No | Make this the active rule. Default: true if there is no saved active rule, otherwise false. False leaves the active choice unchanged; ignored when deleting. |  |
| ` angle_display ` | [` SheetAngleDisplay `](#input-json-schema-type-sheetangledisplay) \| ` null ` | No | How DXF bend notes show angles: bend or included, ignoring case and surrounding blanks. Ignored when deleting. |  |
| ` bend_method ` | ` string \| null ` | No | With \`gauge\`, the bend method the K-factor estimate is for: air (default), bottoming or coining. Ignored otherwise. |  |
| ` bend_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Inner bend radius, nonnegative. Ignored when deleting. |  |
| ` bend_relief_shape ` | [` BendReliefShape `](#input-json-schema-type-bendreliefshape) \| ` null ` | No | Bend relief shape: rectangular (default), obround or tear. Ignored when deleting. |  |
| ` corner_relief ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Corner relief size across. Ignored when deleting. |  |
| ` corner_relief_shape ` | [` ReliefShape `](#input-json-schema-type-reliefshape) \| ` null ` | No | Corner relief shape. Ignored when deleting. |  |
| ` delete ` | ` boolean \| null ` | No | Delete the named saved rule instead of editing it. Default: false. Deleting the active rule clears that choice; listing then uses the first remaining rule, else built-in steel. |  |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Gap between meeting flanges. Ignored when deleting. |  |
| ` gauge ` | ` string \| null ` | No | A gauge or metric thickness of \`material\` in the standard library (\`16\`, \`16 ga\`, \`1.5 mm\`): the rule takes its thickness and keeps its own bend radius; its K-factor is the bend model's estimate, unless \`k\_factor\` is given. Needs \`material\`. Ignored when deleting. |  |
| ` hem_gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Inner radius of flat hems. Ignored when deleting. |  |
| ` k_factor ` | [` NumberExpr `](#input-json-schema-type-numberexpr) \| ` null ` | No | Neutral-axis fraction, from 0 to 1. Ignored when deleting. |  |
| ` material ` | ` string \| null ` | No | The material the rule is for: a label of at most 128 characters on one line, saved with the rule; empty clears it. With \`gauge\`, a material of the standard library (\`sheet.rule\_library\`). Ignored when deleting. |  |
| ` relief_depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Bend relief depth. Ignored when deleting. |  |
| ` relief_width ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Bend relief width. Ignored when deleting. |  |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Thickness, more than 0 and less than 10000 mm. Ignored when deleting. |  |
| ` unfold_method ` | [` SheetUnfoldMethod `](#input-json-schema-type-sheetunfoldmethod) \| ` null ` | No | Where the bends' K-factor comes from: k\_factor (the rule's \`k\_factor\`), or deduction or allowance (worked out from \`unfold\_value\`), ignoring case and surrounding blanks. Ignored when deleting. |  |
| ` unfold_value ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The 90° bend deduction or allowance a press brake chart gives for the rule's thickness and bend radius; read only when \`unfold\_method\` is deduction or allowance. Ignored when deleting. |  |


### Structure: ` angle_display `

- ` anyOf 1 ` — [` SheetAngleDisplay `](#input-json-schema-type-sheetangledisplay)
- ` anyOf 2 ` — ` null `

### Structure: ` bend_radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` bend_relief_shape `

- ` anyOf 1 ` — [` BendReliefShape `](#input-json-schema-type-bendreliefshape)
- ` anyOf 2 ` — ` null `

### Structure: ` corner_relief `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` corner_relief_shape `

- ` anyOf 1 ` — [` ReliefShape `](#input-json-schema-type-reliefshape)
- ` anyOf 2 ` — ` null `

### Structure: ` gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` hem_gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` k_factor `

- ` anyOf 1 ` — [` NumberExpr `](#input-json-schema-type-numberexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` relief_depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` relief_width `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` unfold_method `

- ` anyOf 1 ` — [` SheetUnfoldMethod `](#input-json-schema-type-sheetunfoldmethod)
- ` anyOf 2 ` — ` null `

### Structure: ` unfold_value `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BendReliefShape

` string `

rectangular, obround or tear, in any case (blanks around it are ignored). pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]\|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]\|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NumberExpr

` number ` \| ` string `

A number with no unit, or an expression such as "k / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type ReliefShape

` string `

notch, round, rectangular or tear, in any case (blanks around it are ignored). pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Nn][Oo][Tt][Cc][Hh]\|[Rr][Oo][Uu][Nn][Dd]\|[Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]\|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type SheetAngleDisplay

` string `

bend or included, ignoring case and surrounding blanks. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Ee][Nn][Dd]\|[Ii][Nn][Cc][Ll][Uu][Dd][Ee][Dd])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type SheetRuleName

` string `

Trimmed, nonempty rule name, at most 128 bytes after trimming.


#### Input JSON Schema type SheetUnfoldMethod

` string `

k\_factor, deduction or allowance, ignoring case and surrounding blanks (also k-factor, k factor, kfactor, bend\_deduction and bend\_allowance).


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BendReliefShape": {
      "description": "rectangular, obround or tear, in any case (blanks around it are ignored).",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Oo][Bb][Rr][Oo][Uu][Nn][Dd]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "NumberExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A number with no unit, or an expression such as \"k / 2\"."
    },
    "ReliefShape": {
      "description": "notch, round, rectangular or tear, in any case (blanks around it are ignored).",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Nn][Oo][Tt][Cc][Hh]|[Rr][Oo][Uu][Nn][Dd]|[Rr][Ee][Cc][Tt][Aa][Nn][Gg][Uu][Ll][Aa][Rr]|[Tt][Ee][Aa][Rr])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "SheetAngleDisplay": {
      "description": "bend or included, ignoring case and surrounding blanks.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*([Bb][Ee][Nn][Dd]|[Ii][Nn][Cc][Ll][Uu][Dd][Ee][Dd])[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "SheetRuleName": {
      "description": "Trimmed, nonempty rule name, at most 128 bytes after trimming.",
      "type": "string"
    },
    "SheetUnfoldMethod": {
      "description": "k_factor, deduction or allowance, ignoring case and surrounding blanks (also k-factor, k factor, kfactor, bend_deduction and bend_allowance).",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Create or edit a sheet metal rule, activate it, or delete it. Expressions may use design\nparameters; `Thickness` inside a rule's other expressions is that rule's thickness.\nThe handler evaluates dimensions and ranges against the design after checking the contract.",
  "properties": {
    "active": {
      "description": "Make this the active rule. Default: true if there is no saved active rule, otherwise false.\nFalse leaves the active choice unchanged; ignored when deleting.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "angle_display": {
      "anyOf": [
        {
          "$ref": "#/$defs/SheetAngleDisplay"
        },
        {
          "type": "null"
        }
      ],
      "description": "How DXF bend notes show angles: bend or included, ignoring case and surrounding blanks.\nIgnored when deleting."
    },
    "bend_method": {
      "description": "With `gauge`, the bend method the K-factor estimate is for: air (default), bottoming or\ncoining. Ignored otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "bend_radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Inner bend radius, nonnegative. Ignored when deleting."
    },
    "bend_relief_shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/BendReliefShape"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bend relief shape: rectangular (default), obround or tear. Ignored when deleting."
    },
    "corner_relief": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Corner relief size across. Ignored when deleting."
    },
    "corner_relief_shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReliefShape"
        },
        {
          "type": "null"
        }
      ],
      "description": "Corner relief shape. Ignored when deleting."
    },
    "delete": {
      "description": "Delete the named saved rule instead of editing it. Default: false. Deleting the active\nrule clears that choice; listing then uses the first remaining rule, else built-in steel.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Gap between meeting flanges. Ignored when deleting."
    },
    "gauge": {
      "description": "A gauge or metric thickness of `material` in the standard library (`16`, `16 ga`,\n`1.5 mm`): the rule takes its\nthickness and keeps its own bend radius; its K-factor is the bend model's estimate, unless\n`k_factor` is given. Needs `material`. Ignored when deleting.",
      "type": [
        "string",
        "null"
      ]
    },
    "hem_gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Inner radius of flat hems. Ignored when deleting."
    },
    "k_factor": {
      "anyOf": [
        {
          "$ref": "#/$defs/NumberExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Neutral-axis fraction, from 0 to 1. Ignored when deleting."
    },
    "material": {
      "description": "The material the rule is for: a label of at most 128 characters on one line, saved with\nthe rule; empty clears it. With `gauge`, a material of the standard library\n(`sheet.rule_library`). Ignored when deleting.",
      "type": [
        "string",
        "null"
      ]
    },
    "name": {
      "$ref": "#/$defs/SheetRuleName",
      "description": "The rule's name (trimmed, nonempty, at most 128 bytes). A new rule inherits the active\nrule's fields; an existing rule keeps fields not given here."
    },
    "relief_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bend relief depth. Ignored when deleting."
    },
    "relief_width": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bend relief width. Ignored when deleting."
    },
    "thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Thickness, more than 0 and less than 10000 mm. Ignored when deleting."
    },
    "unfold_method": {
      "anyOf": [
        {
          "$ref": "#/$defs/SheetUnfoldMethod"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the bends' K-factor comes from: k_factor (the rule's `k_factor`), or deduction or\nallowance (worked out from `unfold_value`), ignoring case and surrounding blanks.\nIgnored when deleting."
    },
    "unfold_value": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The 90° bend deduction or allowance a press brake chart gives for the rule's thickness and\nbend radius; read only when `unfold_method` is deduction or allowance. Ignored when deleting."
    }
  },
  "required": [
    "name"
  ],
  "title": "ManageRulesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A successful rule edit or deletion, preserving the existing reply alternatives.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` errors ` | ` array ` of ([` RuleFeatureError `](#output-json-schema-type-rulefeatureerror)) | Yes |  |  |
| ` rule ` | [` RuleReply `](#output-json-schema-type-rulereply) | Yes |  |  |
| ` values ` | [` RuleValuesReply `](#output-json-schema-type-rulevaluesreply) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` notes ` | ` array ` of (` string `) | No | What a standard library pick estimated or found (#18304): a K-factor from the bend model, a radius under the material's published minimum. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### anyOf variant 2

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |



### Referenced types

#### Output JSON Schema type RuleFeatureError

` object `

A feature that failed to rebuild after a rule was edited.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` feature ` | ` string ` | Yes |  |  |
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
    "RuleFeatureError": {
      "description": "A feature that failed to rebuild after a rule was edited.",
      "properties": {
        "error": {
          "type": "string"
        },
        "feature": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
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
  "anyOf": [
    {
      "properties": {
        "errors": {
          "items": {
            "$ref": "#/$defs/RuleFeatureError"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "notes": {
          "description": "What a standard library pick estimated or found (#18304): a K-factor from the bend\nmodel, a radius under the material's published minimum.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "rule": {
          "$ref": "#/$defs/RuleReply"
        },
        "values": {
          "$ref": "#/$defs/RuleValuesReply"
        }
      },
      "required": [
        "rule",
        "values",
        "errors"
      ],
      "type": "object"
    },
    {
      "properties": {
        "deleted": {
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
        }
      },
      "required": [
        "deleted"
      ],
      "type": "object"
    }
  ],
  "description": "A successful rule edit or deletion, preserving the existing reply alternatives.",
  "title": "ManageRulesResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name (new or existing); thickness?, k_factor?, bend_radius?, relief_width?, relief_depth?, corner_relief?, hem_gap?, gap? (expressions; `Thickness` is the rule's; gap: between flanges that meet at a corner, whose ends are closed toward each other at any angle); corner_relief_shape?: notch|round|rectangular|tear (what is cut where two bends meet at a corner of the panel they stand on: round and rectangular a relief `corner_relief` across; tear none, each bend's end is cut straight from the corner to its flange's end; default notch); bend_relief_shape?: rectangular|obround|tear (the bend relief beside a bend's end where the base runs on: a slot relief_width wide and relief_depth past the bend line, default rectangular; obround rounds its inner end and needs relief_depth at least half relief_width; tear removes nothing and cuts the flat pattern along the bend's end); angle_display?: bend|included (how the DXF bend notes read the bend angles: the bend angle, default, or the included angle left between the bend's sides, 180° less it; the bend table gives both, and a flange's `angle` is always the bend angle); unfold_method?: k_factor|deduction|allowance (where the bends' K-factor comes from: k_factor, default, or worked out from unfold_value, a press brake chart's 90° bend deduction or allowance for this thickness and radius); unfold_value? (length expression); active?: bool; delete?: bool (refused while a sheet metal feature uses the rule); material?: text (the material the rule is for, a label saved with it); gauge?: with material, a gauge (16 ga) or metric thickness (1.5 mm) of the standard library (sheet.rule_library): the rule takes its thickness and keeps its own bend radius; its K-factor is the bend model's estimate at the rule's R/T for bend_method?: air|bottoming|coining (default air), said in notes, unless k_factor is given; notes also say when the radius is under the material's published minimum
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sheet_rules",
  "id": "sheet.manage_rules",
  "label": "Sheet Metal Rules",
  "panel": "MODIFY",
  "params": "name (new or existing); thickness?, k_factor?, bend_radius?, relief_width?, relief_depth?, corner_relief?, hem_gap?, gap? (expressions; `Thickness` is the rule's; gap: between flanges that meet at a corner, whose ends are closed toward each other at any angle); corner_relief_shape?: notch|round|rectangular|tear (what is cut where two bends meet at a corner of the panel they stand on: round and rectangular a relief `corner_relief` across; tear none, each bend's end is cut straight from the corner to its flange's end; default notch); bend_relief_shape?: rectangular|obround|tear (the bend relief beside a bend's end where the base runs on: a slot relief_width wide and relief_depth past the bend line, default rectangular; obround rounds its inner end and needs relief_depth at least half relief_width; tear removes nothing and cuts the flat pattern along the bend's end); angle_display?: bend|included (how the DXF bend notes read the bend angles: the bend angle, default, or the included angle left between the bend's sides, 180° less it; the bend table gives both, and a flange's `angle` is always the bend angle); unfold_method?: k_factor|deduction|allowance (where the bends' K-factor comes from: k_factor, default, or worked out from unfold_value, a press brake chart's 90° bend deduction or allowance for this thickness and radius); unfold_value? (length expression); active?: bool; delete?: bool (refused while a sheet metal feature uses the rule); material?: text (the material the rule is for, a label saved with it); gauge?: with material, a gauge (16 ga) or metric thickness (1.5 mm) of the standard library (sheet.rule_library): the rule takes its thickness and keeps its own bend radius; its K-factor is the bend model's estimate at the rule's R/T for bend_method?: air|bottoming|coining (default air), said in notes, unless k_factor is given; notes also say when the radius is under the material's published minimum",
  "ribbon": [
    {
      "group": "Rules",
      "in_menu": false,
      "label": "Sheet Rules",
      "tab": "Manage"
    },
    {
      "group": "Rules",
      "in_menu": false,
      "label": "Sheet Rules",
      "tab": "Sheet Metal"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SHEET METAL"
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | metadata changed | input: modified, output: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
