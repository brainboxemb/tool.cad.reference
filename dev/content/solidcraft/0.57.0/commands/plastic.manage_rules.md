{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plastic",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "plastic.manage_rules",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/plastic.manage_rules.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/plastic.manage_rules.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/plastic.manage_rules.json)

## Input JSON Schema

Make or edit a plastic rule, make it the active rule (the one for bodies without a rule of their own), or delete it. A new rule starts from \`from\`; an existing one keeps the values not given. Each value is a number or an expression, and may use the design's parameters; in a rule's other values, \`Thickness\` is that rule's thickness.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The rule, by name: a library rule (to edit it in this design) or a new one. Trimmed, 1 to 128 bytes. | minLength: ` 1 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` active ` | ` boolean \| null ` | No | True makes this the active rule; false stops it being the active rule. |  |
| ` clearance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The clearance between mating parts: a groove's gap when it gives none. |  |
| ` delete ` | ` boolean \| null ` | No | True deletes the rule from the design (a library rule goes back to the library's values). Default: false. |  |
| ` draft ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The draft of plastic features when they give none. |  |
| ` from ` | ` string \| null ` | No | For a new rule: the rule it starts from. Default: "ABS (1.5mm)". |  |
| ` knife_edge ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No |  |  |
| ` material ` | ` string \| null ` | No | The material the rule is for, as a note (at most 128 characters are kept). |  |
| ` max_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thickest wall allowed. |  |
| ` min_draft ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The least draft allowed. |  |
| ` min_thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The thinnest wall allowed. |  |
| ` nominal_radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The nominal radius of rounds. |  |
| ` reveal_height ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No |  |  |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The nominal wall thickness. |  |
| ` thickness_variation ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How much a wall's thickness may vary. |  |


### Structure: ` clearance `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` draft `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` knife_edge `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` max_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` min_draft `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` min_thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` nominal_radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` reveal_height `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` thickness_variation `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make or edit a plastic rule, make it the active rule (the one for bodies without a rule of\ntheir own), or delete it. A new rule starts from `from`; an existing one keeps the values not\ngiven. Each value is a number or an expression, and may use the design's parameters; in a\nrule's other values, `Thickness` is that rule's thickness.",
  "properties": {
    "active": {
      "description": "True makes this the active rule; false stops it being the active rule.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The clearance between mating parts: a groove's gap when it gives none."
    },
    "delete": {
      "description": "True deletes the rule from the design (a library rule goes back to the library's\nvalues). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "draft": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The draft of plastic features when they give none."
    },
    "from": {
      "description": "For a new rule: the rule it starts from. Default: \"ABS (1.5mm)\".",
      "type": [
        "string",
        "null"
      ]
    },
    "knife_edge": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ]
    },
    "material": {
      "description": "The material the rule is for, as a note (at most 128 characters are kept).",
      "type": [
        "string",
        "null"
      ]
    },
    "max_thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thickest wall allowed."
    },
    "min_draft": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The least draft allowed."
    },
    "min_thickness": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The thinnest wall allowed."
    },
    "name": {
      "description": "The rule, by name: a library rule (to edit it in this design) or a new one. Trimmed,\n1 to 128 bytes.",
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "nominal_radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The nominal radius of rounds."
    },
    "reveal_height": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ]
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
      "description": "The nominal wall thickness."
    },
    "thickness_variation": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How much a wall's thickness may vary."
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

What \`plastic.manage\_rules\` returns: the rule made or edited, with the active rule, or the rule deleted.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active rule, if any. |  |
| ` rule ` | [` RuleInfo `](#output-json-schema-type-ruleinfo) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 2

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |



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
  "anyOf": [
    {
      "properties": {
        "active": {
          "description": "The active rule, if any.",
          "type": [
            "string",
            "null"
          ]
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
        "rule": {
          "$ref": "#/$defs/RuleInfo"
        }
      },
      "required": [
        "rule",
        "active"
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
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
  "description": "What `plastic.manage_rules` returns: the rule made or edited, with the active rule, or the\nrule deleted.",
  "title": "ManageRulesResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name (library or new rule; a new one starts from `from`, default ABS (1.5mm)); from?; material?; thickness?, nominal_radius?, clearance?, knife_edge?, reveal_height?, thickness_variation?, draft?, max_thickness?, min_thickness?, min_draft? (expressions; `Thickness` is the rule's); active?: bool (rule for bodies without one); delete?: bool (a design rule; a library rule goes back to the library values)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plastic_rule",
  "id": "plastic.manage_rules",
  "label": "Manage Plastic Rules",
  "panel": "SETUP",
  "params": "name (library or new rule; a new one starts from `from`, default ABS (1.5mm)); from?; material?; thickness?, nominal_radius?, clearance?, knife_edge?, reveal_height?, thickness_variation?, draft?, max_thickness?, min_thickness?, min_draft? (expressions; `Thickness` is the rule's); active?: bool (rule for bodies without one); delete?: bool (a design rule; a library rule goes back to the library values)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "PLASTIC"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plastic.manage_rules.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/plastic.manage_rules.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plastic.manage_rules.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
