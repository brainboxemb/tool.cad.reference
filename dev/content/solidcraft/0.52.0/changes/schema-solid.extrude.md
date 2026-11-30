{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.extrude.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.extrude.md)

[Current command](../commands/solid.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/Plane ` | See value pair 1 | See value pair 1 |
| ` /$defs/PointExpr3 ` | See value pair 2 | See value pair 2 |
| ` /$defs/Profiles/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/extend_to_face ` | See value pair 4 | See value pair 4 |
| ` /properties/from/$ref ` | ` "#/$defs/Point3" ` | **Not present** |
| ` /properties/from/anyOf ` | See value pair 6 | See value pair 6 |
| ` /properties/from/description ` | ` "Start at this face or point (From Object). On a flat face at a slant the start follows the\nface, and a distance moves it along the extrusion." ` | ` "Start at this face or point (From Object), or at a plane or a construction point,\nfollowed when it moves. On a flat face or a plane at a slant the start follows its slope,\nand a distance moves it along the extrusion." ` |
| ` /properties/taper/description ` | See value pair 8 | See value pair 8 |
| ` /properties/taper2 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/AngleExpr"}, {"type": "null"}], "description": "With `distance2`: the second side's draft angle, from the start plane the same way\n(positive: that side's far end is larger). Default: `taper`."} `` |
| ` /properties/through_all2 ` | **Not present** | `` {"default": null, "description": "Two Sides: the second side runs through everything in the way instead of `distance2`.", "type": ["boolean", "null"]} `` |
| ` /properties/to/$ref ` | ` "#/$defs/Point3" ` | **Not present** |
| ` /properties/to/anyOf ` | See value pair 12 | See value pair 12 |
| ` /properties/to/description ` | ` "Extrude up to this face, vertex or point (To Object)." ` | ` "Extrude up to this face, vertex or point (To Object), or up to a plane or a construction\npoint, followed when it moves." ` |
| ` /properties/to2 ` | **Not present** | `` {"$ref": "#/$defs/Point3", "description": "Two Sides: the second side extrudes up to this face, vertex or point (To Object for the\nsecond side) instead of `distance2`."} `` |
| ` /properties/to_offset2 ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "How far past `to2` to go."} `` |

#### Value pair 1: ` /$defs/Plane `

**0.50.0**

Not present.

**0.52.0**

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
              "$ref": "#/$defs/Point3"
            },
            "y_dir": {
              "$ref": "#/$defs/Point3"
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
              "$ref": "#/$defs/Point3"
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

#### Value pair 2: ` /$defs/PointExpr3 `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y": {
          "$ref": "#/$defs/LengthExpr"
        },
        "z": {
          "$ref": "#/$defs/LengthExpr"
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
  "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
}
```

#### Value pair 3: ` /$defs/Profiles/anyOf `

**0.50.0**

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

#### Value pair 4: ` /properties/extend_to_face `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "default": null,
  "description": "With `to` a face: carry the face's surface on past its edges (a plane without end; a\ncylinder, cone, sphere or torus along its surface), so a profile wider than the face, or\nover a bore in it, ends on it instead of being refused. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 6: ` /properties/from/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "$ref": "#/$defs/Point3"
  },
  {
    "description": "A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.",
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
    "description": "A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.",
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

#### Value pair 8: ` /properties/taper/description `

**0.50.0**

```json
"Draft angle of the side walls (positive: outward, so the far end is larger along the\nextrusion direction; negative: inward, so the far end is smaller)."
```

**0.52.0**

```json
"Draft angle of the side walls (positive: outward, so the far end is larger along the\nextrusion direction; negative: inward, so the far end is smaller). With `direction:\nsymmetric` it drafts both halves from the start plane; with `distance2`, the first side."
```

#### Value pair 12: ` /properties/to/anyOf `

**0.50.0**

Not present.

**0.52.0**

```json
[
  {
    "$ref": "#/$defs/Point3"
  },
  {
    "description": "A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.",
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
    "description": "A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.",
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

Native metadata comparison only; runtime compatibility is not verified.
