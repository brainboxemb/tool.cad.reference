{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "joint.origin — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-joint.origin.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/joint.origin.md)

[Current command](../commands/joint.origin.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/BetweenFacesSnap ` | See value pair 1 | See value pair 1 |
| ` /$defs/IdOrName ` | **Not present** | ` {"description": "A feature's id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /allOf ` | See value pair 3 | See value pair 3 |
| ` /anyOf ` | ` [{"required": ["face"]}, {"required": ["circle"]}, {"required": ["edge"]}, {"required": ["point"]}, {"required": ["plane"]}, {"required": ["axis"]}, {"required": ["frame"]}] ` | ` [{"required": ["face"]}, {"required": ["circle"]}, {"required": ["edge"]}, {"required": ["point"]}, {"required": ["sketch"]}, {"required": ["plane"]}, {"required": ["axis"]}, {"required": ["frame"]}, {"required": ["faces"]}] ` |
| ` /properties/curve ` | **Not present** | `` {"description": "With `sketch`: a circle, arc or ellipse curve id whose centre the origin snaps to.", "type": ["string", "null"]} `` |
| ` /properties/face/description ` | `` "The centre of a planar face: a point on it, or its name. The first of `face` and `circle`\ngiven by name wins; then the first given as a point of `face`, `circle`, `edge` and `point`." `` | `` "The centre of a planar face, or a round end of a round face: a point on it, or its name.\nThe first of `face` and `circle` given by name wins; then the first given as a point of\n`face`, `circle`, `edge` and `point`." `` |
| ` /properties/faces ` | See value pair 7 | See value pair 7 |
| ` /properties/point/$ref ` | ` "#/$defs/WorldPoint" ` | ` "#/$defs/OriginFace" ` |
| ` /properties/point/description ` | `` "A point: the frame's origin there, z along `z` (default: the world's z), x along `x`." `` | `` "A point: the frame's origin there, z along `z` (default: the world's z), x along `x`; or\nwith `sketch`, a sketch point id (e.g. `c1.center`, `p1`, `origin`)." `` |
| ` /properties/sketch ` | **Not present** | `` {"$ref": "#/$defs/IdOrName", "description": "A sketch on the component, by id or name, paired with `point` (a point id or\n`<curve>.center`) or `curve` (a circle, arc or ellipse id)."} `` |
| ` /properties/snap ` | See value pair 11 | See value pair 11 |

#### Value pair 1: ` /$defs/BetweenFacesSnap `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "minLength": 1,
      "type": "string"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "faces"
            ]
          },
          {
            "required": [
              "snap"
            ]
          }
        ]
      },
      "type": "object"
    }
  ],
  "description": "A snap reference on the same occurrence whose resolved point is projected onto the midplane between `faces`: a named joint origin or an origin object (face, circle, edge, point, sketch, plane, axis or frame), not another `faces`."
}
```

#### Value pair 3: ` /allOf `

**0.50.0**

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

**0.52.0**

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
]
```

#### Value pair 7: ` /properties/faces `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the\nmidplane, independent of their order. Do not also give another reference, `x` or `z`.",
  "items": {
    "$ref": "#/$defs/WorldPoint"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": "array"
}
```

#### Value pair 11: ` /properties/snap `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/BetweenFacesSnap"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is\nprojected onto the midplane between the two faces (a hole circle, face, edge, point,\nsketch point, plane, axis, frame, or named origin — not another `faces`)."
}
```

Native metadata comparison only; runtime compatibility is not verified.
