{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.revolve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.revolve.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.revolve.md)

[Current command](../commands/surface.revolve.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Profiles/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/RevolveAxis/anyOf ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/Direction3 `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/Profiles/anyOf `

**0.52.0**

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

#### Value pair 3: ` /$defs/RevolveAxis/anyOf `

**0.52.0**

```json
[
  {
    "type": "string"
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
            "face"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "enum": [
          "x",
          "y"
        ]
      },
      "type": {
        "enum": [
          "sketch_axis"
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
    "not": {
      "anyOf": [
        {
          "required": [
            "edge"
          ]
        },
        {
          "required": [
            "face"
          ]
        }
      ]
    },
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
          "world"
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
    "not": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "face"
              ]
            }
          ]
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName"
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "face"
              ]
            }
          ]
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "dir": {
        "$ref": "#/$defs/Point3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "dir"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "properties": {
      "type": {
        "enum": [
          "edge",
          "face"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  }
]
```

**0.53.0**

```json
[
  {
    "type": "string"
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
            "face"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "enum": [
          "x",
          "y"
        ]
      },
      "type": {
        "enum": [
          "sketch_axis"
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
    "not": {
      "anyOf": [
        {
          "required": [
            "edge"
          ]
        },
        {
          "required": [
            "face"
          ]
        }
      ]
    },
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
          "world"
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
    "not": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "face"
              ]
            }
          ]
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName"
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "face"
              ]
            }
          ]
        },
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "dir": {
        "$ref": "#/$defs/Direction3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "dir"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "properties": {
      "type": {
        "enum": [
          "edge",
          "face"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
