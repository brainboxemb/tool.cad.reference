{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "tolerance.study.simulate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-tolerance.study.simulate.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/tolerance.study.simulate.md)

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
    "description": "`tolerance.study.simulate`: draws parts from their processes, builds the measures from them and counts how the attempts end. The same request gives the same reply.",
    "properties": {
      "confidence": {
        "default": null,
        "description": "Confidence of `failed_ppm_at_least` and `failed_ppm_at_most`, 0.8 to 0.999999. Default: 0.95.",
        "format": "double",
        "maximum": 0.999999,
        "minimum": 0.8,
        "type": [
          "number",
          "null"
        ]
      },
      "definition": {
        "$ref": "#/$defs/StudyDefinition",
        "description": "The study to simulate, as `tolerance.study.evaluate` takes it. Nothing is saved. A variable that\na measure uses cannot have the process `limits_only`: limits alone do not say how parts vary."
      },
      "seed": {
        "default": null,
        "description": "Picks the random parts. Default: 42. The same seed gives the same parts.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "trials": {
        "default": null,
        "description": "Attempts to build the assembly. Default: 10000. A very large study takes fewer than 500000;\nthe refusal says how many.",
        "format": "uint64",
        "maximum": 500000,
        "minimum": 1,
        "type": [
          "integer",
          "null"
        ]
      }
    },
    "required": [
      "definition"
    ],
    "title": "ToleranceSimulationParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SimulationCounts": {
        "description": "How attempts ended. Each attempt is counted once.",
        "properties": {
          "failed_ppm_at_least": {
            "description": "Lower end of the true failure rate in a million, with the reply's `confidence`. It covers\nchance only, not a wrong process.",
            "format": "double",
            "type": "number"
          },
          "failed_ppm_at_most": {
            "description": "Upper end of the true failure rate in a million. Above 0 even when no attempt failed.",
            "format": "double",
            "type": "number"
          },
          "failed_ppm_max": {
            "description": "Failed attempts in a million attempts, if every unsolved one failed.",
            "format": "double",
            "type": "number"
          },
          "failed_ppm_min": {
            "description": "Failed attempts (`outside` and `not_assembled`) in a million attempts.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "good": {
            "description": "Built, and within the requirement.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "good_percent_max": {
            "description": "Good attempts in percent of all attempts, if every unsolved one was good.",
            "format": "double",
            "type": "number"
          },
          "good_percent_min": {
            "description": "Good attempts in percent of all attempts, if every unsolved one failed.",
            "format": "double",
            "type": "number"
          },
          "good_percent_of_solved": {
            "description": "Good attempts in percent of those that were solved. Absent when none was.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "not_assembled": {
            "description": "The parts did not go together.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "one_sided": {
            "description": "Whether one end has the whole confidence, because the other is certain: with no failure the\nlower end is 0. Otherwise each end has half of the doubt. As this is chosen after counting,\nthe range holds the true rate a little less often than `confidence` says: at 300 in a million,\n10000 trials and 0.95 in 93.8 % of runs.",
            "type": "boolean"
          },
          "outside": {
            "description": "Built, and outside the requirement.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "unsolved": {
            "description": "The calculation found no answer: neither good nor failed.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "good",
          "outside",
          "not_assembled",
          "unsolved",
          "good_percent_min",
          "good_percent_max",
          "failed_ppm_min",
          "failed_ppm_max",
          "failed_ppm_at_least",
          "failed_ppm_at_most",
          "one_sided"
        ],
        "type": "object"
      },
      "SimulationMeasureReport": {
        "description": "The attempts at one measure.",
        "properties": {
          "above": {
            "description": "Of `counts.outside`: above the requirement's upper limit.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "below": {
            "description": "Of `counts.outside`: below the requirement's lower limit.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "counts": {
            "$ref": "#/$defs/SimulationCounts",
            "description": "How its attempts ended."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Its id.",
            "type": "string"
          },
          "name": {
            "description": "Its name.",
            "type": "string"
          },
          "required": {
            "$ref": "#/$defs/StudySides",
            "description": "The limits it was checked against, in mm. With none every built value is good."
          },
          "values": {
            "anyOf": [
              {
                "$ref": "#/$defs/SimulationValues"
              },
              {
                "type": "null"
              }
            ],
            "description": "Absent when no attempt could be built."
          }
        },
        "required": [
          "id",
          "name",
          "required",
          "counts",
          "below",
          "above"
        ],
        "type": "object"
      },
      "SimulationValues": {
        "description": "The values a measure took, good or not, in mm.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max": {
            "description": "Largest seen. Not a limit.",
            "format": "double",
            "type": "number"
          },
          "mean": {
            "description": "Mean.",
            "format": "double",
            "type": "number"
          },
          "min": {
            "description": "Smallest seen. Not a limit: more attempts may go further.",
            "format": "double",
            "type": "number"
          },
          "p01": {
            "description": "1 % of the values are below.",
            "format": "double",
            "type": "number"
          },
          "p05": {
            "description": "5 % of the values are below.",
            "format": "double",
            "type": "number"
          },
          "p50": {
            "description": "50 % of the values are below.",
            "format": "double",
            "type": "number"
          },
          "p95": {
            "description": "95 % of the values are below.",
            "format": "double",
            "type": "number"
          },
          "p99": {
            "description": "99 % of the values are below.",
            "format": "double",
            "type": "number"
          },
          "std_dev": {
            "description": "Standard deviation of the sample.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "mean",
          "std_dev",
          "min",
          "max",
          "p01",
          "p05",
          "p50",
          "p95",
          "p99"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`tolerance.study.simulate`'s reply. A cancelled run is refused and has none.",
    "properties": {
      "assembly": {
        "$ref": "#/$defs/SimulationCounts",
        "description": "Whole assemblies: good when every measure is. One that fails two counts once.\nOne that failed for certain counts as failed even if another of its measures is unsolved."
      },
      "completed": {
        "description": "Attempts made. The same: a cancelled run has no reply.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "confidence": {
        "description": "The confidence used.",
        "format": "double",
        "type": "number"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "generator": {
        "description": "Names how parts are drawn. The same seed repeats a run only with the same generator.",
        "type": "string"
      },
      "measures": {
        "description": "The measures in the definition's order.",
        "items": {
          "$ref": "#/$defs/SimulationMeasureReport"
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
      "seed": {
        "description": "The seed used.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "trials": {
        "description": "Attempts asked for.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "trials",
      "completed",
      "seed",
      "generator",
      "confidence",
      "assembly",
      "measures",
      "processes"
    ],
    "title": "ToleranceSimulationReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
