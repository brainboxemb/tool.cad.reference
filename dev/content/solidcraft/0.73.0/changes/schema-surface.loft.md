{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.loft.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.loft.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/LoftRails/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/LoftRails/items/properties/curves/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/Profiles/anyOf ` | See value pair 3 | See value pair 3 |
| ` /$defs/Profiles/description ` | See value pair 4 | See value pair 4 |
| ` /properties/centerline ` | See value pair 5 | See value pair 5 |
| ` /properties/connectors/description ` | See value pair 6 | See value pair 6 |
| ` /properties/leave/items/anyOf ` | See value pair 7 | See value pair 7 |
| ` /properties/rail_fit/description ` | See value pair 8 | See value pair 8 |
| ` /properties/rails/description ` | **Not present** | ` "Rails apply to sketch sections only, with g0 at both ends." ` |
| ` /properties/sampled_sections ` | See value pair 10 | See value pair 10 |
| ` /properties/sections/description ` | See value pair 11 | See value pair 11 |

#### Value pair 1: ` /$defs/LoftRails/description `

**0.61.0**

```json
"Guide rails (the command checks how many a loft takes), each {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000 (one id may be given as text)}. A piece of the rail drawn in another sketch is given as {\"sketch\": <sketch>, \"curve\": <id>}; the pieces must meet end to end. Sketch sections only, both ends g0."
```

**0.73.0**

```json
"Guide rails (the command checks how many a loft takes), each {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000 (one id may be given as text)}. A piece of the rail drawn in another sketch is given as {\"sketch\": <sketch>, \"curve\": <id>}; the pieces must meet end to end. Both ends g0."
```

#### Value pair 2: ` /$defs/LoftRails/items/properties/curves/anyOf `

**0.61.0**

```json
[
  {
    "type": "string"
  },
  {
    "items": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "description": "The sketch the curve is in.",
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 1000,
    "minItems": 1,
    "type": "array"
  }
]
```

**0.73.0**

```json
[
  {
    "type": "string"
  },
  {
    "items": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "description": "The sketch the curve is in.",
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 1000,
    "minItems": 1,
    "type": "array"
  }
]
```

#### Value pair 3: ` /$defs/Profiles/anyOf `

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

**0.73.0**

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
        "additionalProperties": false,
        "properties": {
          "type": {
            "enum": [
              "drawn_material",
              "drawn_material_filled"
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
            "description": "At most 65,536 curve entries across all loops.",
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
            "maxItems": 1024,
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
                "whole_boundaries",
                "drawn_material",
                "drawn_material_filled"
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

#### Value pair 4: ` /$defs/Profiles/description `

**0.61.0**

```json
"Which sketch profiles to use: \"all\" (the default, any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile."
```

**0.73.0**

```json
"Which sketch profiles to use: \"all\" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as {\"type\": \"drawn_material_filled\"}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves \"all\", and whole faces a projection outlines keep their face pick)."
```

#### Value pair 5: ` /properties/centerline `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "The walls follow this chain between closed planar sketch sections, as `solid.loft`'s\ncenterline: the walls of that solid loft without its two ends. Omit for rails, open or 3D\nsections, body edges, connectors or ends above g0.",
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
          "maxItems": 1000,
          "minItems": 1,
          "type": "array"
        }
      ]
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef"
    }
  },
  "required": [
    "sketch",
    "curves"
  ],
  "type": [
    "object",
    "null"
  ]
}
```

#### Value pair 6: ` /properties/connectors/description `

**0.61.0**

```json
"Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0."
```

**0.73.0**

```json
"Points the walls join (at most 64): each connector one point on every section, in the sections' order. The vertices between two connectors pair as the loft pairs them without connectors. Planar sketch sections, both ends g0; a surface loft without rails also takes them on open sections drawn in 3D sketches (not yet on closed ones, or on a body's edges)."
```

#### Value pair 7: ` /properties/leave/items/anyOf `

**0.61.0**

```json
[
  {
    "type": "null"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle": {
        "description": "Degrees the direction the loft leaves the section in turns, positive outwards. Default 0.",
        "maximum": 85,
        "minimum": -85,
        "type": "number"
      },
      "strength": {
        "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
        "exclusiveMaximum": 3,
        "exclusiveMinimum": 0,
        "type": "number"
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
    "type": "null"
  },
  {
    "additionalProperties": false,
    "properties": {
      "angle": {
        "description": "Degrees the direction the loft leaves the section in turns, positive outwards. Default 0.",
        "maximum": 85,
        "minimum": -85,
        "type": [
          "number",
          "null"
        ]
      },
      "strength": {
        "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
        "exclusiveMaximum": 3,
        "exclusiveMinimum": 0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "type": "object"
  }
]
```

#### Value pair 8: ` /properties/rail_fit/description `

**0.61.0**

```json
"How the rails reshape the sections. Default: scale. Used only with `rails`. A side whose\nedge lies in one plane in every section (within 1e-9 of the loft's size) stays in that\nplane when one of one or two rails lies in it: the sections are sized along and across the\nplane instead of turned. With one rail `rail_fit` still decides both ways (scale: the\nrail's size both ways; stretch: each way its share of the stretch toward the rail); with\ntwo rails each way is sized by the rails and `rail_fit` only decides a way they do not set.\nWhere that sizing cannot keep every such plane and follow the rails, the sections turn\nas without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000\nof their distance) along a way they move apart, or two kept planes almost parallel\n(within 1e-6 rad) that the rails size differently across and along (stretch)."
```

**0.73.0**

```json
"How the rails reshape the sections. Default: scale. Used only with `rails`. A side whose\nedge lies in one plane in every section (within 1e-9 of the loft's size) stays in that\nplane when one of one or two rails lies in it: the sections are sized along and across the\nplane instead of turned. With one rail `rail_fit` still decides both ways (scale: the\nrail's size both ways; stretch: each way its share of the stretch toward the rail); with\ntwo rails each way is sized by the rails and `rail_fit` only decides a way they do not set.\nWhere that sizing cannot keep every such plane and follow the rails, the sections turn\nas without the plane: a rail crossing a kept plane, two rails almost level (under 1/1000\nof their distance) along a way they move apart, two kept planes almost parallel\n(within 1e-6 rad) or crossing at under about 1e-3 rad (for a section the rails grow k\ntimes, under about 1e-3 times the square root of k) that the rails size differently\nacross and along them, or a section whose sizing would round past 1e-9 of the loft's\nsize (the loft within about 1e-6 rad of square to a kept plane; one rail running ahead\nof the other, along the line the kept planes run along, by more than about a million\ntimes the distance between the section's two guided points across that line; rails\nthat grow the section about a million times or more)."
```

#### Value pair 10: ` /properties/sampled_sections `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "default": null,
  "description": "Open sections drawn in a 3D sketch, with both ends g0 and no guide rails, are blended\nthrough points sampled along each section, which rounds their corners, as surface lofts\nsaved before #32055 build them. Default: false, the loft runs through the sections' own\ncurves, exactly, as it does with guide rails; where it cannot (a section of more than 4096\npieces, or a strip with no area) it is blended, with a warning saying why. Closed sections\nare always lofted exactly, whatever this says (the blend never built them), and so is a loft\nwith `connectors`.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 11: ` /properties/sections/description `

**0.61.0**

```json
"The sections in order, 2 to 50, all open or all closed. Each is one chain: {\"sketch\", \"curves\"?, \"profiles\"?} (a profile without holes, or curves meeting end to end) or {\"body\", \"edges\"} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats)."
```

**0.73.0**

```json
"The sections in order, 2 to 50, all open or all closed. Each is one chain: {\"sketch\", \"curves\"?, \"profiles\"?} (a profile without holes, or curves meeting end to end; a planar sketch's open curves are taken only where `curves` lists them) or {\"body\", \"edges\"} (points on a chain of a body's edges; the face the chain bounds is the surface that end repeats)."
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
