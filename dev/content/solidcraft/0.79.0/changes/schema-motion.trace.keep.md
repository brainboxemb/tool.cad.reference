{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "motion.trace.keep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-motion.trace.keep.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/motion.trace.keep.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/JointOrigin/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/JointOrigin/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/JointOrigin/anyOf `

**0.77.0**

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
                      "sketch"
                    ]
                  },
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
      },
      {
        "anyOf": [
          {
            "not": {
              "required": [
                "faces"
              ]
            },
            "properties": {
              "snap": {
                "type": "null"
              }
            }
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "face"
                  ]
                },
                {
                  "required": [
                    "circle"
                  ]
                },
                {
                  "required": [
                    "edge"
                  ]
                },
                {
                  "required": [
                    "point"
                  ]
                },
                {
                  "required": [
                    "frame"
                  ]
                },
                {
                  "required": [
                    "plane"
                  ]
                },
                {
                  "required": [
                    "axis"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                },
                {
                  "required": [
                    "curve"
                  ]
                },
                {
                  "required": [
                    "end"
                  ]
                }
              ]
            },
            "properties": {
              "x": {
                "type": "null"
              },
              "z": {
                "type": "null"
              }
            },
            "required": [
              "faces"
            ]
          }
        ]
      }
    ],
    "properties": {
      "faces": {
        "items": {
          "$ref": "#/$defs/WorldPoint"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "snap": {
        "anyOf": [
          {
            "$ref": "#/$defs/BetweenFacesSnap"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "type": "object"
  }
]
```

**0.79.0**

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
                      "sketch"
                    ]
                  },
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
      },
      {
        "anyOf": [
          {
            "not": {
              "required": [
                "faces"
              ]
            },
            "properties": {
              "snap": {
                "type": "null"
              }
            }
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "face"
                  ]
                },
                {
                  "required": [
                    "circle"
                  ]
                },
                {
                  "required": [
                    "edge"
                  ]
                },
                {
                  "required": [
                    "point"
                  ]
                },
                {
                  "required": [
                    "frame"
                  ]
                },
                {
                  "required": [
                    "plane"
                  ]
                },
                {
                  "required": [
                    "axis"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                },
                {
                  "required": [
                    "curve"
                  ]
                },
                {
                  "required": [
                    "end"
                  ]
                }
              ]
            },
            "properties": {
              "x": {
                "type": "null"
              },
              "z": {
                "type": "null"
              }
            },
            "required": [
              "faces"
            ]
          }
        ]
      }
    ],
    "properties": {
      "faces": {
        "items": {
          "$ref": "#/$defs/WorldPoint"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "past_chamfer": {
        "default": false,
        "type": "boolean"
      },
      "snap": {
        "anyOf": [
          {
            "$ref": "#/$defs/BetweenFacesSnap"
          },
          {
            "type": "null"
          }
        ]
      }
    },
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/JointOrigin/description `

**0.77.0**

```json
"A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, on?, corner?, with `faces` (two world points on one occurrence, plus optional `snap` projected onto their midplane), or with a frame {origin, z, x?}."
```

**0.79.0**

```json
"A joint origin, as joint.create takes a side: a joint origin's name, or an object with occurrence and face, circle, edge or point (world coordinates, or a face's name), with path?, z?, x?, end?, past_chamfer?, on?, corner?, with `faces` (two world points on one occurrence, plus optional `snap` projected onto their midplane), or with a frame {origin, z, x?}."
```

Native metadata comparison only; runtime compatibility is not verified.
