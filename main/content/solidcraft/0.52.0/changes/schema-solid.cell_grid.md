{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.cell_grid — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.cell_grid.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.cell_grid.md)

[Current command](../commands/solid.cell_grid.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/CellShapeParam/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/PointExpr2 ` | See value pair 2 | See value pair 2 |
| ` /$defs/Profiles/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/cell_angle ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/AngleExpr"}, {"type": "null"}], "description": "With `shape: sketch`, the cell's turn about its own origin, apart from `angle`, which\nturns the whole grid. Default: 0."} `` |
| ` /properties/cell_origin ` | **Not present** | `` {"$ref": "#/$defs/PointExpr2", "description": "With `shape: sketch`, the cell's origin in the cell sketch's own coordinates: the point\nthat sits at each lattice point. Default: the profile's centroid."} `` |
| ` /properties/cell_sketch ` | See value pair 6 | See value pair 6 |
| ` /properties/clip/description ` | ` "What happens to cells the field's edge crosses. Default: snap." ` | `` "What happens to cells the field's edge crosses. Default: snap; `whole` with\n`shape: sketch`, which refuses `snap`." `` |
| ` /properties/flip ` | **Not present** | `` {"default": null, "description": "With `shape: sketch`, mirror every other cell (those with row plus column odd) in the\nvertical axis through its origin, for cells that interlock. Default: false.", "type": ["boolean", "null"]} `` |
| ` /properties/keepout_clip/description ` | `` "What happens to cells a keep-out's edge crosses (a loop inside the field). Default: the\nsame as `clip`, so one mode serves every loop." `` | `` "What happens to cells a keep-out's edge crosses (a loop inside the field). Default: the\nsame as `clip`, so one mode serves every loop. Not `snap` with `shape: sketch`." `` |
| ` /properties/pitch_x ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "With `shape: sketch`, the distance between cell origins along a row, at least 0.001 mm.\nRequired with `shape: sketch`."} `` |
| ` /properties/pitch_y ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "With `shape: sketch`, the distance between rows, at least 0.001 mm. Required with\n`shape: sketch`."} `` |
| ` /properties/shape/description ` | ` "The cells' shape. Default: hexagon." ` | `` "The cells' shape. Default: hexagon. `sketch` repeats the profile of `cell_sketch`." `` |
| ` /properties/size/$ref ` | ` "#/$defs/LengthExpr" ` | **Not present** |
| ` /properties/size/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}] ` |
| ` /properties/size/description ` | ` "A cell's inscribed diameter, at least 0.001 mm." ` | `` "A cell's inscribed diameter, at least 0.001 mm. Required except with `shape: sketch`,\nwhere it is not used." `` |
| ` /properties/stagger ` | See value pair 16 | See value pair 16 |
| ` /required ` | ` ["size", "web"] ` | ` ["web"] ` |

#### Value pair 1: ` /$defs/CellShapeParam/oneOf `

**0.50.0**

```json
[
  {
    "const": "hexagon",
    "description": "Regular hexagons, flat-top at angle 0.",
    "type": "string"
  },
  {
    "const": "square",
    "description": "Axis-aligned squares.",
    "type": "string"
  },
  {
    "const": "triangle",
    "description": "Equilateral triangles pointing up and down alternately.",
    "type": "string"
  },
  {
    "const": "circle",
    "description": "Circles, on a `dot_grid`.",
    "type": "string"
  },
  {
    "const": "polygon",
    "description": "Regular polygons of `sides` sides, on a `dot_grid`.",
    "type": "string"
  }
]
```

**0.52.0**

```json
[
  {
    "const": "hexagon",
    "description": "Regular hexagons, flat-top at angle 0.",
    "type": "string"
  },
  {
    "const": "square",
    "description": "Axis-aligned squares.",
    "type": "string"
  },
  {
    "const": "triangle",
    "description": "Equilateral triangles pointing up and down alternately.",
    "type": "string"
  },
  {
    "const": "circle",
    "description": "Circles, on a `dot_grid`.",
    "type": "string"
  },
  {
    "const": "polygon",
    "description": "Regular polygons of `sides` sides, on a `dot_grid`.",
    "type": "string"
  },
  {
    "const": "sketch",
    "description": "Your own cell: the one closed profile of the sketch `cell_sketch`, repeated on a lattice\nof `pitch_x`, `pitch_y` and `stagger`. `size`, `sides` and `dot_grid` are not used, and\n`clip` defaults to `whole` (`snap` is refused).",
    "type": "string"
  }
]
```

#### Value pair 2: ` /$defs/PointExpr2 `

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
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "$ref": "#/$defs/LengthExpr"
        },
        "y": {
          "$ref": "#/$defs/LengthExpr"
        }
      },
      "required": [
        "x",
        "y"
      ],
      "type": "object"
    }
  ],
  "description": "A point of a sketch: [x, y] or {\"x\", \"y\"}, each a number in mm or a length expression."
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

#### Value pair 6: ` /properties/cell_sketch `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "$ref": "#/$defs/IdOrName",
  "description": "With `shape: sketch`, the sketch holding the cell, by id or name: exactly one closed\nprofile without holes, of lines and arcs, drawn and constrained like any sketch.\nRequired with `shape: sketch`, refused otherwise."
}
```

#### Value pair 16: ` /properties/stagger `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/NumberExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "With `shape: sketch`, how far each row shifts along the row against the one before, as a\nfraction of `pitch_x`, from 0 to 1 (0.5: hexagonal and brick layouts). Default: 0."
}
```

Native metadata comparison only; runtime compatibility is not verified.
