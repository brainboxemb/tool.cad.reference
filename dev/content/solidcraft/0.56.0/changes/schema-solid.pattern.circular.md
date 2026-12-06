{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.pattern.circular.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.pattern.circular.md)

[Current command](../commands/solid.pattern.circular.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/occurrences ` | **Not present** | ` {"default": null, "description": "Exact component placement paths from the root to place again.", "items": {"items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"}, "type": ["array", "null"]} ` |
| ` /properties/skip ` | See value pair 2 | See value pair 2 |
| ` /properties/skip_members ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/skip `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Entire placements to omit, using public instance numbers (2 is the first copy) or saved placement steps.",
  "items": {
    "anyOf": [
      {
        "maximum": 10000,
        "minimum": 2,
        "type": "integer"
      },
      {
        "items": {
          "maxItems": 3,
          "minItems": 3,
          "not": {
            "prefixItems": [
              {},
              {
                "enum": [
                  0
                ]
              },
              {
                "enum": [
                  0
                ]
              }
            ]
          },
          "prefixItems": [
            {
              "minimum": 1,
              "type": "integer"
            },
            {
              "maximum": 9999,
              "minimum": 0,
              "type": "integer"
            },
            {
              "maximum": 9999,
              "minimum": 0,
              "type": "integer"
            }
          ],
          "type": "array"
        },
        "maxItems": 9,
        "minItems": 1,
        "prefixItems": [
          {
            "maxItems": 3,
            "minItems": 3,
            "not": {
              "prefixItems": [
                {},
                {
                  "enum": [
                    0
                  ]
                },
                {
                  "enum": [
                    0
                  ]
                }
              ]
            },
            "prefixItems": [
              {
                "enum": [
                  0
                ]
              },
              {
                "maximum": 9999,
                "minimum": 0,
                "type": "integer"
              },
              {
                "maximum": 9999,
                "minimum": 0,
                "type": "integer"
              }
            ],
            "type": "array"
          }
        ],
        "type": "array"
      }
    ]
  },
  "maxItems": 10000,
  "type": "array"
}
```

#### Value pair 3: ` /properties/skip_members `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Individually omitted copies as [instance, source feature name or ID, zero-based member].\nThe original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0.\nSaved placement steps and stable member identities can be sent back unchanged.",
  "items": {
    "maxItems": 3,
    "minItems": 3,
    "prefixItems": [
      {
        "anyOf": [
          {
            "maximum": 10000,
            "minimum": 2,
            "type": "integer"
          },
          {
            "items": {
              "maxItems": 3,
              "minItems": 3,
              "not": {
                "prefixItems": [
                  {},
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "enum": [
                      0
                    ]
                  }
                ]
              },
              "prefixItems": [
                {
                  "minimum": 1,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                }
              ],
              "type": "array"
            },
            "maxItems": 9,
            "minItems": 1,
            "prefixItems": [
              {
                "maxItems": 3,
                "minItems": 3,
                "not": {
                  "prefixItems": [
                    {},
                    {
                      "enum": [
                        0
                      ]
                    },
                    {
                      "enum": [
                        0
                      ]
                    }
                  ]
                },
                "prefixItems": [
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  }
                ],
                "type": "array"
              }
            ],
            "type": "array"
          }
        ]
      },
      {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "type": "string"
          }
        ]
      },
      {
        "anyOf": [
          {
            "maximum": 99999,
            "minimum": 0,
            "type": "integer"
          },
          {
            "additionalProperties": false,
            "properties": {
              "type": {
                "enum": [
                  "single"
                ]
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "point": {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "sketch_point"
                ]
              }
            },
            "required": [
              "sketch",
              "point",
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "curves": {
                "items": {
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                "maxItems": 10000,
                "minItems": 1,
                "type": "array"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "profile"
                ]
              }
            },
            "required": [
              "sketch",
              "curves",
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "body": {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              },
              "path": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              },
              "type": {
                "enum": [
                  "body"
                ]
              }
            },
            "required": [
              "body",
              "path",
              "type"
            ],
            "type": "object"
          }
        ]
      }
    ],
    "type": "array"
  },
  "maxItems": 100000,
  "type": "array"
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.54.1**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
          "null"
        ]
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "description": "With `components`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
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
      "occurrences"
    ],
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
          "null"
        ]
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "note": {
        "description": "An informational message when a hole's start moved to the first face.",
        "type": [
          "string",
          "null"
        ]
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "description": "/// With `components` or `occurrences`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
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
      "occurrences"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
