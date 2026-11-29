{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "joint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-joint.create.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/joint.create.md)

[Current command](../commands/joint.create.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/JointOriginArg/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SecondaryAlignment ` | See value pair 2 | See value pair 2 |
| ` /properties/a_alignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SecondaryAlignment"}, {"type": "null"}], "description": "Optional persistent secondary reference on side a."} ` |
| ` /properties/b_alignment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/SecondaryAlignment"}, {"type": "null"}], "description": "Optional persistent secondary reference on side b."} ` |
| ` /properties/offset_x/description ` | ` "The lateral offset along a's frame x, in mm or an expression evaluated once. Default: 0." ` | ` "The lateral offset along a's frame x, in mm or an expression the joint follows. Default: 0." ` |
| ` /properties/offset_y/description ` | ` "The lateral offset along a's frame y, in mm or an expression evaluated once. Default: 0." ` | ` "The lateral offset along a's frame y, in mm or an expression the joint follows. Default: 0." ` |

#### Value pair 1: ` /$defs/JointOriginArg/anyOf `

**0.45.0**

```json
[
  {
    "description": "The name of a joint origin.",
    "type": "string"
  },
  {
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
        "description": "The centre of a planar face: a point on it [x, y, z], or its name."
      },
      "frame": {
        "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
        "type": "object"
      },
      "occurrence": {
        "description": "The occurrence the origin is on, by id or name. Default: found from the point, or the named face's component.",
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
        "description": "A point [x, y, z]."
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
          }
        ],
        "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}."
      },
      "z": {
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
        "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal."
      }
    },
    "type": "object"
  }
]
```

**0.48.1**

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
        "description": "The centre of a planar face: a point on it [x, y, z], or its name."
      },
      "frame": {
        "description": "An explicit frame {origin: [x, y, z], z: [x, y, z], x?: [x, y, z]}.",
        "type": "object"
      },
      "occurrence": {
        "description": "The occurrence the origin is on, by id or name. Default: found from the point, or the named face's component.",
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
        "description": "A point [x, y, z]."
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
          }
        ],
        "description": "The frame's turn about z: a direction [x, y, z], a face's name or {face: [x, y, z]}."
      },
      "z": {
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
        "description": "The frame's z axis, a direction [x, y, z], where it is not the face's normal."
      }
    },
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
