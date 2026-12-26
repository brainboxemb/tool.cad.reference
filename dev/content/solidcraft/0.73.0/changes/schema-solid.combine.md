{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.combine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.combine.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.combine.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureRefListNonEmpty ` | See value pair 1 | See value pair 1 |
| ` /$defs/JointOriginArg/anyOf ` | See value pair 2 | See value pair 2 |
| ` /anyOf ` | **Not present** | ` [{"required": ["tools"]}, {"required": ["tool_features"]}] ` |
| ` /properties/tool_features ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/FeatureRefListNonEmpty"}, {"type": "null"}], "description": "Upstream features whose live created bodies are dynamically combined as tools."} ` |
| ` /required ` | ` ["target", "tools"] ` | ` ["target"] ` |

#### Value pair 1: ` /$defs/FeatureRefListNonEmpty `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    {
      "items": {
        "description": "A feature by id (a whole number) or by name.",
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  ],
  "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
}
```

#### Value pair 2: ` /$defs/JointOriginArg/anyOf `

**0.61.0**

```json
[
  {
    "description": "The name of a joint origin.",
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
      "axis": {
        "anyOf": [
          {
            "minLength": 1,
            "type": "string"
          },
          {
            "type": "object"
          }
        ],
        "description": "The axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
      },
      "body": {
        "description": "The body a face name is on.",
        "type": "string"
      },
      "circle": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          }
        ],
        "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name."
      },
      "corner": {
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
          }
        ],
        "description": "An edge origin: a point near one end of the edge, for the corner there."
      },
      "curve": {
        "description": "With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to.",
        "minLength": 1,
        "type": "string"
      },
      "edge": {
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
          }
        ],
        "description": "A point [x, y, z] on an edge of a planar face."
      },
      "end": {
        "description": "A circle's end: the name of the face across its rim there.",
        "type": "string"
      },
      "face": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          }
        ],
        "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name."
      },
      "faces": {
        "allOf": [
          {
            "items": {
              "$ref": "#/$defs/WorldPoint"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        ],
        "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z."
      },
      "frame": {
        "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
        "type": "object"
      },
      "occurrence": {
        "description": "The occurrence the origin is on, by id or name. Default: found from the point, or the named face's or sketch's component.",
        "type": [
          "number",
          "string"
        ]
      },
      "on": {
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
          }
        ],
        "description": "An edge origin: a point on the face to use."
      },
      "path": {
        "anyOf": [
          {
            "$ref": "#/$defs/OccurrencePath"
          },
          {
            "type": "null"
          }
        ],
        "description": "The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once."
      },
      "plane": {
        "anyOf": [
          {
            "minLength": 1,
            "type": "string"
          },
          {
            "type": "object"
          }
        ],
        "description": "The plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
      },
      "point": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "minLength": 1,
            "type": "string"
          }
        ],
        "description": "A point [x, y, z], or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\")."
      },
      "sketch": {
        "description": "A sketch on the component, by id or name, paired with point or curve.",
        "type": [
          "number",
          "string"
        ]
      },
      "snap": {
        "allOf": [
          {
            "anyOf": [
              {
                "$ref": "#/$defs/BetweenFacesSnap"
              },
              {
                "type": "null"
              }
            ]
          }
        ],
        "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane."
      },
      "x": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          },
          {
            "type": "object"
          },
          {
            "type": "null"
          }
        ],
        "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}. Null is omitted."
      },
      "z": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "null"
          }
        ],
        "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal. Null is omitted."
      }
    },
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
    "description": "The name of a joint origin.",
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
      "axis": {
        "anyOf": [
          {
            "minLength": 1,
            "type": "string"
          },
          {
            "type": "object"
          }
        ],
        "description": "The axis to sit on: \"X\", \"Y\" or \"Z\", \"o:<ids>/origin/<item>\" (a placement's origin axis), a construction axis's name, or an axis definition object."
      },
      "body": {
        "description": "The body the origin is on, by its name as model.bodies lists it: the origin goes on that body's placement, even where another part is as near the point (a copy's name says which copy; the body's own name, its placement nearest the point). With occurrence or path: a body of that placement. Also the body a face name is on.",
        "type": "string"
      },
      "circle": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          }
        ],
        "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name."
      },
      "corner": {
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
          }
        ],
        "description": "An edge origin: a point near one end of the edge, for the corner there."
      },
      "curve": {
        "description": "With sketch: a circle, arc or ellipse curve id whose centre the origin snaps to.",
        "minLength": 1,
        "type": "string"
      },
      "edge": {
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
          }
        ],
        "description": "A point [x, y, z] on an edge of a planar face."
      },
      "end": {
        "description": "A circle's end: the name of the face across its rim there.",
        "type": "string"
      },
      "face": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          }
        ],
        "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name."
      },
      "faces": {
        "allOf": [
          {
            "items": {
              "$ref": "#/$defs/WorldPoint"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        ],
        "description": "Two distinct parallel planar faces of one occurrence, a world point on each. Defines the midplane, independent of their order. Do not also give another reference, x or z."
      },
      "frame": {
        "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
        "type": "object"
      },
      "occurrence": {
        "description": "The occurrence the origin is on, by id or name. Default: the placement of `body`, else found from the point, or the named face's or sketch's component.",
        "type": [
          "number",
          "string"
        ]
      },
      "on": {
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
          }
        ],
        "description": "An edge origin: a point on the face to use."
      },
      "path": {
        "anyOf": [
          {
            "$ref": "#/$defs/OccurrencePath"
          },
          {
            "type": "null"
          }
        ],
        "description": "The placement picked, as occurrence ids from the top of the assembly down to occurrence: says which copy of a sub-assembly placed more than once."
      },
      "plane": {
        "anyOf": [
          {
            "minLength": 1,
            "type": "string"
          },
          {
            "type": "object"
          }
        ],
        "description": "The plane to sit on: \"XY\", \"XZ\" or \"YZ\" (the design's own), \"o:<ids>/origin/<item>\" (a placement's origin plane), a construction plane's name, or a plane definition object."
      },
      "point": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "minLength": 1,
            "type": "string"
          }
        ],
        "description": "A point [x, y, z], or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\")."
      },
      "sketch": {
        "description": "A sketch on the component, by id or name, paired with point or curve.",
        "type": [
          "number",
          "string"
        ]
      },
      "snap": {
        "allOf": [
          {
            "anyOf": [
              {
                "$ref": "#/$defs/BetweenFacesSnap"
              },
              {
                "type": "null"
              }
            ]
          }
        ],
        "description": "With `faces`: an optional snap reference on the same occurrence whose resolved point is projected onto the midplane."
      },
      "x": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "string"
          },
          {
            "type": "object"
          },
          {
            "type": "null"
          }
        ],
        "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}. Null is omitted."
      },
      "z": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "type": "null"
          }
        ],
        "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal. Null is omitted."
      }
    },
    "type": "object"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/contact/description ` | `` "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold)." `` | `` "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold)." `` |
| ` /$defs/PickedEdge ` | See value pair 2 | See value pair 2 |
| ` /properties/error ` | **Not present** | `` {"description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.", "type": ["string", "null"]} `` |
| ` /properties/ms/description ` | ` "How long the feature took to evaluate, in milliseconds." ` | `` "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since)." `` |
| ` /properties/picks ` | See value pair 5 | See value pair 5 |

#### Value pair 2: ` /$defs/PickedEdge `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Where one edge pick of a fillet or chamfer landed.",
  "properties": {
    "body": {
      "description": "The body the edge is on.",
      "type": "string"
    },
    "distance": {
      "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edge": {
      "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "pick": {
      "description": "The point picked.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "pick",
    "body",
    "edge",
    "index",
    "distance"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /properties/picks `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
  "items": {
    "$ref": "#/$defs/PickedEdge"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
