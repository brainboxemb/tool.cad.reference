{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.edit.md)

[Current command](../commands/joint.edit.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/JointOrigin/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SecondaryAlignment ` | See value pair 2 | See value pair 2 |
| ` /properties/a_alignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SecondaryAlignment"}, {"type": "null"}], "default": null, "description": "Secondary reference on side a; null clears it, omission keeps it."} ` |
| ` /properties/b_alignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SecondaryAlignment"}, {"type": "null"}], "default": null, "description": "Secondary reference on side b; null clears it, omission keeps it."} ` |
| ` /properties/offset_x/description ` | ` "The lateral offset along a's frame x, in mm or a length expression evaluated once." ` | ` "The lateral offset along a's frame x, in mm or an expression the joint follows." ` |
| ` /properties/offset_y/description ` | ` "The lateral offset along a's frame y, in mm or a length expression evaluated once." ` | ` "The lateral offset along a's frame y, in mm or an expression the joint follows." ` |

#### Value pair 1: ` /$defs/JointOrigin/anyOf `

**0.45.0**

```json
[
  {
    "minLength": 1,
    "type": "string"
  },
  {
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "minLength": 1,
    "type": "string"
  },
  {
    "allOf": [
      {
        "anyOf": [
          {
            "not": {
              "properties": {
                "x": {
                  "anyOf": [
                    {
                      "required": [
                        "reference"
                      ]
                    },
                    {
                      "required": [
                        "planar_face"
                      ]
                    }
                  ],
                  "type": "object"
                }
              },
              "required": [
                "x"
              ],
              "type": "object"
            }
          },
          {
            "allOf": [
              {
                "properties": {
                  "x": {
                    "anyOf": [
                      {
                        "additionalProperties": false,
                        "properties": {
                          "reference": {
                            "anyOf": [
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "name": {
                                    "maxLength": 512,
                                    "minLength": 1,
                                    "type": "string"
                                  },
                                  "type": {
                                    "enum": [
                                      "edge"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "name"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "name": {
                                    "maxLength": 512,
                                    "minLength": 1,
                                    "type": "string"
                                  },
                                  "type": {
                                    "enum": [
                                      "cylinder"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "name"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "end": {
                                    "maxLength": 512,
                                    "minLength": 1,
                                    "type": "string"
                                  },
                                  "name": {
                                    "maxLength": 512,
                                    "minLength": 1,
                                    "type": "string"
                                  },
                                  "type": {
                                    "enum": [
                                      "circle_center"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "name",
                                  "end"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "feature": {
                                    "minimum": 1,
                                    "type": "integer"
                                  },
                                  "type": {
                                    "enum": [
                                      "construction"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "feature"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "feature": {
                                    "minimum": 1,
                                    "type": "integer"
                                  },
                                  "type": {
                                    "enum": [
                                      "construction_plane"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "feature"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "curve": {
                                    "maxLength": 512,
                                    "minLength": 1,
                                    "type": "string"
                                  },
                                  "sketch": {
                                    "minimum": 1,
                                    "type": "integer"
                                  },
                                  "type": {
                                    "enum": [
                                      "sketch_line"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "sketch",
                                  "curve"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "axis": {
                                    "enum": [
                                      "X",
                                      "Y",
                                      "Z"
                                    ]
                                  },
                                  "type": {
                                    "enum": [
                                      "origin_axis"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "axis"
                                ],
                                "type": "object"
                              },
                              {
                                "additionalProperties": false,
                                "properties": {
                                  "plane": {
                                    "enum": [
                                      "XY",
                                      "XZ",
                                      "YZ"
                                    ]
                                  },
                                  "type": {
                                    "enum": [
                                      "origin_plane"
                                    ]
                                  }
                                },
                                "required": [
                                  "type",
                                  "plane"
                                ],
                                "type": "object"
                              }
                            ]
                          },
                          "reverse": {
                            "type": "boolean"
                          }
                        },
                        "required": [
                          "reference"
                        ],
                        "type": "object"
                      },
                      {
                        "additionalProperties": false,
                        "properties": {
                          "planar_face": {
                            "maxLength": 512,
                            "minLength": 1,
                            "type": "string"
                          },
                          "reverse": {
                            "type": "boolean"
                          }
                        },
                        "required": [
                          "planar_face"
                        ],
                        "type": "object"
                      }
                    ]
                  }
                }
              },
              {
                "anyOf": [
                  {
                    "required": [
                      "plane"
                    ]
                  },
                  {
                    "not": {
                      "anyOf": [
                        {
                          "required": [
                            "edge"
                          ]
                        },
                        {
                          "required": [
                            "point"
                          ]
                        }
                      ]
                    },
                    "required": [
                      "axis"
                    ]
                  },
                  {
                    "properties": {
                      "face": {
                        "anyOf": [
                          {
                            "items": {
                              "type": "number"
                            },
                            "maxItems": 3,
                            "minItems": 3,
                            "type": "array"
                          },
                          {
                            "properties": {
                              "x": {
                                "type": "number"
                              },
                              "y": {
                                "type": "number"
                              },
                              "z": {
                                "type": "number"
                              }
                            },
                            "required": [
                              "x",
                              "y",
                              "z"
                            ],
                            "type": "object"
                          },
                          {
                            "type": "string"
                          }
                        ]
                      }
                    },
                    "required": [
                      "face"
                    ]
                  },
                  {
                    "properties": {
                      "circle": {
                        "anyOf": [
                          {
                            "items": {
                              "type": "number"
                            },
                            "maxItems": 3,
                            "minItems": 3,
                            "type": "array"
                          },
                          {
                            "properties": {
                              "x": {
                                "type": "number"
                              },
                              "y": {
                                "type": "number"
                              },
                              "z": {
                                "type": "number"
                              }
                            },
                            "required": [
                              "x",
                              "y",
                              "z"
                            ],
                            "type": "object"
                          },
                          {
                            "type": "string"
                          }
                        ]
                      }
                    },
                    "required": [
                      "circle"
                    ]
                  }
                ]
              }
            ]
          }
        ]
      }
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/SecondaryAlignment `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "type": "null"
    },
    {
      "additionalProperties": false,
      "properties": {
        "face": {
          "maxLength": 512,
          "minLength": 1,
          "type": "string"
        },
        "occurrence": {
          "anyOf": [
            {
              "minimum": 0,
              "type": "integer"
            },
            {
              "minLength": 1,
              "type": "string"
            }
          ]
        },
        "reverse": {
          "type": "boolean"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "occurrence": {
          "anyOf": [
            {
              "minimum": 0,
              "type": "integer"
            },
            {
              "minLength": 1,
              "type": "string"
            }
          ]
        },
        "reference": {
          "anyOf": [
            {
              "additionalProperties": false,
              "properties": {
                "name": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "edge"
                  ]
                }
              },
              "required": [
                "type",
                "name"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "name": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "cylinder"
                  ]
                }
              },
              "required": [
                "type",
                "name"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "name": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "type": {
                  "enum": [
                    "circle_center"
                  ]
                }
              },
              "required": [
                "type",
                "name",
                "end"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "feature": {
                  "minimum": 1,
                  "type": "integer"
                },
                "type": {
                  "enum": [
                    "construction"
                  ]
                }
              },
              "required": [
                "type",
                "feature"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "feature": {
                  "minimum": 1,
                  "type": "integer"
                },
                "type": {
                  "enum": [
                    "construction_plane"
                  ]
                }
              },
              "required": [
                "type",
                "feature"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "curve": {
                  "maxLength": 512,
                  "minLength": 1,
                  "type": "string"
                },
                "sketch": {
                  "minimum": 1,
                  "type": "integer"
                },
                "type": {
                  "enum": [
                    "sketch_line"
                  ]
                }
              },
              "required": [
                "type",
                "sketch",
                "curve"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "axis": {
                  "enum": [
                    "X",
                    "Y",
                    "Z"
                  ]
                },
                "type": {
                  "enum": [
                    "origin_axis"
                  ]
                }
              },
              "required": [
                "type",
                "axis"
              ],
              "type": "object"
            },
            {
              "additionalProperties": false,
              "properties": {
                "plane": {
                  "enum": [
                    "XY",
                    "XZ",
                    "YZ"
                  ]
                },
                "type": {
                  "enum": [
                    "origin_plane"
                  ]
                }
              },
              "required": [
                "type",
                "plane"
              ],
              "type": "object"
            }
          ]
        },
        "reverse": {
          "type": "boolean"
        }
      },
      "required": [
        "reference"
      ],
      "type": "object"
    }
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/JointProblem/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/OccurrenceDof/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
