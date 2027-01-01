{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "joint.create — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-joint.create.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.create.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/JointOriginArg/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/reverse ` | **Not present** | ` {"default": null, "description": "For a revolute joint, whether larger values turn b clockwise about a's z instead of\nanticlockwise; its limits and drives go along. Default: false.", "type": ["boolean", "null"]} ` |

#### Value pair 1: ` /$defs/JointOriginArg/anyOf `

**0.77.0**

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
        "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes."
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
        "description": "A point [x, y, z] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole."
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
        "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name. A planar face's centre moves with the face's outline, not with a hole in it."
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
        "description": "A point [x, y, z], fixed in the part: it does not follow a hole or a face that moves (use circle for a hole). Or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\"), which follows the sketch."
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

**0.79.0**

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
        "description": "The centre of a round end: a point [x, y, z] on its wall, rim or centre, or the round face's name. The usual form for a screw, pin or shaft in a hole: it follows the hole when the part changes."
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
        "description": "A point [x, y, z] on an edge of a planar face: the edge's middle. On a round edge it is a point on the rim, not the centre: use circle for a hole."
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
        "description": "The centre of a planar face, or a round end of a round face: a point on it [x, y, z], or its name. A planar face's centre moves with the face's outline, not with a hole in it."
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
      "past_chamfer": {
        "default": false,
        "description": "For a circle on a hole's cylindrical wall: reach the flat end over widening internal cones. Default false.",
        "type": "boolean"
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
        "description": "A point [x, y, z], fixed in the part unless slot_faces names a slot opening (use circle for a hole). Or with sketch a sketch point id (e.g. \"c1.center\", \"p1\", \"origin\"), which follows the sketch."
      },
      "sketch": {
        "description": "A sketch on the component, by id or name, paired with point or curve.",
        "type": [
          "number",
          "string"
        ]
      },
      "slot_faces": {
        "description": "With point, follow the middle of one straight slot. Name the face around the opening, then both round walls.",
        "items": {
          "maxLength": 16384,
          "minLength": 1,
          "type": "string"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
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

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/warnings/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/warnings/description `

**0.77.0**

```json
"A value that starts inside its limits, not where it was given: the part moved there as it\nwas joined; or a joint between two grounded parts that don't meet where it puts them, which\nmoves neither (#12867); or a `face` point on the border between faces: which one was taken,\nand the others there. Left out when there is none."
```

**0.79.0**

```json
"A value that starts inside its limits, not where it was given: the part moved there as it\nwas joined; or a joint between two grounded parts that don't meet where it puts them, which\nmoves neither (#12867); or a joint between two parts that an import's rigid group holds\ntogether, which moves neither until `component.unlock` releases them (#40329); or a `face`\npoint on the border between faces: which one was taken, and the others there. Left out when\nthere is none."
```

Native metadata comparison only; runtime compatibility is not verified.
