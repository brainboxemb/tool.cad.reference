{
  "referenceBackend": "solidcraft",
  "referenceCategory": "config",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "config.rule",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/config.rule.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/config.rule.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/config.rule.json)

## Input JSON Schema

Add, replace, delete or move the configuration table's rules, which drive parameters and suppressions from conditions, in the order they run. Give \`rule\`, \`rules\`, or \`id\` with \`delete\` or \`index\`. Every row is then checked against the rules; if one fails, nothing changes. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` delete ` | ` boolean \| null ` | No | With \`id\`: delete the rule. Default: false (move it to \`index\`). | default: ` null ` |
| ` id ` | ` string \| null ` | No | Without \`rule\` or \`rules\`: the rule to delete or move, by id. | default: ` null ` |
| ` index ` | ` integer ` | No | With \`id\` and without \`delete\`: where to move the rule, from 0 (it runs first); less than the number of rules. | minimum: ` 0 `; format: ` "uint64" ` |
| ` rule ` | ` object ` | No | A rule to add, or to replace the rule with its id. |  |
| ` rules ` | ` array ` of (` object `) | No | Without \`rule\`: rules to add or replace together, the rows then checked once with all of them in place (rules that only hold together can be added). At most 2048. | maxItems: ` 2048 ` |


### Structure: ` rule `

- ` condition ` — ` object ` (required in this object): When the rule applies, by \`type\`: \`always\`; \`all\` or \`any\` of \`conditions\` (1 to 64); \`not\` (\`condition\`); \`parameter\`, a parameter compared (\`operator\`) with an \`expression\`; or \`suppression\`, whether a feature (\`feature\`, by id) is suppressed (\`value\`). At most 64 conditions, 8 deep.
    - ` condition ` — ` object `
    - ` conditions ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 64 `
        - ` Array item ` — ` object `
    - ` expression ` — ` string `: An expression the parameter is compared with. minLength: ` 1 `; maxLength: ` 4096 `
    - ` feature ` — ` integer `: A feature, by id. minimum: ` 0 `
    - ` operator ` — ` enum `: enum: ` ["eq", "ne", "lt", "le", "gt", "ge"] `
    - ` parameter ` — ` string `: A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
    - ` type ` — ` enum ` (required in this object): enum: ` ["always", "all", "any", "not", "parameter", "suppression"] `
    - ` value ` — ` boolean `
- ` effect ` — ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object): What the rule does when its condition holds, by \`type\`: \`drive\_parameter\` sets a parameter to an \`expression\`; \`drive\_suppression\` suppresses a feature (\`value\` true) or not; \`parameter\_range\` keeps a parameter from \`minimum\` to \`maximum\`; \`allow\_parameter\_values\` allows only the values of \`expressions\` (1 to 128).
    - ` anyOf 1 ` — ` object `
        - ` expression ` — ` string ` (required in this object): The parameter's value. minLength: ` 1 `; maxLength: ` 4096 `
        - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["drive_parameter"] `
    - ` anyOf 2 ` — ` object `
        - ` feature ` — ` integer ` (required in this object): A feature, by id. minimum: ` 0 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["drive_suppression"] `
        - ` value ` — ` boolean ` (required in this object)
    - ` anyOf 3 ` — ` object `
        - ` maximum ` — ` string ` (required in this object): The highest value. minLength: ` 1 `; maxLength: ` 4096 `
        - ` minimum ` — ` string ` (required in this object): The lowest value. minLength: ` 1 `; maxLength: ` 4096 `
        - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["parameter_range"] `
    - ` anyOf 4 ` — ` object `
        - ` expressions ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
            - ` Array item ` — ` string `: An allowed value. minLength: ` 1 `; maxLength: ` 4096 `
        - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["allow_parameter_values"] `
- ` enabled ` — ` boolean `: Whether the rule runs. Default: true.
- ` enforce_on_edit ` — ` boolean `: Also hold a parameter\_range or allow\_parameter\_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.
- ` id ` — ` string ` (required in this object): The rule's id: 1 to 64 characters, not only spaces. A rule with an id the table has replaces it. minLength: ` 1 `; maxLength: ` 64 `
- ` length_unit ` — ` enum `: The unit of plain numbers in the rule's length expressions. Default: the replaced rule's, or the design's unit. enum: ` ["mm", "cm", "m", "in", "ft"] `
- ` name ` — ` string ` (required in this object): A name to show: 1 to 128 characters, not only spaces. minLength: ` 1 `; maxLength: ` 128 `

### Structure: ` rules `

- ` Array item ` — ` object `
    - ` condition ` — ` object ` (required in this object): When the rule applies, by \`type\`: \`always\`; \`all\` or \`any\` of \`conditions\` (1 to 64); \`not\` (\`condition\`); \`parameter\`, a parameter compared (\`operator\`) with an \`expression\`; or \`suppression\`, whether a feature (\`feature\`, by id) is suppressed (\`value\`). At most 64 conditions, 8 deep.
        - ` condition ` — ` object `
        - ` conditions ` — ` array ` of (` object `): minItems: ` 1 `; maxItems: ` 64 `
            - ` Array item ` — ` object `
        - ` expression ` — ` string `: An expression the parameter is compared with. minLength: ` 1 `; maxLength: ` 4096 `
        - ` feature ` — ` integer `: A feature, by id. minimum: ` 0 `
        - ` operator ` — ` enum `: enum: ` ["eq", "ne", "lt", "le", "gt", "ge"] `
        - ` parameter ` — ` string `: A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
        - ` type ` — ` enum ` (required in this object): enum: ` ["always", "all", "any", "not", "parameter", "suppression"] `
        - ` value ` — ` boolean `
    - ` effect ` — ` object ` \| ` object ` \| ` object ` \| ` object ` (required in this object): What the rule does when its condition holds, by \`type\`: \`drive\_parameter\` sets a parameter to an \`expression\`; \`drive\_suppression\` suppresses a feature (\`value\` true) or not; \`parameter\_range\` keeps a parameter from \`minimum\` to \`maximum\`; \`allow\_parameter\_values\` allows only the values of \`expressions\` (1 to 128).
        - ` anyOf 1 ` — ` object `
            - ` expression ` — ` string ` (required in this object): The parameter's value. minLength: ` 1 `; maxLength: ` 4096 `
            - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["drive_parameter"] `
        - ` anyOf 2 ` — ` object `
            - ` feature ` — ` integer ` (required in this object): A feature, by id. minimum: ` 0 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["drive_suppression"] `
            - ` value ` — ` boolean ` (required in this object)
        - ` anyOf 3 ` — ` object `
            - ` maximum ` — ` string ` (required in this object): The highest value. minLength: ` 1 `; maxLength: ` 4096 `
            - ` minimum ` — ` string ` (required in this object): The lowest value. minLength: ` 1 `; maxLength: ` 4096 `
            - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["parameter_range"] `
        - ` anyOf 4 ` — ` object `
            - ` expressions ` — ` array ` of (` string `) (required in this object): minItems: ` 1 `; maxItems: ` 128 `
                - Further nesting: see exact JSON Schema.
            - ` parameter ` — ` string ` (required in this object): A parameter, by name. minLength: ` 1 `; maxLength: ` 64 `
            - ` type ` — ` enum ` (required in this object): enum: ` ["allow_parameter_values"] `
    - ` enabled ` — ` boolean `: Whether the rule runs. Default: true.
    - ` enforce_on_edit ` — ` boolean `: Also hold a parameter\_range or allow\_parameter\_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.
    - ` id ` — ` string ` (required in this object): The rule's id: 1 to 64 characters, not only spaces. A rule with an id the table has replaces it. minLength: ` 1 `; maxLength: ` 64 `
    - ` length_unit ` — ` enum `: The unit of plain numbers in the rule's length expressions. Default: the replaced rule's, or the design's unit. enum: ` ["mm", "cm", "m", "in", "ft"] `
    - ` name ` — ` string ` (required in this object): A name to show: 1 to 128 characters, not only spaces. minLength: ` 1 `; maxLength: ` 128 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Add, replace, delete or move the configuration table's rules, which drive parameters and\nsuppressions from conditions, in the order they run. Give `rule`, `rules`, or `id` with\n`delete` or `index`. Every row is then checked against the rules; if one fails, nothing\nchanges. One undo step.",
  "properties": {
    "delete": {
      "default": null,
      "description": "With `id`: delete the rule. Default: false (move it to `index`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "id": {
      "default": null,
      "description": "Without `rule` or `rules`: the rule to delete or move, by id.",
      "type": [
        "string",
        "null"
      ]
    },
    "index": {
      "description": "With `id` and without `delete`: where to move the rule, from 0 (it runs first); less than\nthe number of rules.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "rule": {
      "additionalProperties": false,
      "description": "A rule to add, or to replace the rule with its id.",
      "properties": {
        "condition": {
          "description": "When the rule applies, by `type`: `always`; `all` or `any` of `conditions` (1 to 64); `not` (`condition`); `parameter`, a parameter compared (`operator`) with an `expression`; or `suppression`, whether a feature (`feature`, by id) is suppressed (`value`). At most 64 conditions, 8 deep.",
          "properties": {
            "condition": {
              "type": "object"
            },
            "conditions": {
              "items": {
                "type": "object"
              },
              "maxItems": 64,
              "minItems": 1,
              "type": "array"
            },
            "expression": {
              "description": "An expression the parameter is compared with.",
              "maxLength": 4096,
              "minLength": 1,
              "type": "string"
            },
            "feature": {
              "description": "A feature, by id.",
              "minimum": 0,
              "type": "integer"
            },
            "operator": {
              "enum": [
                "eq",
                "ne",
                "lt",
                "le",
                "gt",
                "ge"
              ]
            },
            "parameter": {
              "description": "A parameter, by name.",
              "maxLength": 64,
              "minLength": 1,
              "type": "string"
            },
            "type": {
              "enum": [
                "always",
                "all",
                "any",
                "not",
                "parameter",
                "suppression"
              ]
            },
            "value": {
              "type": "boolean"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "effect": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "expression": {
                  "description": "The parameter's value.",
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                "parameter": {
                  "description": "A parameter, by name.",
                  "maxLength": 64,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "drive_parameter"
                  ]
                }
              },
              "required": [
                "type",
                "parameter",
                "expression"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "feature": {
                  "description": "A feature, by id.",
                  "minimum": 0,
                  "type": "integer"
                },
                "type": {
                  "enum": [
                    "drive_suppression"
                  ]
                },
                "value": {
                  "type": "boolean"
                }
              },
              "required": [
                "type",
                "feature",
                "value"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "maximum": {
                  "description": "The highest value.",
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                "minimum": {
                  "description": "The lowest value.",
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                "parameter": {
                  "description": "A parameter, by name.",
                  "maxLength": 64,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "parameter_range"
                  ]
                }
              },
              "required": [
                "type",
                "parameter",
                "minimum",
                "maximum"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "expressions": {
                  "items": {
                    "description": "An allowed value.",
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "maxItems": 128,
                  "minItems": 1,
                  "type": "array"
                },
                "parameter": {
                  "description": "A parameter, by name.",
                  "maxLength": 64,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "allow_parameter_values"
                  ]
                }
              },
              "required": [
                "type",
                "parameter",
                "expressions"
              ],
              "type": "object"
            }
          ],
          "description": "What the rule does when its condition holds, by `type`: `drive_parameter` sets a parameter to an `expression`; `drive_suppression` suppresses a feature (`value` true) or not; `parameter_range` keeps a parameter from `minimum` to `maximum`; `allow_parameter_values` allows only the values of `expressions` (1 to 128)."
        },
        "enabled": {
          "description": "Whether the rule runs. Default: true.",
          "type": "boolean"
        },
        "enforce_on_edit": {
          "description": "Also hold a parameter_range or allow_parameter_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.",
          "type": "boolean"
        },
        "id": {
          "description": "The rule's id: 1 to 64 characters, not only spaces. A rule with an id the table has replaces it.",
          "maxLength": 64,
          "minLength": 1,
          "type": "string"
        },
        "length_unit": {
          "description": "The unit of plain numbers in the rule's length expressions. Default: the replaced rule's, or the design's unit.",
          "enum": [
            "mm",
            "cm",
            "m",
            "in",
            "ft"
          ]
        },
        "name": {
          "description": "A name to show: 1 to 128 characters, not only spaces.",
          "maxLength": 128,
          "minLength": 1,
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "condition",
        "effect"
      ],
      "type": "object"
    },
    "rules": {
      "description": "Without `rule`: rules to add or replace together, the rows then checked once with all of\nthem in place (rules that only hold together can be added). At most 2048.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "condition": {
            "description": "When the rule applies, by `type`: `always`; `all` or `any` of `conditions` (1 to 64); `not` (`condition`); `parameter`, a parameter compared (`operator`) with an `expression`; or `suppression`, whether a feature (`feature`, by id) is suppressed (`value`). At most 64 conditions, 8 deep.",
            "properties": {
              "condition": {
                "type": "object"
              },
              "conditions": {
                "items": {
                  "type": "object"
                },
                "maxItems": 64,
                "minItems": 1,
                "type": "array"
              },
              "expression": {
                "description": "An expression the parameter is compared with.",
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              },
              "feature": {
                "description": "A feature, by id.",
                "minimum": 0,
                "type": "integer"
              },
              "operator": {
                "enum": [
                  "eq",
                  "ne",
                  "lt",
                  "le",
                  "gt",
                  "ge"
                ]
              },
              "parameter": {
                "description": "A parameter, by name.",
                "maxLength": 64,
                "minLength": 1,
                "type": "string"
              },
              "type": {
                "enum": [
                  "always",
                  "all",
                  "any",
                  "not",
                  "parameter",
                  "suppression"
                ]
              },
              "value": {
                "type": "boolean"
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          "effect": {
            "anyOf": [
              {
                "additionalProperties": false,
                "properties": {
                  "expression": {
                    "description": "The parameter's value.",
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "parameter": {
                    "description": "A parameter, by name.",
                    "maxLength": 64,
                    "minLength": 1,
                    "type": "string"
                  },
                  "type": {
                    "enum": [
                      "drive_parameter"
                    ]
                  }
                },
                "required": [
                  "type",
                  "parameter",
                  "expression"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "feature": {
                    "description": "A feature, by id.",
                    "minimum": 0,
                    "type": "integer"
                  },
                  "type": {
                    "enum": [
                      "drive_suppression"
                    ]
                  },
                  "value": {
                    "type": "boolean"
                  }
                },
                "required": [
                  "type",
                  "feature",
                  "value"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "maximum": {
                    "description": "The highest value.",
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "minimum": {
                    "description": "The lowest value.",
                    "maxLength": 4096,
                    "minLength": 1,
                    "type": "string"
                  },
                  "parameter": {
                    "description": "A parameter, by name.",
                    "maxLength": 64,
                    "minLength": 1,
                    "type": "string"
                  },
                  "type": {
                    "enum": [
                      "parameter_range"
                    ]
                  }
                },
                "required": [
                  "type",
                  "parameter",
                  "minimum",
                  "maximum"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "expressions": {
                    "items": {
                      "description": "An allowed value.",
                      "maxLength": 4096,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array"
                  },
                  "parameter": {
                    "description": "A parameter, by name.",
                    "maxLength": 64,
                    "minLength": 1,
                    "type": "string"
                  },
                  "type": {
                    "enum": [
                      "allow_parameter_values"
                    ]
                  }
                },
                "required": [
                  "type",
                  "parameter",
                  "expressions"
                ],
                "type": "object"
              }
            ],
            "description": "What the rule does when its condition holds, by `type`: `drive_parameter` sets a parameter to an `expression`; `drive_suppression` suppresses a feature (`value` true) or not; `parameter_range` keeps a parameter from `minimum` to `maximum`; `allow_parameter_values` allows only the values of `expressions` (1 to 128)."
          },
          "enabled": {
            "description": "Whether the rule runs. Default: true.",
            "type": "boolean"
          },
          "enforce_on_edit": {
            "description": "Also hold a parameter_range or allow_parameter_values restriction when a parameter is changed by an ordinary edit (parameters.change), refusing the edit and naming the rule. Default: false (checked at activation and preview only). Generators set it on the limits they declare.",
            "type": "boolean"
          },
          "id": {
            "description": "The rule's id: 1 to 64 characters, not only spaces. A rule with an id the table has replaces it.",
            "maxLength": 64,
            "minLength": 1,
            "type": "string"
          },
          "length_unit": {
            "description": "The unit of plain numbers in the rule's length expressions. Default: the replaced rule's, or the design's unit.",
            "enum": [
              "mm",
              "cm",
              "m",
              "in",
              "ft"
            ]
          },
          "name": {
            "description": "A name to show: 1 to 128 characters, not only spaces.",
            "maxLength": 128,
            "minLength": 1,
            "type": "string"
          }
        },
        "required": [
          "id",
          "name",
          "condition",
          "effect"
        ],
        "type": "object"
      },
      "maxItems": 2048,
      "type": "array"
    }
  },
  "title": "ConfigRuleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`config.table\` and \`config.rules\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` string \| null ` | Yes | The active row's name, or \`null\`. |  |
| ` columns ` | ` array ` of (` string `) | Yes | Each column's key: \`param:\<name\>\`, \`suppress:\<feature\>\`, \`suppress\_joint:\<joint\>\`, \`suppress\_occurrence:\<id\>\`, or a material or appearance column's. |  |
| ` matches ` | ` boolean ` | Yes | Whether the design still has the active row's values. |  |
| ` rows ` | ` array ` of ([` ConfigTableRow `](#output-json-schema-type-configtablerow)) | Yes | The rows, in order. |  |
| ` rules ` | ` array<any> ` | Yes | The rules, in the order they run: \`\{id, name, enabled, condition, effect\}\` each. |  |
| ` style_error ` | ` string \| null ` | Yes | Why the style columns' state couldn't be worked out. |  |
| ` style_status ` | ` array \| null ` | Yes | Each style column's state, when it could be worked out. |  |
| ` targets ` | ` array ` of ([` ConfigTarget `](#output-json-schema-type-configtarget)) | Yes | Each column: its key, a label to show, and what it drives. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` columns `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rows `

- ` Array item ` — [` ConfigTableRow `](#output-json-schema-type-configtablerow)

### Structure: ` rules `

- ` Array item ` — ` any `

### Structure: ` style_status `

- ` Array item ` — ` any `

### Structure: ` targets `

- ` Array item ` — [` ConfigTarget `](#output-json-schema-type-configtarget)

### Referenced types

#### Output JSON Schema type ConfigTableRow

` object `

One row of the table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Its fixed id: a rename keeps it. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` values ` | ` object ` | Yes | Its cell for each column, by column key. |  |
| ` failures ` | ` array ` of (` string `) | No | Features and sketches that failed: nothing built. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` sketches ` | ` array ` of (` string `) | No | Sketches that couldn't be solved and kept their last shape, or have a warning. |  |
| ` unchecked ` | ` boolean ` | No | Not built since the design or this row's cells last changed, so its problems may be out of date; \`config.rebuild\_all\`, \`config.preview\` or \`config.activate\` clears it. Left out when false, as for every row of a design opened and not changed since. |  |
| ` warnings ` | ` array ` of (` string `) | No | Features that built with a warning, such as a fillet reduced to fit. |  |


#### Output JSON Schema type ConfigTarget

` object `

One column of the table.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |  |
| ` label ` | ` string ` | Yes | What to show for it, such as \`Component: Bracket\`. |  |
| ` target ` | ` not specified ` | Yes | What it drives, as the design file saves it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ConfigTableRow": {
      "description": "One row of the table.",
      "properties": {
        "failures": {
          "description": "Features and sketches that failed: nothing built.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its fixed id: a rename keeps it.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "sketches": {
          "description": "Sketches that couldn't be solved and kept their last shape, or have a warning.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "unchecked": {
          "description": "Not built since the design or this row's cells last changed, so its problems may be out\nof date; `config.rebuild_all`, `config.preview` or `config.activate` clears it. Left out\nwhen false, as for every row of a design opened and not changed since.",
          "type": "boolean"
        },
        "values": {
          "additionalProperties": {
            "type": "string"
          },
          "description": "Its cell for each column, by column key.",
          "type": "object"
        },
        "warnings": {
          "description": "Features that built with a warning, such as a fillet reduced to fit.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "id",
        "name",
        "values"
      ],
      "type": "object"
    },
    "ConfigTarget": {
      "description": "One column of the table.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "type": "string"
        },
        "label": {
          "description": "What to show for it, such as `Component: Bracket`.",
          "type": "string"
        },
        "target": {
          "description": "What it drives, as the design file saves it."
        }
      },
      "required": [
        "key",
        "label",
        "target"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `config.table` and `config.rules` return.",
  "properties": {
    "active": {
      "description": "The active row's name, or `null`.",
      "type": [
        "string",
        "null"
      ]
    },
    "columns": {
      "description": "Each column's key: `param:<name>`, `suppress:<feature>`, `suppress_joint:<joint>`, `suppress_occurrence:<id>`, or a\nmaterial or appearance column's.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "matches": {
      "description": "Whether the design still has the active row's values.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "rows": {
      "description": "The rows, in order.",
      "items": {
        "$ref": "#/$defs/ConfigTableRow"
      },
      "type": "array"
    },
    "rules": {
      "description": "The rules, in the order they run: `{id, name, enabled, condition, effect}` each.",
      "items": true,
      "type": "array"
    },
    "style_error": {
      "description": "Why the style columns' state couldn't be worked out.",
      "type": [
        "string",
        "null"
      ]
    },
    "style_status": {
      "description": "Each style column's state, when it could be worked out.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "targets": {
      "description": "Each column: its key, a label to show, and what it drives.",
      "items": {
        "$ref": "#/$defs/ConfigTarget"
      },
      "type": "array"
    }
  },
  "required": [
    "columns",
    "targets",
    "rows",
    "rules",
    "active",
    "matches",
    "style_status",
    "style_error"
  ],
  "title": "ConfigTableReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
rule?: {id,name,enabled,condition,effect}; rules?: [rule…] (added or replaced together, then the rows checked once); id? + delete?; id? + index? (ordered move)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "configuration_table",
  "id": "config.rule",
  "label": "Configuration Rule",
  "panel": "",
  "params": "rule?: {id,name,enabled,condition,effect}; rules?: [rule…] (added or replaced together, then the rows checked once); id? + delete?; id? + index? (ordered move)",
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
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
