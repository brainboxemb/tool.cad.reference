{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.pattern.rectangular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-solid.pattern.rectangular.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.pattern.rectangular.md)

[Current command](../commands/solid.pattern.rectangular.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/GeoRef ` | See value pair 2 | See value pair 2 |
| ` /$defs/PatternDir/description ` | ` "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only its direction counts; the spacing sets the step." ` | ` "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. The vector's length does not change the step." ` |
| ` /$defs/Plane ` | See value pair 4 | See value pair 4 |
| ` /$defs/Point3 ` | See value pair 5 | See value pair 5 |
| ` /$defs/PointExpr3 ` | See value pair 6 | See value pair 6 |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/alignment/description ` | ` "Where the original sits along the first direction. Default: right, the original at the\nstart." ` | ` "Where the original sits along the first direction. Default: right,\nthe original at the start." ` |
| ` /properties/occurrences ` | **Not present** | ` {"default": null, "description": "Exact component placement paths from the root to place again.", "items": {"items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"}, "type": ["array", "null"]} ` |
| ` /properties/offset1 ` | **Not present** | `` {"$ref": "#/$defs/LengthExpr", "description": "Nonnegative length to leave before `reference1`. Defaults to zero."} `` |
| ` /properties/offset2 ` | **Not present** | `` {"$ref": "#/$defs/LengthExpr", "description": "Nonnegative length to leave before `reference2`. Defaults to zero."} `` |
| ` /properties/reference1 ` | **Not present** | `` {"$ref": "#/$defs/GeoRef", "description": "First direction's final position from a straight edge, planar face or plane. Also give `count1`."} `` |
| ` /properties/reference2 ` | **Not present** | `` {"$ref": "#/$defs/GeoRef", "description": "Second direction's final position from geometry. Also give `dir2` and `count2`."} `` |
| ` /properties/skip ` | See value pair 14 | See value pair 14 |
| ` /properties/skip_members ` | See value pair 15 | See value pair 15 |

#### Value pair 1: ` /$defs/Direction3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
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
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/GeoRef `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "properties": {
        "type": {
          "enum": [
            "point",
            "datum",
            "origin",
            "vertex",
            "edge",
            "face",
            "plane",
            "world",
            "axis",
            "construct_point",
            "sketch_point",
            "sketch_curve",
            "sketch_plane",
            "snap"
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
        "required": [
          "type"
        ]
      },
      "properties": {
        "face": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    },
    {
      "not": {
        "required": [
          "type"
        ]
      },
      "properties": {
        "edge": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "edge"
      ],
      "type": "object"
    },
    {
      "not": {
        "required": [
          "type"
        ]
      },
      "properties": {
        "vertex": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "vertex"
      ],
      "type": "object"
    },
    {
      "anyOf": [
        {
          "properties": {
            "point": {
              "type": "string"
            }
          },
          "required": [
            "point"
          ]
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            }
          },
          "required": [
            "curve"
          ]
        }
      ],
      "not": {
        "anyOf": [
          {
            "required": [
              "type"
            ]
          }
        ]
      },
      "properties": {
        "sketch": {
          "$ref": "#/$defs/SketchRef"
        }
      },
      "required": [
        "sketch"
      ],
      "type": "object"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "type"
            ]
          },
          {
            "required": [
              "sketch"
            ]
          }
        ]
      },
      "properties": {
        "point": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "type"
            ]
          },
          {
            "required": [
              "sketch"
            ]
          }
        ]
      },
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
      "not": {
        "anyOf": [
          {
            "required": [
              "type"
            ]
          },
          {
            "required": [
              "sketch"
            ]
          },
          {
            "required": [
              "plane"
            ]
          }
        ]
      },
      "properties": {
        "axis": {
          "type": "string"
        }
      },
      "required": [
        "axis"
      ],
      "type": "object"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "type"
            ]
          },
          {
            "required": [
              "sketch"
            ]
          },
          {
            "required": [
              "plane"
            ]
          }
        ]
      },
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
      "type": "string"
    }
  ],
  "description": "Geometry to build from, the first of these forms that fits: a reference as saved ({\"type\": …}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body ({\"face\": [x, y, z]}, {\"edge\": …} or {\"vertex\": …}), kept by its persistent name; a sketch's point or curve ({\"sketch\": id or name, \"point\" or \"curve\": its id}); a fixed point {\"point\": [x, y, z]}; a plane {\"plane\": …}; an axis {\"axis\": X, Y, Z or a construction axis's name}; a construction point {\"construct_point\": name}; or a plane's name."
}
```

#### Value pair 4: ` /$defs/Plane `

**0.54.1**

Not present.

**0.56.0**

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

#### Value pair 5: ` /$defs/Point3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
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
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

#### Value pair 6: ` /$defs/PointExpr3 `

**0.54.1**

Not present.

**0.56.0**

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

#### Value pair 14: ` /properties/skip `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "One-based copy numbers to leave out. The original (1) always remains.",
  "items": {
    "anyOf": [
      {
        "maximum": 10000,
        "minimum": 2,
        "type": "integer"
      },
      {
        "items": {
          "maxItems": 3,
          "minItems": 3,
          "not": {
            "prefixItems": [
              {},
              {
                "enum": [
                  0
                ]
              },
              {
                "enum": [
                  0
                ]
              }
            ]
          },
          "prefixItems": [
            {
              "minimum": 1,
              "type": "integer"
            },
            {
              "maximum": 9999,
              "minimum": 0,
              "type": "integer"
            },
            {
              "maximum": 9999,
              "minimum": 0,
              "type": "integer"
            }
          ],
          "type": "array"
        },
        "maxItems": 9,
        "minItems": 1,
        "prefixItems": [
          {
            "maxItems": 3,
            "minItems": 3,
            "not": {
              "prefixItems": [
                {},
                {
                  "enum": [
                    0
                  ]
                },
                {
                  "enum": [
                    0
                  ]
                }
              ]
            },
            "prefixItems": [
              {
                "enum": [
                  0
                ]
              },
              {
                "maximum": 9999,
                "minimum": 0,
                "type": "integer"
              },
              {
                "maximum": 9999,
                "minimum": 0,
                "type": "integer"
              }
            ],
            "type": "array"
          }
        ],
        "type": "array"
      }
    ]
  },
  "maxItems": 10000,
  "type": "array"
}
```

#### Value pair 15: ` /properties/skip_members `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "Individually omitted copies as [instance, source feature name or ID, zero-based member].\nThe original is 1 and cannot be skipped; the first copy is 2. For bodies the source is 0.\nSaved placement steps and stable member identities can be sent back unchanged.",
  "items": {
    "maxItems": 3,
    "minItems": 3,
    "prefixItems": [
      {
        "anyOf": [
          {
            "maximum": 10000,
            "minimum": 2,
            "type": "integer"
          },
          {
            "items": {
              "maxItems": 3,
              "minItems": 3,
              "not": {
                "prefixItems": [
                  {},
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "enum": [
                      0
                    ]
                  }
                ]
              },
              "prefixItems": [
                {
                  "minimum": 1,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "maximum": 9999,
                  "minimum": 0,
                  "type": "integer"
                }
              ],
              "type": "array"
            },
            "maxItems": 9,
            "minItems": 1,
            "prefixItems": [
              {
                "maxItems": 3,
                "minItems": 3,
                "not": {
                  "prefixItems": [
                    {},
                    {
                      "enum": [
                        0
                      ]
                    },
                    {
                      "enum": [
                        0
                      ]
                    }
                  ]
                },
                "prefixItems": [
                  {
                    "enum": [
                      0
                    ]
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  },
                  {
                    "maximum": 9999,
                    "minimum": 0,
                    "type": "integer"
                  }
                ],
                "type": "array"
              }
            ],
            "type": "array"
          }
        ]
      },
      {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "type": "string"
          }
        ]
      },
      {
        "anyOf": [
          {
            "maximum": 99999,
            "minimum": 0,
            "type": "integer"
          },
          {
            "additionalProperties": false,
            "properties": {
              "type": {
                "enum": [
                  "single"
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
              "point": {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "sketch_point"
                ]
              }
            },
            "required": [
              "sketch",
              "point",
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "curves": {
                "items": {
                  "maxLength": 4096,
                  "minLength": 1,
                  "type": "string"
                },
                "maxItems": 10000,
                "minItems": 1,
                "type": "array"
              },
              "sketch": {
                "minimum": 0,
                "type": "integer"
              },
              "type": {
                "enum": [
                  "profile"
                ]
              }
            },
            "required": [
              "sketch",
              "curves",
              "type"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "body": {
                "maxLength": 4096,
                "minLength": 1,
                "type": "string"
              },
              "path": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              },
              "type": {
                "enum": [
                  "body"
                ]
              }
            },
            "required": [
              "body",
              "path",
              "type"
            ],
            "type": "object"
          }
        ]
      }
    ],
    "type": "array"
  },
  "maxItems": 100000,
  "type": "array"
}
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /anyOf `

**0.54.1**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
          "null"
        ]
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "description": "With `components`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "description": "With `features` or `bodies`.",
    "properties": {
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body_name_start": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "body_name_template": {
        "type": [
          "string",
          "null"
        ]
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "note": {
        "description": "An informational message when a hole's start moved to the first face.",
        "type": [
          "string",
          "null"
        ]
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms"
    ],
    "type": "object"
  },
  {
    "description": "/// With `components` or `occurrences`.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "occurrences": {
        "description": "The new occurrences' ids.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "occurrences"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
