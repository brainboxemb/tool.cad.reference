{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "solid.revolve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-solid.revolve.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.revolve.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Plane ` | See value pair 1 | See value pair 1 |
| ` /$defs/Profiles/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/Profiles/description ` | See value pair 3 | See value pair 3 |
| ` /properties/component_name ` | **Not present** | `` {"default": null, "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…", "type": ["string", "null"]} `` |
| ` /properties/join_profile_curves ` | **Not present** | `` {"description": "Turn the pieces of one spline or ellipse as one face. Default: `join_profile_arcs`. Set\nfalse to keep the face per span of Revolve features saved before it.", "type": "boolean"} `` |
| ` /properties/keep_removed ` | **Not present** | `` {"default": null, "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name`. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/new_component ` | **Not present** | `` {"default": null, "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.", "type": ["boolean", "null"]} `` |
| ` /properties/to/$ref ` | ` "#/$defs/Point3" ` | **Not present** |
| ` /properties/to/anyOf ` | See value pair 9 | See value pair 9 |
| ` /properties/to/description ` | `` "Turn until this face, vertex or point (To Object). Takes the place of `angle`, `angle2`\nand `direction`." `` | `` "Turn until this face, vertex or point (To Object), or a plane through the axis or a\nconstruction point, followed when it moves. Takes the place of `angle`, `angle2` and\n`direction`." `` |

#### Value pair 1: ` /$defs/Plane `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "type": "string"
    },
    {
      "maximum": 18446744073709551615,
      "minimum": 0,
      "type": "integer"
    },
    {
      "anyOf": [
        {
          "properties": {
            "x_dir": {
              "$ref": "#/$defs/Direction3"
            },
            "y_dir": {
              "$ref": "#/$defs/Direction3"
            }
          },
          "required": [
            "x_dir",
            "y_dir"
          ]
        },
        {
          "properties": {
            "normal": {
              "$ref": "#/$defs/Direction3"
            }
          },
          "required": [
            "normal"
          ]
        }
      ],
      "properties": {
        "origin": {
          "$ref": "#/$defs/PointExpr3"
        }
      },
      "type": "object"
    }
  ],
  "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
}
```

#### Value pair 2: ` /$defs/Profiles/anyOf `

**0.57.0**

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

**0.61.0**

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
    "items": {
      "anyOf": [
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "curves"
                ]
              },
              {
                "required": [
                  "loops"
                ]
              }
            ]
          },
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

#### Value pair 3: ` /$defs/Profiles/description `

**0.57.0**

```json
"Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}). Picks by index or point are stored by the curves around the profile."
```

**0.61.0**

```json
"Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile."
```

#### Value pair 9: ` /properties/to/anyOf `

**0.57.0**

Not present.

**0.61.0**

```json
[
  {
    "$ref": "#/$defs/Point3"
  },
  {
    "description": "A plane through the revolve's axis, followed when it moves: XY, XZ, YZ or a construction plane's name. The revolve stops at the first half of the plane it meets, turning its own way; a plane that does not hold the axis is refused.",
    "properties": {
      "plane": {
        "$ref": "#/$defs/Plane"
      }
    },
    "required": [
      "plane"
    ],
    "type": "object"
  },
  {
    "description": "A construction point by name: the revolve turns to it, and follows it when it moves.",
    "properties": {
      "construct_point": {
        "type": "string"
      }
    },
    "required": [
      "construct_point"
    ],
    "type": "object"
  },
  {
    "description": "A plane's name, as {plane: name}.",
    "type": "string"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/component/description ` | `` "The component an extrude made with `operation: new_component`. Left out otherwise." `` | `` "The component a feature made with `operation: new_component`. Left out otherwise." `` |
| ` /properties/note/description ` | ` "An informational message when a hole's start moved to the first face." ` | ` "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302)." ` |

Native metadata comparison only; runtime compatibility is not verified.
