{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "tolerance.study.evaluate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-tolerance.study.evaluate.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/tolerance.study.evaluate.md)

## Native metadata

```json
{
  "input": {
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
  },
  "output": {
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
