{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tolerance",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "tolerance.study.evaluate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/tolerance.study.evaluate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/tolerance.study.evaluate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/tolerance.study.evaluate.json)

## Input JSON Schema

\`tolerance.study.evaluate\`: nominal value and worst case of the gaps a study describes, checked against both limits of their requirements.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` definition ` | [` StudyDefinition `](#input-json-schema-type-studydefinition) | Yes | The study to evaluate. Nothing is saved. |  |


### Referenced types

#### Input JSON Schema type StudyActsOnInput

` object `

How strongly a shared effect moves one variable.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes | How far the variable moves for each mm of the effect, finite and not 0. A negative one moves it the opposite way. | format: ` "double" ` |
| ` variable ` | ` string ` | Yes | The id of one of the study's variables. It needs a normal process, known or assumed from its limits. |  |


#### Input JSON Schema type StudyBoundedInput

` object `

A process that never leaves its ends.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` string ` | Yes | Smallest size made, as a length expression: a size, not a deviation. |  |
| ` upper ` | ` string ` | Yes | Largest size made, as a length expression. Must not be below \`lower\`. |  |
| ` shape ` | [` StudyBoundedShape `](#input-json-schema-type-studyboundedshape) \| ` null ` | No | Which sizes between the ends are likely. Default: uniform. |  |


#### Input JSON Schema type StudyBoundedShape

` "uniform" ` \| ` "triangular" `

Which sizes between its ends a bounded process makes.

- ` oneOf 1 ` — ` "uniform" `: All alike.
- ` oneOf 2 ` — ` "triangular" `: Mostly the middle, falling in a straight line to none at the ends.

#### Input JSON Schema type StudyDefinition

` object `

A complete study: the sizes that vary and what they result in.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measures ` | ` array ` of ([` StudyMeasureInput `](#input-json-schema-type-studymeasureinput)) | Yes | 1 to 64 measures to evaluate. |  |
| ` variables ` | ` array ` of ([` StudyVariableInput `](#input-json-schema-type-studyvariableinput)) | Yes | 1 to 256 sizes that vary. |  |
| ` default_process ` | [` StudyProcessInput `](#input-json-schema-type-studyprocessinput) \| ` null ` | No | The process of each variable without its own, except an \`exact\` one, which does not vary. Default: \`from\_limits\`, normal with the limits at 3 standard deviations. |  |
| ` name ` | ` string \| null ` | No | The study's name, returned with the result. Default: none. | default: ` null ` |
| ` planning_factor ` | ` number \| null ` | No | Adds a \`planning\` range to each measure with a prediction: 3 standard deviations times this factor. It changes no failure rate. Default: none. | default: ` null `; minimum: ` 1.0 `; maximum: ` 10.0 `; format: ` "double" ` |
| ` shared_effects ` | ` array ` of ([` StudySharedEffectInput `](#input-json-schema-type-studysharedeffectinput)) | No | What variables vary by together. Default: nothing; all are independent of each other. At most 256. |  |


#### Input JSON Schema type StudyEquationInput

` object `

How variables make up a measure: \`constant\` plus the rows of \`linear\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` linear ` | ` array ` of ([` StudyTermInput `](#input-json-schema-type-studyterminput)) | Yes | 1 to 256 rows, each a variable times its factor. A variable in several rows is one size: its factors add up first, so x - x is 0. |  |
| ` constant ` | ` string \| null ` | No | A fixed length, as an expression (\`"11 mm"\`). Default: 0. | default: ` null ` |


#### Input JSON Schema type StudyFromLimitsInput

` object `

A process assumed from the limits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drift ` | ` string \| null ` | No | How far the mean may move to each side, as a length expression. Default: 0. The spread stays, and drifts add up in full. A drifting mean cannot be simulated. | default: ` null ` |
| ` shape ` | [` StudyProcessShape `](#input-json-schema-type-studyprocessshape) \| ` null ` | No | The distribution. Default: normal. The others end at the limits. | default: ` null ` |
| ` shift_share ` | ` number \| null ` | No | For \`normal\`: the mean may move by this share of half the limits' width to each side, 0 to 1, and only the rest of that width is left to the spread. Cannot be combined with \`drift\`. | default: ` null `; minimum: ` 0.0 `; maximum: ` 1.0 `; format: ` "double" ` |
| ` sigma_level ` | ` number \| null ` | No | For \`normal\`: standard deviations from the middle to a limit. Default: 3. Above 0 and at most 12. | default: ` null `; maximum: ` 12 `; exclusiveMinimum: ` 0 ` |


#### Input JSON Schema type StudyLimitPair

` object `

Two lengths, the lower one first.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` string ` | Yes | The lower one, as a length expression (\`"-0.3 mm"\`). |  |
| ` upper ` | ` string ` | Yes | The upper one, as a length expression. Must not be below \`lower\`. |  |


#### Input JSON Schema type StudyLimitsInput

` object ` \| ` object ` \| ` "exact" `

What the drawing allows.

- ` oneOf 1 ` — ` object `: Signed deviations from the nominal size: a shaft with -0.02/-0.05 has a \`lower\` of \`"-0.05 mm"\` and an \`upper\` of \`"-0.02 mm"\`.
    - ` deviations ` — [` StudyLimitPair `](#input-json-schema-type-studylimitpair) (required in this object)
- ` oneOf 2 ` — ` object `: The smallest and the largest allowed size.
    - ` sizes ` — [` StudyLimitPair `](#input-json-schema-type-studylimitpair) (required in this object)
- ` oneOf 3 ` — ` "exact" `: The size does not vary.

#### Input JSON Schema type StudyMeasureInput

` object `

A resulting gap, overlap or offset: the closing dimension of a chain.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` equation ` | [` StudyEquationInput `](#input-json-schema-type-studyequationinput) | Yes | How it is made up of the variables. |  |
| ` id ` | ` string ` | Yes | Unique id (at most 200 characters). |  |
| ` name ` | ` string \| null ` | No | Unique name for messages and the reply (at most 200 characters). Default: the id. | default: ` null ` |
| ` reading ` | [` StudyReading `](#input-json-schema-type-studyreading) \| ` null ` | No | Label for a round fit. Default: none. | default: ` null ` |
| ` requirement ` | [` StudyRequirementInput `](#input-json-schema-type-studyrequirementinput) \| ` null ` | No | What it must keep to. Default: nothing; it is then evaluated and not checked. |  |


#### Input JSON Schema type StudyNominalInput

` object `

Where a variable's nominal size comes from.

- ` oneOf 1 ` — ` object `: A length expression: a value with its unit (\`"30 mm"\`), a design parameter or a formula (\`"span - 2 mm"\`), evaluated now. A number without a unit is in mm.
    - ` expression ` — ` string ` (required in this object)

#### Input JSON Schema type StudyNormalInput

` object `

A known normal distribution. Give either \`std\_dev\` or \`cp\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cp ` | ` number \| null ` | No | Capability Cp, above 0: the standard deviation is the width of the limits / (6 Cp). | default: ` null `; exclusiveMinimum: ` 0 `; format: ` "double" ` |
| ` drift ` | ` string \| null ` | No | How far the mean may move to each side, as a length expression. Default: 0. The spread stays, and drifts add up in full. A drifting mean cannot be simulated. | default: ` null ` |
| ` mean_offset ` | ` string \| null ` | No | How far the mean is from the middle of the limits, with its sign, as a length expression. Default: 0. | default: ` null ` |
| ` std_dev ` | ` string \| null ` | No | Standard deviation, as a length expression (\`"0.02 mm"\`). | default: ` null ` |


#### Input JSON Schema type StudyProcessInput

` object ` \| ` object ` \| ` object ` \| ` "limits_only" `

How the production of a variable spreads. The limits say which parts are accepted, a process which parts are made: it changes neither the worst case nor \`satisfied\`.

- ` oneOf 1 ` — ` object `: Assumed from the limits and centred between them. The default.
    - ` from_limits ` — [` StudyFromLimitsInput `](#input-json-schema-type-studyfromlimitsinput) (required in this object)
- ` oneOf 2 ` — ` object `: A known normal distribution. It has no ends, so some parts fall outside the limits.
    - ` normal ` — [` StudyNormalInput `](#input-json-schema-type-studynormalinput) (required in this object)
- ` oneOf 3 ` — ` object `: Never outside two ends of its own: bought or sorted parts.
    - ` bounded ` — [` StudyBoundedInput `](#input-json-schema-type-studyboundedinput) (required in this object)
- ` oneOf 4 ` — ` "limits_only" `: Only the limits are known. It counts in full, as in the worst case.

#### Input JSON Schema type StudyProcessShape

` "normal" ` \| ` "uniform" ` \| ` "triangular" `

How sizes are distributed.

- ` oneOf 1 ` — ` "normal" `: A normal distribution.
- ` oneOf 2 ` — ` "uniform" `: All sizes between two ends alike.
- ` oneOf 3 ` — ` "triangular" `: Mostly the middle, falling in a straight line to none at the ends.

#### Input JSON Schema type StudyReading

` "diametral" ` \| ` "radial" `

Whether a round fit is read across its diameter or its radius. A label only: a factor of 1/2 belongs in the equation.

- ` oneOf 1 ` — ` "diametral" `: Across the diameter.
- ` oneOf 2 ` — ` "radial" `: On one side.

#### Input JSON Schema type StudyRequirementInput

` object `

What a measure must keep to. Reaching a limit meets it; a side left out is not checked.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` string \| null ` | No | Smallest allowed value, as a length expression. Default: no lower limit. | default: ` null ` |
| ` target ` | ` string \| null ` | No | The value aimed at, as a length expression. It never decides whether the requirement is met. | default: ` null ` |
| ` upper ` | ` string \| null ` | No | Largest allowed value, as a length expression. Default: no upper limit. | default: ` null ` |


#### Input JSON Schema type StudySharedEffectInput

` object `

A cause that several variables share, such as parts made in the same clamping. It is part of the spread of each variable and not added to it. It never changes the worst case.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` acts_on ` | ` array ` of ([` StudyActsOnInput `](#input-json-schema-type-studyactsoninput)) | Yes | The variables it moves, at least 1. | minItems: ` 1 ` |
| ` name ` | ` string ` | Yes | Unique name (at most 200 characters). A simulation draws the effect's random values by it. |  |
| ` std_dev ` | ` string ` | Yes | Its standard deviation, as a length expression (\`"0.01 mm"\`). Times the factor it may not exceed the variable's own. |  |


#### Input JSON Schema type StudyTermInput

` object `

One row of a sum.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes | The factor the variable is taken with, finite and not 0. A positive one opens the gap, a negative one closes it. | format: ` "double" ` |
| ` variable ` | ` string ` | Yes | The id of one of the study's variables. |  |


#### Input JSON Schema type StudyVariableInput

` object `

One physical size that differs from build to build. Two parts made to one drawing are two variables.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes | Unique id, by which equations and the reply refer to this variable (at most 200 characters). |  |
| ` limits ` | [` StudyLimitsInput `](#input-json-schema-type-studylimitsinput) | Yes | What the drawing allows. There is no default, so that a forgotten tolerance is not taken for a perfect part: a size without variation is \`"exact"\`. |  |
| ` nominal ` | [` StudyNominalInput `](#input-json-schema-type-studynominalinput) | Yes | The nominal size. |  |
| ` draw_number ` | ` integer \| null ` | No | Which random values \`tolerance.study.simulate\` draws for this variable. Default: made from its id, so neither its place nor its name matters. No two variables may share one. Nothing else reads it. | default: ` null `; minimum: ` 0 `; format: ` "uint32" ` |
| ` name ` | ` string \| null ` | No | Unique name for messages and the reply (at most 200 characters). Default: the id. | default: ` null ` |
| ` process ` | [` StudyProcessInput `](#input-json-schema-type-studyprocessinput) \| ` null ` | No | How its production spreads. Default: the study's \`default\_process\`, except for an \`exact\` size, which does not vary. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "StudyActsOnInput": {
      "additionalProperties": false,
      "description": "How strongly a shared effect moves one variable.",
      "properties": {
        "factor": {
          "description": "How far the variable moves for each mm of the effect, finite and not 0. A negative one moves it\nthe opposite way.",
          "format": "double",
          "type": "number"
        },
        "variable": {
          "description": "The id of one of the study's variables. It needs a normal process, known or assumed from its\nlimits.",
          "type": "string"
        }
      },
      "required": [
        "variable",
        "factor"
      ],
      "type": "object"
    },
    "StudyBoundedInput": {
      "additionalProperties": false,
      "description": "A process that never leaves its ends.",
      "properties": {
        "lower": {
          "description": "Smallest size made, as a length expression: a size, not a deviation.",
          "type": "string"
        },
        "shape": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyBoundedShape"
            },
            {
              "type": "null"
            }
          ],
          "description": "Which sizes between the ends are likely. Default: uniform."
        },
        "upper": {
          "description": "Largest size made, as a length expression. Must not be below `lower`.",
          "type": "string"
        }
      },
      "required": [
        "lower",
        "upper"
      ],
      "type": "object"
    },
    "StudyBoundedShape": {
      "description": "Which sizes between its ends a bounded process makes.",
      "oneOf": [
        {
          "const": "uniform",
          "description": "All alike.",
          "type": "string"
        },
        {
          "const": "triangular",
          "description": "Mostly the middle, falling in a straight line to none at the ends.",
          "type": "string"
        }
      ]
    },
    "StudyDefinition": {
      "additionalProperties": false,
      "description": "A complete study: the sizes that vary and what they result in.",
      "properties": {
        "default_process": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyProcessInput"
            },
            {
              "type": "null"
            }
          ],
          "description": "The process of each variable without its own, except an `exact` one, which does not vary.\nDefault: `from_limits`, normal with the limits at 3 standard deviations."
        },
        "measures": {
          "description": "1 to 64 measures to evaluate.",
          "items": {
            "$ref": "#/$defs/StudyMeasureInput"
          },
          "type": "array"
        },
        "name": {
          "default": null,
          "description": "The study's name, returned with the result. Default: none.",
          "type": [
            "string",
            "null"
          ]
        },
        "planning_factor": {
          "default": null,
          "description": "Adds a `planning` range to each measure with a prediction: 3 standard deviations times this\nfactor. It changes no failure rate. Default: none.",
          "format": "double",
          "maximum": 10.0,
          "minimum": 1.0,
          "type": [
            "number",
            "null"
          ]
        },
        "shared_effects": {
          "description": "What variables vary by together. Default: nothing; all are independent of each other. At most\n256.",
          "items": {
            "$ref": "#/$defs/StudySharedEffectInput"
          },
          "type": "array"
        },
        "variables": {
          "description": "1 to 256 sizes that vary.",
          "items": {
            "$ref": "#/$defs/StudyVariableInput"
          },
          "type": "array"
        }
      },
      "required": [
        "variables",
        "measures"
      ],
      "type": "object"
    },
    "StudyEquationInput": {
      "additionalProperties": false,
      "description": "How variables make up a measure: `constant` plus the rows of `linear`.",
      "properties": {
        "constant": {
          "default": null,
          "description": "A fixed length, as an expression (`\"11 mm\"`). Default: 0.",
          "type": [
            "string",
            "null"
          ]
        },
        "linear": {
          "description": "1 to 256 rows, each a variable times its factor. A variable in several rows is one size: its\nfactors add up first, so x - x is 0.",
          "items": {
            "$ref": "#/$defs/StudyTermInput"
          },
          "type": "array"
        }
      },
      "required": [
        "linear"
      ],
      "type": "object"
    },
    "StudyFromLimitsInput": {
      "additionalProperties": false,
      "description": "A process assumed from the limits.",
      "properties": {
        "drift": {
          "default": null,
          "description": "How far the mean may move to each side, as a length expression. Default: 0. The spread stays, and\ndrifts add up in full. A drifting mean cannot be simulated.",
          "type": [
            "string",
            "null"
          ]
        },
        "shape": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyProcessShape"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "The distribution. Default: normal. The others end at the limits."
        },
        "shift_share": {
          "default": null,
          "description": "For `normal`: the mean may move by this share of half the limits' width to each side, 0 to 1,\nand only the rest of that width is left to the spread. Cannot be combined with `drift`.",
          "format": "double",
          "maximum": 1.0,
          "minimum": 0.0,
          "type": [
            "number",
            "null"
          ]
        },
        "sigma_level": {
          "default": null,
          "description": "For `normal`: standard deviations from the middle to a limit. Default: 3. Above 0 and at most\n12.",
          "exclusiveMinimum": 0,
          "maximum": 12,
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "StudyLimitPair": {
      "additionalProperties": false,
      "description": "Two lengths, the lower one first.",
      "properties": {
        "lower": {
          "description": "The lower one, as a length expression (`\"-0.3 mm\"`).",
          "type": "string"
        },
        "upper": {
          "description": "The upper one, as a length expression. Must not be below `lower`.",
          "type": "string"
        }
      },
      "required": [
        "lower",
        "upper"
      ],
      "type": "object"
    },
    "StudyLimitsInput": {
      "description": "What the drawing allows.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "Signed deviations from the nominal size: a shaft with -0.02/-0.05 has a `lower` of `\"-0.05 mm\"`\nand an `upper` of `\"-0.02 mm\"`.",
          "properties": {
            "deviations": {
              "$ref": "#/$defs/StudyLimitPair"
            }
          },
          "required": [
            "deviations"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "The smallest and the largest allowed size.",
          "properties": {
            "sizes": {
              "$ref": "#/$defs/StudyLimitPair"
            }
          },
          "required": [
            "sizes"
          ],
          "type": "object"
        },
        {
          "const": "exact",
          "description": "The size does not vary.",
          "type": "string"
        }
      ]
    },
    "StudyMeasureInput": {
      "additionalProperties": false,
      "description": "A resulting gap, overlap or offset: the closing dimension of a chain.",
      "properties": {
        "equation": {
          "$ref": "#/$defs/StudyEquationInput",
          "description": "How it is made up of the variables."
        },
        "id": {
          "description": "Unique id (at most 200 characters).",
          "type": "string"
        },
        "name": {
          "default": null,
          "description": "Unique name for messages and the reply (at most 200 characters). Default: the id.",
          "type": [
            "string",
            "null"
          ]
        },
        "reading": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyReading"
            },
            {
              "type": "null"
            }
          ],
          "default": null,
          "description": "Label for a round fit. Default: none."
        },
        "requirement": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyRequirementInput"
            },
            {
              "type": "null"
            }
          ],
          "description": "What it must keep to. Default: nothing; it is then evaluated and not checked."
        }
      },
      "required": [
        "id",
        "equation"
      ],
      "type": "object"
    },
    "StudyNominalInput": {
      "description": "Where a variable's nominal size comes from.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A length expression: a value with its unit (`\"30 mm\"`), a design parameter or a formula\n(`\"span - 2 mm\"`), evaluated now. A number without a unit is in mm.",
          "properties": {
            "expression": {
              "type": "string"
            }
          },
          "required": [
            "expression"
          ],
          "type": "object"
        }
      ]
    },
    "StudyNormalInput": {
      "additionalProperties": false,
      "description": "A known normal distribution. Give either `std_dev` or `cp`.",
      "properties": {
        "cp": {
          "default": null,
          "description": "Capability Cp, above 0: the standard deviation is the width of the limits / (6 Cp).",
          "exclusiveMinimum": 0,
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "drift": {
          "default": null,
          "description": "How far the mean may move to each side, as a length expression. Default: 0. The spread stays, and\ndrifts add up in full. A drifting mean cannot be simulated.",
          "type": [
            "string",
            "null"
          ]
        },
        "mean_offset": {
          "default": null,
          "description": "How far the mean is from the middle of the limits, with its sign, as a length expression.\nDefault: 0.",
          "type": [
            "string",
            "null"
          ]
        },
        "std_dev": {
          "default": null,
          "description": "Standard deviation, as a length expression (`\"0.02 mm\"`).",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "StudyProcessInput": {
      "description": "How the production of a variable spreads. The limits say which parts are accepted, a process which\nparts are made: it changes neither the worst case nor `satisfied`.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "Assumed from the limits and centred between them. The default.",
          "properties": {
            "from_limits": {
              "$ref": "#/$defs/StudyFromLimitsInput"
            }
          },
          "required": [
            "from_limits"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A known normal distribution. It has no ends, so some parts fall outside the limits.",
          "properties": {
            "normal": {
              "$ref": "#/$defs/StudyNormalInput"
            }
          },
          "required": [
            "normal"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Never outside two ends of its own: bought or sorted parts.",
          "properties": {
            "bounded": {
              "$ref": "#/$defs/StudyBoundedInput"
            }
          },
          "required": [
            "bounded"
          ],
          "type": "object"
        },
        {
          "const": "limits_only",
          "description": "Only the limits are known. It counts in full, as in the worst case.",
          "type": "string"
        }
      ]
    },
    "StudyProcessShape": {
      "description": "How sizes are distributed.",
      "oneOf": [
        {
          "const": "normal",
          "description": "A normal distribution.",
          "type": "string"
        },
        {
          "const": "uniform",
          "description": "All sizes between two ends alike.",
          "type": "string"
        },
        {
          "const": "triangular",
          "description": "Mostly the middle, falling in a straight line to none at the ends.",
          "type": "string"
        }
      ]
    },
    "StudyReading": {
      "description": "Whether a round fit is read across its diameter or its radius. A label only: a factor of 1/2\nbelongs in the equation.",
      "oneOf": [
        {
          "const": "diametral",
          "description": "Across the diameter.",
          "type": "string"
        },
        {
          "const": "radial",
          "description": "On one side.",
          "type": "string"
        }
      ]
    },
    "StudyRequirementInput": {
      "additionalProperties": false,
      "description": "What a measure must keep to. Reaching a limit meets it; a side left out is not checked.",
      "properties": {
        "lower": {
          "default": null,
          "description": "Smallest allowed value, as a length expression. Default: no lower limit.",
          "type": [
            "string",
            "null"
          ]
        },
        "target": {
          "default": null,
          "description": "The value aimed at, as a length expression. It never decides whether the requirement is met.",
          "type": [
            "string",
            "null"
          ]
        },
        "upper": {
          "default": null,
          "description": "Largest allowed value, as a length expression. Default: no upper limit.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "StudySharedEffectInput": {
      "additionalProperties": false,
      "description": "A cause that several variables share, such as parts made in the same clamping. It is part of the\nspread of each variable and not added to it. It never changes the worst case.",
      "properties": {
        "acts_on": {
          "description": "The variables it moves, at least 1.",
          "items": {
            "$ref": "#/$defs/StudyActsOnInput"
          },
          "minItems": 1,
          "type": "array"
        },
        "name": {
          "description": "Unique name (at most 200 characters). A simulation draws the effect's random values by it.",
          "type": "string"
        },
        "std_dev": {
          "description": "Its standard deviation, as a length expression (`\"0.01 mm\"`). Times the factor it may not\nexceed the variable's own.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "std_dev",
        "acts_on"
      ],
      "type": "object"
    },
    "StudyTermInput": {
      "additionalProperties": false,
      "description": "One row of a sum.",
      "properties": {
        "factor": {
          "description": "The factor the variable is taken with, finite and not 0. A positive one opens the gap, a\nnegative one closes it.",
          "format": "double",
          "type": "number"
        },
        "variable": {
          "description": "The id of one of the study's variables.",
          "type": "string"
        }
      },
      "required": [
        "variable",
        "factor"
      ],
      "type": "object"
    },
    "StudyVariableInput": {
      "additionalProperties": false,
      "description": "One physical size that differs from build to build. Two parts made to one drawing are two\nvariables.",
      "properties": {
        "draw_number": {
          "default": null,
          "description": "Which random values `tolerance.study.simulate` draws for this variable. Default: made from its\nid, so neither its place nor its name matters. No two variables may share one. Nothing else\nreads it.",
          "format": "uint32",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "id": {
          "description": "Unique id, by which equations and the reply refer to this variable (at most 200 characters).",
          "type": "string"
        },
        "limits": {
          "$ref": "#/$defs/StudyLimitsInput",
          "description": "What the drawing allows. There is no default, so that a forgotten tolerance is not taken for a\nperfect part: a size without variation is `\"exact\"`."
        },
        "name": {
          "default": null,
          "description": "Unique name for messages and the reply (at most 200 characters). Default: the id.",
          "type": [
            "string",
            "null"
          ]
        },
        "nominal": {
          "$ref": "#/$defs/StudyNominalInput",
          "description": "The nominal size."
        },
        "process": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyProcessInput"
            },
            {
              "type": "null"
            }
          ],
          "description": "How its production spreads. Default: the study's `default_process`, except for an `exact`\nsize, which does not vary."
        }
      },
      "required": [
        "id",
        "nominal",
        "limits"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`tolerance.study.evaluate`: nominal value and worst case of the gaps a study describes, checked\nagainst both limits of their requirements.",
  "properties": {
    "definition": {
      "$ref": "#/$defs/StudyDefinition",
      "description": "The study to evaluate. Nothing is saved."
    }
  },
  "required": [
    "definition"
  ],
  "title": "ToleranceStudyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`tolerance.study.evaluate\`'s reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` measures ` | ` array ` of ([` StudyMeasureReport `](#output-json-schema-type-studymeasurereport)) | Yes | The measures in the definition's order. |  |
| ` processes ` | ` array ` of ([` StudyProcessReport `](#output-json-schema-type-studyprocessreport)) | Yes | The process used for each variable, in the definition's order. |  |
| ` satisfied ` | ` boolean ` | Yes | Whether no measure is violated. True also when no limit is given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The definition's name. Absent when it has none. |  |


### Structure: ` measures `

- ` Array item ` — [` StudyMeasureReport `](#output-json-schema-type-studymeasurereport)

### Structure: ` processes `

- ` Array item ` — [` StudyProcessReport `](#output-json-schema-type-studyprocessreport)

### Referenced types

#### Output JSON Schema type StudyCause

` object `

One variable behind a violated limit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` StudyLimit `](#output-json-schema-type-studylimit) | Yes | Which of its own limits the variable is at in this worst case. |  |
| ` name ` | ` string ` | Yes | The variable's name. |  |
| ` shift ` | ` number ` | Yes | How far it moves the measure from nominal, in mm, with its sign. | format: ` "double" ` |
| ` size ` | ` number ` | Yes | The variable's size there, in mm. | format: ` "double" ` |
| ` variable ` | ` string ` | Yes | The variable's id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyContribution

` object `

What one variable adds to a measure, and its size at either end of the worst case.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes | The sum of its factors: how far the measure moves for each mm of the variable. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The variable's name. |  |
| ` nominal ` | ` number ` | Yes | Its nominal size in mm, as evaluated now. | format: ` "double" ` |
| ` size_at_lower ` | ` number ` | Yes | Its size in mm where the measure is lowest. | format: ` "double" ` |
| ` size_at_upper ` | ` number ` | Yes | Its size in mm where the measure is highest. | format: ` "double" ` |
| ` to_lower ` | ` number ` | Yes | How far it moves the measure from nominal to its lowest value, in mm. | format: ` "double" ` |
| ` to_upper ` | ` number ` | Yes | How far it moves the measure from nominal to its highest value, in mm. | format: ` "double" ` |
| ` variable ` | ` string ` | Yes | The variable's id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyExpectedOutside

` object `

Expected failures in a million assemblies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` above_ppm ` | ` number ` | Yes | Above the upper limit of the requirement. 0 without one. | format: ` "double" ` |
| ` below_ppm ` | ` number ` | Yes | Below the lower limit of the requirement. 0 without one. | format: ` "double" ` |
| ` outside_ppm ` | ` number ` | Yes | Either. With \`limits\_only\` variables or drift less than the two added up, as the mean cannot be at the worst for both sides at once. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyLimit

` "lower" ` \| ` "upper" `

A lower or an upper limit.

- ` oneOf 1 ` — ` "lower" `: The lower limit.
- ` oneOf 2 ` — ` "upper" `: The upper limit.

#### Output JSON Schema type StudyMeasureReport

` object `

One evaluated measure.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` contributions ` | ` array ` of ([` StudyContribution `](#output-json-schema-type-studycontribution)) | Yes | What each variable of the equation adds, in the equation's order. |  |
| ` id ` | ` string ` | Yes | Its id. |  |
| ` margins ` | [` StudySides `](#output-json-schema-type-studysides) | Yes | How far the worst case keeps inside each limit, in mm. Below 0 is violated, 0 is at the limit. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` nominal ` | ` number ` | Yes | Its value in mm with every variable at nominal. | format: ` "double" ` |
| ` required ` | [` StudySides `](#output-json-schema-type-studysides) | Yes | The limits it was checked against, in mm. Empty when all are open. |  |
| ` status ` | [` StudyStatus `](#output-json-schema-type-studystatus) | Yes | How the worst case stands to the requirement. |  |
| ` violations ` | ` array ` of ([` StudyViolation `](#output-json-schema-type-studyviolation)) | Yes | The violated limits, the lower one first, with the variables behind them. |  |
| ` worst_case ` | [` StudyRange `](#output-json-schema-type-studyrange) | Yes | Every build within the drawing limits falls in here, and both ends can occur. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planning ` | [` StudyPlanning `](#output-json-schema-type-studyplanning) \| ` null ` | No | Absent without \`planning\_factor\` or \`prediction\`. |  |
| ` prediction ` | [` StudyPrediction `](#output-json-schema-type-studyprediction) \| ` null ` | No | How it spreads in production. Absent when only the limits of all its variables are known. |  |
| ` reading ` | [` StudyReading `](#output-json-schema-type-studyreading) \| ` null ` | No | The request's label for a round fit. |  |
| ` target ` | [` StudyTarget `](#output-json-schema-type-studytarget) \| ` null ` | No | The target and the nominal value's distance from it. Absent without a target. |  |


#### Output JSON Schema type StudyOutsideLimits

` object `

Parts of a normal process outside the drawing's limits, with a drifting mean the most there can be on each side. They are stated and not cut off.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` above_ppm ` | ` number ` | Yes | Above the upper limit, in a million parts of this variable. | format: ` "double" ` |
| ` below_ppm ` | ` number ` | Yes | Below the lower limit, in a million parts of this variable. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyPlanning

` object `

A range to plan with: the statistical range widened by a factor from experience. It says nothing about how often anything happens.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` allowance ` | ` number ` | Yes | \`factor\` times 3 standard deviations, in mm to each side of the mean. | format: ` "double" ` |
| ` factor ` | ` number ` | Yes | The factor used. | format: ` "double" ` |
| ` range ` | [` StudyRange `](#output-json-schema-type-studyrange) | Yes | The prediction's mean with the allowance to each side. |  |
| ` wider_than_worst_case ` | ` boolean ` | Yes | Whether this range is wider than the worst case. That is then the better number to plan with as long as the parts keep to their limits; the worst case does not bound the parts that \`outside\_limits\` counts. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyPrediction

` object `

What production is expected to give, the variables independent of each other but for the study's \`shared\_effects\`. A prediction: it cannot promise that every pair fits, as the worst case does.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` all_normal ` | ` boolean ` | Yes | Whether every variable has a normal process with a fixed mean, which makes \`expected\_outside\` exact. If not, it is an upper bound when all variables but those in \`limits\_only\` are normal, and otherwise an estimate that takes other shapes as normal. |  |
| ` limits_only ` | ` array ` of (` string `) | Yes | The ids of the variables of which only the limits are known. |  |
| ` mean ` | [` StudyRange `](#output-json-schema-type-studyrange) | Yes | The mean. Its ends differ only when \`limits\_only\` names variables, which may sit anywhere in their limits, or means drift. |  |
| ` range ` | [` StudyRange `](#output-json-schema-type-studyrange) | Yes | The statistical range, no wider than bounded processes allow. |  |
| ` std_dev ` | ` number ` | Yes | Standard deviation in mm of the variables not in \`limits\_only\`. | format: ` "double" ` |
| ` std_devs ` | ` number ` | Yes | How many standard deviations \`range\` reaches beyond the mean. | format: ` "double" ` |
| ` variance_shares ` | ` array ` of ([` StudyVarianceShare `](#output-json-schema-type-studyvarianceshare)) | Yes | What each other variable adds to the variance, in the equation's order, then what each shared effect on one of them adds. |  |
| ` drift ` | ` number \| null ` | No | How much of the mean's range comes from drift, in mm to each side. Absent when no mean drifts. | format: ` "double" ` |
| ` effective_count ` | ` number \| null ` | No | How many sources of equal variance would spread it as widely: 1 when a single one makes all of it. It says how concentrated the variance is, not that the sum is normal. Absent when nothing varies. | format: ` "double" ` |
| ` expected_outside ` | [` StudyExpectedOutside `](#output-json-schema-type-studyexpectedoutside) \| ` null ` | No | Expected failures. With \`limits\_only\` variables or drift each number is taken at the worst mean for it. Absent when no limit is given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyProcessReport

` object `

The process used for one variable. One known only by its limits has no \`distribution\` and no numbers.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from_limits ` | ` boolean ` | Yes | Whether the numbers were assumed from the drawing's limits. |  |
| ` name ` | ` string ` | Yes | The variable's name. |  |
| ` source ` | [` StudyProcessSource `](#output-json-schema-type-studyprocesssource) | Yes | Where the process comes from. |  |
| ` variable ` | ` string ` | Yes | The variable's id. |  |
| ` distribution ` | [` StudyProcessShape `](#output-json-schema-type-studyprocessshape) \| ` null ` | No | How sizes are distributed. |  |
| ` drift ` | ` number \| null ` | No | How far the mean may drift from there to each side, in mm. Absent when it does not. | format: ` "double" ` |
| ` ends ` | [` StudyRange `](#output-json-schema-type-studyrange) \| ` null ` | No | Smallest and largest size made. Absent for a normal process, which has no ends. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mean ` | ` number \| null ` | No | Mean size in mm. | format: ` "double" ` |
| ` outside_limits ` | [` StudyOutsideLimits `](#output-json-schema-type-studyoutsidelimits) \| ` null ` | No | Parts outside the drawing's limits. Only for a normal process. |  |
| ` std_dev ` | ` number \| null ` | No | Standard deviation in mm. | format: ` "double" ` |


#### Output JSON Schema type StudyProcessShape

` "normal" ` \| ` "uniform" ` \| ` "triangular" `

How sizes are distributed.

- ` oneOf 1 ` — ` "normal" `: A normal distribution.
- ` oneOf 2 ` — ` "uniform" `: All sizes between two ends alike.
- ` oneOf 3 ` — ` "triangular" `: Mostly the middle, falling in a straight line to none at the ends.

#### Output JSON Schema type StudyProcessSource

` "variable" ` \| ` "study" ` \| ` "default" `

Where a variable's process comes from.

- ` oneOf 1 ` — ` "variable" `: The variable's own \`process\`.
- ` oneOf 2 ` — ` "study" `: The study's \`default\_process\`.
- ` oneOf 3 ` — ` "default" `: Neither applies: normal, 3 standard deviations from the middle of the limits to each.

#### Output JSON Schema type StudyRange

` object `

The lowest and the highest value in mm.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes | The lowest value. | format: ` "double" ` |
| ` upper ` | ` number ` | Yes | The highest value. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyReading

` "diametral" ` \| ` "radial" `

Whether a round fit is read across its diameter or its radius. A label only: a factor of 1/2 belongs in the equation.

- ` oneOf 1 ` — ` "diametral" `: Across the diameter.
- ` oneOf 2 ` — ` "radial" `: On one side.

#### Output JSON Schema type StudySides

` object `

A value in mm for each limit the requirement has.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lower ` | ` number \| null ` | No | For the lower limit. Absent when it is open. | format: ` "double" ` |
| ` upper ` | ` number \| null ` | No | For the upper limit. Absent when it is open. | format: ` "double" ` |


#### Output JSON Schema type StudyStatus

` "met" ` \| ` "at_limit" ` \| ` "violated" ` \| ` "open" `

How a worst case stands to a requirement.

- ` oneOf 1 ` — ` "met" `: Every limit is kept.
- ` oneOf 2 ` — ` "at_limit" `: A limit is reached and none is passed. This meets the requirement.
- ` oneOf 3 ` — ` "violated" `: A limit is passed.
- ` oneOf 4 ` — ` "open" `: No limit is given.

#### Output JSON Schema type StudyTarget

` object `

The value aimed at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | Nominal value less target, in mm. It decides nothing. | format: ` "double" ` |
| ` value ` | ` number ` | Yes | The target in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type StudyVarianceShare

` object `

The share of a measure's variance that a variable or a shared effect makes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` share ` | ` number ` | Yes | 0 to 1. All shares add up to 1, or are 0 when nothing varies. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` name ` | ` string \| null ` | No | The variable's name. Absent in the row of a shared effect. |  |
| ` shared_effect ` | ` string \| null ` | No | The shared effect's name. Absent in the row of a variable. |  |
| ` variable ` | ` string \| null ` | No | The variable's id. What it shares with others is in the effect's share and not in this one. Absent in the row of a shared effect. |  |


#### Output JSON Schema type StudyViolation

` object `

A limit of the requirement that the worst case passes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` actual ` | ` number ` | Yes | The worst value on that side in mm. | format: ` "double" ` |
| ` by ` | ` number ` | Yes | How far \`actual\` is past \`required\`, in mm, above 0. | format: ` "double" ` |
| ` causes ` | ` array ` of ([` StudyCause `](#output-json-schema-type-studycause)) | Yes | The variables whose tolerance moves the measure towards this limit, the largest move first. Empty when only the nominal value is wrong. |  |
| ` limit ` | [` StudyLimit `](#output-json-schema-type-studylimit) | Yes | Which limit. |  |
| ` nominal_outside ` | ` boolean ` | Yes | Whether the nominal value is past the limit too. Where every variable's limits enclose its nominal size, tighter tolerances alone cannot meet it then. |  |
| ` required ` | ` number ` | Yes | The limit's value in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "StudyCause": {
      "description": "One variable behind a violated limit.",
      "properties": {
        "at": {
          "$ref": "#/$defs/StudyLimit",
          "description": "Which of its own limits the variable is at in this worst case."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The variable's name.",
          "type": "string"
        },
        "shift": {
          "description": "How far it moves the measure from nominal, in mm, with its sign.",
          "format": "double",
          "type": "number"
        },
        "size": {
          "description": "The variable's size there, in mm.",
          "format": "double",
          "type": "number"
        },
        "variable": {
          "description": "The variable's id.",
          "type": "string"
        }
      },
      "required": [
        "variable",
        "name",
        "at",
        "size",
        "shift"
      ],
      "type": "object"
    },
    "StudyContribution": {
      "description": "What one variable adds to a measure, and its size at either end of the worst case.",
      "properties": {
        "factor": {
          "description": "The sum of its factors: how far the measure moves for each mm of the variable.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The variable's name.",
          "type": "string"
        },
        "nominal": {
          "description": "Its nominal size in mm, as evaluated now.",
          "format": "double",
          "type": "number"
        },
        "size_at_lower": {
          "description": "Its size in mm where the measure is lowest.",
          "format": "double",
          "type": "number"
        },
        "size_at_upper": {
          "description": "Its size in mm where the measure is highest.",
          "format": "double",
          "type": "number"
        },
        "to_lower": {
          "description": "How far it moves the measure from nominal to its lowest value, in mm.",
          "format": "double",
          "type": "number"
        },
        "to_upper": {
          "description": "How far it moves the measure from nominal to its highest value, in mm.",
          "format": "double",
          "type": "number"
        },
        "variable": {
          "description": "The variable's id.",
          "type": "string"
        }
      },
      "required": [
        "variable",
        "name",
        "factor",
        "nominal",
        "size_at_lower",
        "size_at_upper",
        "to_lower",
        "to_upper"
      ],
      "type": "object"
    },
    "StudyExpectedOutside": {
      "description": "Expected failures in a million assemblies.",
      "properties": {
        "above_ppm": {
          "description": "Above the upper limit of the requirement. 0 without one.",
          "format": "double",
          "type": "number"
        },
        "below_ppm": {
          "description": "Below the lower limit of the requirement. 0 without one.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "outside_ppm": {
          "description": "Either. With `limits_only` variables or drift less than the two added up, as the mean cannot\nbe at the worst for both sides at once.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "below_ppm",
        "above_ppm",
        "outside_ppm"
      ],
      "type": "object"
    },
    "StudyLimit": {
      "description": "A lower or an upper limit.",
      "oneOf": [
        {
          "const": "lower",
          "description": "The lower limit.",
          "type": "string"
        },
        {
          "const": "upper",
          "description": "The upper limit.",
          "type": "string"
        }
      ]
    },
    "StudyMeasureReport": {
      "description": "One evaluated measure.",
      "properties": {
        "contributions": {
          "description": "What each variable of the equation adds, in the equation's order.",
          "items": {
            "$ref": "#/$defs/StudyContribution"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its id.",
          "type": "string"
        },
        "margins": {
          "$ref": "#/$defs/StudySides",
          "description": "How far the worst case keeps inside each limit, in mm. Below 0 is violated, 0 is at the limit."
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "nominal": {
          "description": "Its value in mm with every variable at nominal.",
          "format": "double",
          "type": "number"
        },
        "planning": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyPlanning"
            },
            {
              "type": "null"
            }
          ],
          "description": "Absent without `planning_factor` or `prediction`."
        },
        "prediction": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyPrediction"
            },
            {
              "type": "null"
            }
          ],
          "description": "How it spreads in production. Absent when only the limits of all its variables are known."
        },
        "reading": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyReading"
            },
            {
              "type": "null"
            }
          ],
          "description": "The request's label for a round fit."
        },
        "required": {
          "$ref": "#/$defs/StudySides",
          "description": "The limits it was checked against, in mm. Empty when all are open."
        },
        "status": {
          "$ref": "#/$defs/StudyStatus",
          "description": "How the worst case stands to the requirement."
        },
        "target": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyTarget"
            },
            {
              "type": "null"
            }
          ],
          "description": "The target and the nominal value's distance from it. Absent without a target."
        },
        "violations": {
          "description": "The violated limits, the lower one first, with the variables behind them.",
          "items": {
            "$ref": "#/$defs/StudyViolation"
          },
          "type": "array"
        },
        "worst_case": {
          "$ref": "#/$defs/StudyRange",
          "description": "Every build within the drawing limits falls in here, and both ends can occur."
        }
      },
      "required": [
        "id",
        "name",
        "nominal",
        "worst_case",
        "required",
        "margins",
        "status",
        "violations",
        "contributions"
      ],
      "type": "object"
    },
    "StudyOutsideLimits": {
      "description": "Parts of a normal process outside the drawing's limits, with a drifting mean the most there can\nbe on each side. They are stated and not cut off.",
      "properties": {
        "above_ppm": {
          "description": "Above the upper limit, in a million parts of this variable.",
          "format": "double",
          "type": "number"
        },
        "below_ppm": {
          "description": "Below the lower limit, in a million parts of this variable.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "below_ppm",
        "above_ppm"
      ],
      "type": "object"
    },
    "StudyPlanning": {
      "description": "A range to plan with: the statistical range widened by a factor from experience. It says nothing\nabout how often anything happens.",
      "properties": {
        "allowance": {
          "description": "`factor` times 3 standard deviations, in mm to each side of the mean.",
          "format": "double",
          "type": "number"
        },
        "factor": {
          "description": "The factor used.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "range": {
          "$ref": "#/$defs/StudyRange",
          "description": "The prediction's mean with the allowance to each side."
        },
        "wider_than_worst_case": {
          "description": "Whether this range is wider than the worst case. That is then the better number to plan with as\nlong as the parts keep to their limits; the worst case does not bound the parts that\n`outside_limits` counts.",
          "type": "boolean"
        }
      },
      "required": [
        "factor",
        "allowance",
        "range",
        "wider_than_worst_case"
      ],
      "type": "object"
    },
    "StudyPrediction": {
      "description": "What production is expected to give, the variables independent of each other but for the study's\n`shared_effects`. A prediction: it cannot promise that every pair fits, as the worst case does.",
      "properties": {
        "all_normal": {
          "description": "Whether every variable has a normal process with a fixed mean, which makes `expected_outside`\nexact. If not, it is an upper bound when all variables but those in `limits_only` are normal,\nand otherwise an estimate that takes other shapes as normal.",
          "type": "boolean"
        },
        "drift": {
          "description": "How much of the mean's range comes from drift, in mm to each side. Absent when no mean drifts.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "effective_count": {
          "description": "How many sources of equal variance would spread it as widely: 1 when a single one makes all of\nit. It says how concentrated the variance is, not that the sum is normal. Absent when nothing\nvaries.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "expected_outside": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyExpectedOutside"
            },
            {
              "type": "null"
            }
          ],
          "description": "Expected failures. With `limits_only` variables or drift each number is taken at the worst\nmean for it. Absent when no limit is given."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "limits_only": {
          "description": "The ids of the variables of which only the limits are known.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "mean": {
          "$ref": "#/$defs/StudyRange",
          "description": "The mean. Its ends differ only when `limits_only` names variables, which may sit anywhere in\ntheir limits, or means drift."
        },
        "range": {
          "$ref": "#/$defs/StudyRange",
          "description": "The statistical range, no wider than bounded processes allow."
        },
        "std_dev": {
          "description": "Standard deviation in mm of the variables not in `limits_only`.",
          "format": "double",
          "type": "number"
        },
        "std_devs": {
          "description": "How many standard deviations `range` reaches beyond the mean.",
          "format": "double",
          "type": "number"
        },
        "variance_shares": {
          "description": "What each other variable adds to the variance, in the equation's order, then what each shared\neffect on one of them adds.",
          "items": {
            "$ref": "#/$defs/StudyVarianceShare"
          },
          "type": "array"
        }
      },
      "required": [
        "mean",
        "std_dev",
        "std_devs",
        "range",
        "all_normal",
        "limits_only",
        "variance_shares"
      ],
      "type": "object"
    },
    "StudyProcessReport": {
      "description": "The process used for one variable. One known only by its limits has no `distribution` and no\nnumbers.",
      "properties": {
        "distribution": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyProcessShape"
            },
            {
              "type": "null"
            }
          ],
          "description": "How sizes are distributed."
        },
        "drift": {
          "description": "How far the mean may drift from there to each side, in mm. Absent when it does not.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "ends": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyRange"
            },
            {
              "type": "null"
            }
          ],
          "description": "Smallest and largest size made. Absent for a normal process, which has no ends."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from_limits": {
          "description": "Whether the numbers were assumed from the drawing's limits.",
          "type": "boolean"
        },
        "mean": {
          "description": "Mean size in mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "description": "The variable's name.",
          "type": "string"
        },
        "outside_limits": {
          "anyOf": [
            {
              "$ref": "#/$defs/StudyOutsideLimits"
            },
            {
              "type": "null"
            }
          ],
          "description": "Parts outside the drawing's limits. Only for a normal process."
        },
        "source": {
          "$ref": "#/$defs/StudyProcessSource",
          "description": "Where the process comes from."
        },
        "std_dev": {
          "description": "Standard deviation in mm.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "variable": {
          "description": "The variable's id.",
          "type": "string"
        }
      },
      "required": [
        "variable",
        "name",
        "source",
        "from_limits"
      ],
      "type": "object"
    },
    "StudyProcessShape": {
      "description": "How sizes are distributed.",
      "oneOf": [
        {
          "const": "normal",
          "description": "A normal distribution.",
          "type": "string"
        },
        {
          "const": "uniform",
          "description": "All sizes between two ends alike.",
          "type": "string"
        },
        {
          "const": "triangular",
          "description": "Mostly the middle, falling in a straight line to none at the ends.",
          "type": "string"
        }
      ]
    },
    "StudyProcessSource": {
      "description": "Where a variable's process comes from.",
      "oneOf": [
        {
          "const": "variable",
          "description": "The variable's own `process`.",
          "type": "string"
        },
        {
          "const": "study",
          "description": "The study's `default_process`.",
          "type": "string"
        },
        {
          "const": "default",
          "description": "Neither applies: normal, 3 standard deviations from the middle of the limits to each.",
          "type": "string"
        }
      ]
    },
    "StudyRange": {
      "description": "The lowest and the highest value in mm.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lower": {
          "description": "The lowest value.",
          "format": "double",
          "type": "number"
        },
        "upper": {
          "description": "The highest value.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "lower",
        "upper"
      ],
      "type": "object"
    },
    "StudyReading": {
      "description": "Whether a round fit is read across its diameter or its radius. A label only: a factor of 1/2\nbelongs in the equation.",
      "oneOf": [
        {
          "const": "diametral",
          "description": "Across the diameter.",
          "type": "string"
        },
        {
          "const": "radial",
          "description": "On one side.",
          "type": "string"
        }
      ]
    },
    "StudySides": {
      "description": "A value in mm for each limit the requirement has.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "lower": {
          "description": "For the lower limit. Absent when it is open.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "upper": {
          "description": "For the upper limit. Absent when it is open.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    },
    "StudyStatus": {
      "description": "How a worst case stands to a requirement.",
      "oneOf": [
        {
          "const": "met",
          "description": "Every limit is kept.",
          "type": "string"
        },
        {
          "const": "at_limit",
          "description": "A limit is reached and none is passed. This meets the requirement.",
          "type": "string"
        },
        {
          "const": "violated",
          "description": "A limit is passed.",
          "type": "string"
        },
        {
          "const": "open",
          "description": "No limit is given.",
          "type": "string"
        }
      ]
    },
    "StudyTarget": {
      "description": "The value aimed at.",
      "properties": {
        "distance": {
          "description": "Nominal value less target, in mm. It decides nothing.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "description": "The target in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "distance"
      ],
      "type": "object"
    },
    "StudyVarianceShare": {
      "description": "The share of a measure's variance that a variable or a shared effect makes.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The variable's name. Absent in the row of a shared effect.",
          "type": [
            "string",
            "null"
          ]
        },
        "share": {
          "description": "0 to 1. All shares add up to 1, or are 0 when nothing varies.",
          "format": "double",
          "type": "number"
        },
        "shared_effect": {
          "description": "The shared effect's name. Absent in the row of a variable.",
          "type": [
            "string",
            "null"
          ]
        },
        "variable": {
          "description": "The variable's id. What it shares with others is in the effect's share and not in this one.\nAbsent in the row of a shared effect.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "share"
      ],
      "type": "object"
    },
    "StudyViolation": {
      "description": "A limit of the requirement that the worst case passes.",
      "properties": {
        "actual": {
          "description": "The worst value on that side in mm.",
          "format": "double",
          "type": "number"
        },
        "by": {
          "description": "How far `actual` is past `required`, in mm, above 0.",
          "format": "double",
          "type": "number"
        },
        "causes": {
          "description": "The variables whose tolerance moves the measure towards this limit, the largest move first.\nEmpty when only the nominal value is wrong.",
          "items": {
            "$ref": "#/$defs/StudyCause"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "limit": {
          "$ref": "#/$defs/StudyLimit",
          "description": "Which limit."
        },
        "nominal_outside": {
          "description": "Whether the nominal value is past the limit too. Where every variable's limits enclose its\nnominal size, tighter tolerances alone cannot meet it then.",
          "type": "boolean"
        },
        "required": {
          "description": "The limit's value in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "limit",
        "required",
        "actual",
        "by",
        "nominal_outside",
        "causes"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`tolerance.study.evaluate`'s reply.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "measures": {
      "description": "The measures in the definition's order.",
      "items": {
        "$ref": "#/$defs/StudyMeasureReport"
      },
      "type": "array"
    },
    "name": {
      "description": "The definition's name. Absent when it has none.",
      "type": [
        "string",
        "null"
      ]
    },
    "processes": {
      "description": "The process used for each variable, in the definition's order.",
      "items": {
        "$ref": "#/$defs/StudyProcessReport"
      },
      "type": "array"
    },
    "satisfied": {
      "description": "Whether no measure is violated. True also when no limit is given.",
      "type": "boolean"
    }
  },
  "required": [
    "satisfied",
    "measures",
    "processes"
  ],
  "title": "ToleranceStudyReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
definition: {name?, variables: [{id, name?, nominal: {expression: "30 mm"|parameter|formula}, limits: {deviations: {lower, upper}}|{sizes: {lower, upper}}|"exact", process?, draw_number?: integer, for tolerance.study.simulate}] (1..=256), measures: [{id, name?, equation: {linear: [{variable: id, factor}] (1..=256), constant?: length}, requirement?: {lower?, upper?, target?}, reading?: diametral|radial}] (1..=64), default_process?, shared_effects?: [{name, std_dev, acts_on: [{variable: id, factor}]}], each part of the spread of the normal variables it acts on, planning_factor?: 1..=10}. process: {from_limits: {shape?: normal|uniform|triangular, sigma_level?: number (default 3), drift? | shift_share?: 0..=1}} (default) | {normal: {mean_offset?, std_dev | cp: number, drift?}} | {bounded: {shape?: uniform|triangular, lower, upper}} | "limits_only". Lengths are expressions with a unit. A positive factor opens the gap. Reaching a limit meets it. Refusals name the row or measure. → name?, satisfied, measures: [{id, name, reading?, nominal, worst_case: {lower, upper}, required: {lower?, upper?}, margins: {lower?, upper?}, target?: {value, distance}, status: met|at_limit|violated|open, violations: [{limit: lower|upper, required, actual, by, nominal_outside, causes: [{variable, name, at, size, shift}]}], contributions: [{variable, name, factor, nominal, size_at_lower, size_at_upper, to_lower, to_upper}], prediction?: {mean: {lower, upper}, drift?, std_dev, std_devs, range: {lower, upper}, all_normal, limits_only, variance_shares: [{variable, name, share} | {shared_effect, share}], effective_count?, expected_outside?: {below_ppm, above_ppm, outside_ppm}}, planning?: {factor, allowance, range: {lower, upper}, wider_than_worst_case}}], processes: [{variable, name, source: variable|study|default, from_limits, distribution?, mean?, drift?, std_dev?, ends?: {lower, upper}, outside_limits?: {below_ppm, above_ppm}}], in mm
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "tolerance.study.evaluate",
  "label": "Evaluate Tolerance Study",
  "panel": "",
  "params": "definition: {name?, variables: [{id, name?, nominal: {expression: \"30 mm\"|parameter|formula}, limits: {deviations: {lower, upper}}|{sizes: {lower, upper}}|\"exact\", process?, draw_number?: integer, for tolerance.study.simulate}] (1..=256), measures: [{id, name?, equation: {linear: [{variable: id, factor}] (1..=256), constant?: length}, requirement?: {lower?, upper?, target?}, reading?: diametral|radial}] (1..=64), default_process?, shared_effects?: [{name, std_dev, acts_on: [{variable: id, factor}]}], each part of the spread of the normal variables it acts on, planning_factor?: 1..=10}. process: {from_limits: {shape?: normal|uniform|triangular, sigma_level?: number (default 3), drift? | shift_share?: 0..=1}} (default) | {normal: {mean_offset?, std_dev | cp: number, drift?}} | {bounded: {shape?: uniform|triangular, lower, upper}} | \"limits_only\". Lengths are expressions with a unit. A positive factor opens the gap. Reaching a limit meets it. Refusals name the row or measure. → name?, satisfied, measures: [{id, name, reading?, nominal, worst_case: {lower, upper}, required: {lower?, upper?}, margins: {lower?, upper?}, target?: {value, distance}, status: met|at_limit|violated|open, violations: [{limit: lower|upper, required, actual, by, nominal_outside, causes: [{variable, name, at, size, shift}]}], contributions: [{variable, name, factor, nominal, size_at_lower, size_at_upper, to_lower, to_upper}], prediction?: {mean: {lower, upper}, drift?, std_dev, std_devs, range: {lower, upper}, all_normal, limits_only, variance_shares: [{variable, name, share} | {shared_effect, share}], effective_count?, expected_outside?: {below_ppm, above_ppm, outside_ppm}}, planning?: {factor, allowance, range: {lower, upper}, wider_than_worst_case}}], processes: [{variable, name, source: variable|study|default, from_limits, distribution?, mean?, drift?, std_dev?, ends?: {lower, upper}, outside_limits?: {below_ppm, above_ppm}}], in mm",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
