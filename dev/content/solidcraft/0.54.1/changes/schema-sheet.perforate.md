{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sheet.perforate — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sheet.perforate.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sheet.perforate.md)

[Current command](../commands/sheet.perforate.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/PerforationCut ` | **Not present** | ` {"description": "annotate (the holes in the flat pattern, its DXF and the measured mass) or model (cut into the solid too), lower case.", "enum": ["annotate", "model"]} ` |
| ` /$defs/Profiles/anyOf ` | See value pair 2 | See value pair 2 |
| ` /description ` | See value pair 3 | See value pair 3 |
| ` /properties/cut ` | See value pair 4 | See value pair 4 |

#### Value pair 2: ` /$defs/Profiles/anyOf `

**0.53.0**

```json
[
  {
    "pattern": "^[Aa][Ll][Ll]$",
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "items": {
      "maximum": 18446744073709551615,
      "minimum": 0,
      "type": "integer"
    },
    "maxItems": 10000,
    "minItems": 1,
    "type": "array"
  },
  {
    "items": {
      "properties": {
        "point": {
          "$ref": "#/$defs/Point2"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    "maxItems": 10000,
    "minItems": 1,
    "type": "array"
  },
  {
    "items": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "minItems": 1,
          "type": "array"
        },
        {
          "properties": {
            "curves": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "items": {
                    "type": "string"
                  },
                  "minItems": 1,
                  "type": "array"
                }
              ]
            }
          },
          "required": [
            "curves"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "curves"
            ]
          },
          "properties": {
            "loops": {
              "items": {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  },
                  "outer": {
                    "type": "boolean"
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              "minItems": 1,
              "type": "array"
            }
          },
          "required": [
            "loops"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 10000,
    "minItems": 1,
    "not": {
      "items": {
        "required": [
          "point"
        ],
        "type": "object"
      }
    },
    "type": "array"
  },
  {
    "anyOf": [
      {
        "properties": {
          "type": {
            "enum": [
              "whole_boundaries"
            ]
          }
        },
        "required": [
          "type"
        ],
        "type": "object"
      },
      {
        "properties": {
          "links": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "text_regions"
            ]
          }
        },
        "required": [
          "type",
          "links"
        ],
        "type": "object"
      },
      {
        "properties": {
          "links": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "linked_faces"
            ]
          }
        },
        "required": [
          "type",
          "links"
        ],
        "type": "object"
      },
      {
        "properties": {
          "loops": {
            "items": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "curve": {
                    "type": "string"
                  },
                  "side": {
                    "enum": [
                      "inside",
                      "outside",
                      "left",
                      "right"
                    ]
                  }
                },
                "required": [
                  "curve",
                  "side"
                ],
                "type": "object"
              },
              "maxItems": 512,
              "minItems": 1,
              "type": "array"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array"
          },
          "type": {
            "enum": [
              "sided_curves"
            ]
          }
        },
        "required": [
          "type",
          "loops"
        ],
        "type": "object"
      },
      {
        "not": {
          "properties": {
            "type": {
              "enum": [
                "whole_boundaries"
              ]
            }
          },
          "required": [
            "type"
          ]
        },
        "properties": {
          "offset_boundaries": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          }
        },
        "required": [
          "offset_boundaries"
        ],
        "type": "object"
      },
      {
        "not": {
          "required": [
            "offset_boundaries"
          ]
        },
        "properties": {
          "associations": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "offset_boundaries"
            ]
          }
        },
        "required": [
          "type",
          "associations"
        ],
        "type": "object"
      }
    ],
    "description": "Internal selections written by the app."
  }
]
```

**0.54.1**

```json
[
  {
    "pattern": "^[Aa][Ll][Ll]$",
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "items": {
      "maximum": 18446744073709551615,
      "minimum": 0,
      "type": "integer"
    },
    "maxItems": 10000,
    "minItems": 1,
    "type": "array"
  },
  {
    "items": {
      "properties": {
        "point": {
          "$ref": "#/$defs/Point2"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    "maxItems": 10000,
    "minItems": 1,
    "type": "array"
  },
  {
    "items": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "minItems": 1,
          "type": "array"
        },
        {
          "properties": {
            "curves": {
              "anyOf": [
                {
                  "type": "string"
                },
                {
                  "items": {
                    "type": "string"
                  },
                  "minItems": 1,
                  "type": "array"
                }
              ]
            }
          },
          "required": [
            "curves"
          ],
          "type": "object"
        },
        {
          "not": {
            "required": [
              "curves"
            ]
          },
          "properties": {
            "loops": {
              "items": {
                "properties": {
                  "curves": {
                    "anyOf": [
                      {
                        "type": "string"
                      },
                      {
                        "items": {
                          "type": "string"
                        },
                        "minItems": 1,
                        "type": "array"
                      }
                    ]
                  },
                  "outer": {
                    "type": "boolean"
                  }
                },
                "required": [
                  "curves"
                ],
                "type": "object"
              },
              "minItems": 1,
              "type": "array"
            }
          },
          "required": [
            "loops"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 10000,
    "minItems": 1,
    "not": {
      "items": {
        "required": [
          "point"
        ],
        "type": "object"
      }
    },
    "type": "array"
  },
  {
    "anyOf": [
      {
        "properties": {
          "type": {
            "enum": [
              "whole_boundaries"
            ]
          }
        },
        "required": [
          "type"
        ],
        "type": "object"
      },
      {
        "properties": {
          "links": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "text_regions"
            ]
          }
        },
        "required": [
          "type",
          "links"
        ],
        "type": "object"
      },
      {
        "properties": {
          "links": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "linked_faces"
            ]
          }
        },
        "required": [
          "type",
          "links"
        ],
        "type": "object"
      },
      {
        "properties": {
          "loops": {
            "items": {
              "items": {
                "additionalProperties": false,
                "properties": {
                  "curve": {
                    "type": "string"
                  },
                  "side": {
                    "enum": [
                      "inside",
                      "outside",
                      "left",
                      "right",
                      "both"
                    ]
                  }
                },
                "required": [
                  "curve",
                  "side"
                ],
                "type": "object"
              },
              "maxItems": 512,
              "minItems": 1,
              "type": "array"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array"
          },
          "type": {
            "enum": [
              "sided_curves"
            ]
          }
        },
        "required": [
          "type",
          "loops"
        ],
        "type": "object"
      },
      {
        "not": {
          "properties": {
            "type": {
              "enum": [
                "whole_boundaries"
              ]
            }
          },
          "required": [
            "type"
          ]
        },
        "properties": {
          "offset_boundaries": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          }
        },
        "required": [
          "offset_boundaries"
        ],
        "type": "object"
      },
      {
        "not": {
          "required": [
            "offset_boundaries"
          ]
        },
        "properties": {
          "associations": {
            "items": {
              "maxLength": 512,
              "minLength": 1,
              "type": "string"
            },
            "maxItems": 128,
            "minItems": 1,
            "type": "array",
            "uniqueItems": true
          },
          "type": {
            "enum": [
              "offset_boundaries"
            ]
          }
        },
        "required": [
          "type",
          "associations"
        ],
        "type": "object"
      }
    ],
    "description": "Internal selections written by the app."
  }
]
```

#### Value pair 3: ` /description `

**0.53.0**

```json
"Add a field of round perforations over a whole flat sheet, or inside a sketch's outline: holes\nin the flat pattern, the DXF (layer PERFORATION) and the measured volume, not cut into the\nsolid. `participants` changes nothing."
```

**0.54.1**

```json
"Add a field of round perforations over a whole flat sheet, or inside a sketch's outline: holes\nin the flat pattern, the DXF (layer PERFORATION) and the measured volume, and with `cut: model`\nin the solid too. `participants` changes nothing."
```

#### Value pair 4: ` /properties/cut `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/PerforationCut"
    },
    {
      "type": "null"
    }
  ],
  "description": "`model`: the holes are cut into the solid too, each that lies on a flat panel clear of every\nbend, so interference, STEP and the 3D view see them; it needs a margin of at least\n0.01 mm. Default `annotate`: the flat pattern, its DXF and the measured mass only."
}
```

Native metadata comparison only; runtime compatibility is not verified.
