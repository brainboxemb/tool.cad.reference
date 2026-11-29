{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.origin.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.origin.md)

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/OriginX/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/OriginX/description ` | See value pair 2 | See value pair 2 |
| ` /allOf ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/OriginX/anyOf `

**0.45.0**

```json
[
  {
    "$ref": "#/$defs/WorldDirection"
  },
  {
    "minLength": 1,
    "type": "string"
  },
  {
    "properties": {
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/WorldPoint"
          },
          {
            "minLength": 1,
            "type": "string"
          }
        ]
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "$ref": "#/$defs/WorldDirection"
  },
  {
    "minLength": 1,
    "type": "string"
  },
  {
    "not": {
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
      ]
    },
    "properties": {
      "face": {
        "anyOf": [
          {
            "$ref": "#/$defs/WorldPoint"
          },
          {
            "minLength": 1,
            "type": "string"
          }
        ]
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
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
]
```

#### Value pair 2: ` /$defs/OriginX/description `

**0.45.0**

```json
"A direction [x, y, z] in world coordinates (for a point origin also {x, y, z}), a face's name, or {face: a point on a face of the origin's component, or its name}: a direction, the way to another hole's axis or a plane's normal."
```

**0.48.1**

```json
"A world direction, a face's name or {face}, or {reference: {type: construction, feature: id}} for a secondary construction axis on the origin's component. A two-point axis keeps the direction from its first point to its second. Point origins take only a direction."
```

#### Value pair 3: ` /allOf `

**0.45.0**

Not present.

**0.48.1**

```json
[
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
]
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
