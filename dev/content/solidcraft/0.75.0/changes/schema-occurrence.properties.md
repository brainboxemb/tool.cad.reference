{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "occurrence.properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-occurrence.properties.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.properties.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/AxisLine ` | See value pair 1 | See value pair 1 |
| ` /$defs/Direction3 ` | See value pair 2 | See value pair 2 |
| ` /$defs/InertiaAboutParam ` | See value pair 3 | See value pair 3 |
| ` /$defs/LengthExpr ` | See value pair 4 | See value pair 4 |
| ` /$defs/PatternAxis ` | See value pair 5 | See value pair 5 |
| ` /$defs/PointExpr3 ` | See value pair 6 | See value pair 6 |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/about/anyOf ` | ` [{"$ref": "#/$defs/Point3"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/InertiaAboutParam"}, {"type": "null"}] ` |
| ` /properties/about/description ` | `` "A point in mm, also given the total inertia about it (`total.inertia_about`)." `` | `` "A point or an axis to give the total moment of inertia about too (`total.inertia_about`)." `` |

#### Value pair 1: ` /$defs/AxisLine `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "type": "string"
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
              "face"
            ]
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "edge",
                  "face"
                ]
              }
            },
            "required": [
              "type"
            ]
          }
        ]
      },
      "properties": {
        "dir": {
          "$ref": "#/$defs/Direction3"
        },
        "origin": {
          "$ref": "#/$defs/PointExpr3"
        }
      },
      "required": [
        "dir"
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
      "properties": {
        "type": {
          "enum": [
            "edge",
            "face"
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
        "type": {
          "enum": [
            "axis",
            "datum"
          ]
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  ],
  "description": "An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, a construction or origin axis as saved ({\"type\": \"axis\", \"feature\"} or {\"type\": \"datum\", …}), or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
}
```

#### Value pair 2: ` /$defs/Direction3 `

**0.74.0**

Not present.

**0.75.0**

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

#### Value pair 3: ` /$defs/InertiaAboutParam `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "additionalProperties": false,
      "properties": {
        "axis": {
          "$ref": "#/$defs/PatternAxis"
        }
      },
      "required": [
        "axis"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "properties": {
        "point": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "string"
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
              "not": {
                "required": [
                  "type"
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
                "required": [
                  "type"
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
              "properties": {
                "type": {
                  "enum": [
                    "point",
                    "origin",
                    "vertex",
                    "construct_point",
                    "datum"
                  ]
                }
              },
              "required": [
                "type"
              ],
              "type": "object"
            }
          ],
          "description": "A vertex ({\"vertex\": [x, y, z]}, or as saved), a construction point ({\"construct_point\": name}, its name, or as saved), a component origin's point, or a point in mm."
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm, {\"point\": …} or {\"axis\": …}. A picked vertex, edge or face is a point on it in world mm; `body` beside it, the body's name as the view shows it (\"Block (Block:2)\"), says which placement of a part is meant."
}
```

#### Value pair 4: ` /$defs/LengthExpr `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  ],
  "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
}
```

#### Value pair 5: ` /$defs/PatternAxis `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/AxisLine"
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
              "edge"
            ]
          },
          {
            "required": [
              "face"
            ]
          },
          {
            "properties": {
              "vertex": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "vertex"
            ]
          },
          {
            "properties": {
              "point": {
                "type": "string"
              }
            },
            "required": [
              "point"
            ]
          }
        ]
      },
      "properties": {
        "curve": {
          "type": "string"
        },
        "sketch": {
          "$ref": "#/$defs/SketchRef"
        }
      },
      "required": [
        "sketch",
        "curve"
      ],
      "type": "object"
    },
    {
      "properties": {
        "type": {
          "enum": [
            "sketch_curve"
          ]
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  ],
  "description": "An axis as AxisLine reads it, or a line of a sketch ({\"sketch\": id or name, \"curve\": its id}, or as saved: {\"type\": \"sketch_curve\", \"sketch\", \"curve\"}), which the pattern follows as the sketch changes."
}
```

#### Value pair 6: ` /$defs/PointExpr3 `

**0.74.0**

Not present.

**0.75.0**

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

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/AboutAxis ` | See value pair 1 | See value pair 1 |
| ` /$defs/InertiaAbout/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/InertiaAbout/description ` | `` "The inertia about the point `about` asked for." `` | `` "The inertia about the point or the axis `about` asked for." `` |
| ` /$defs/InertiaAbout/properties ` | See value pair 4 | See value pair 4 |
| ` /$defs/InertiaAbout/required ` | ` ["point", "inertia_g_mm2"] ` | **Not present** |
| ` /$defs/InertiaAbout/type ` | ` "object" ` | **Not present** |
| ` /$defs/TotalProperties/properties/inertia_about/description ` | `` "With `about`: the inertia about that point." `` | `` "With `about`: the inertia about that point or axis." `` |

#### Value pair 1: ` /$defs/AboutAxis `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "The line `about` named, in world coordinates.",
  "properties": {
    "direction": {
      "description": "A unit vector along it.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "origin": {
      "description": "A point on it, in mm.",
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
    "origin",
    "direction"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/InertiaAbout/anyOf `

**0.74.0**

Not present.

**0.75.0**

```json
[
  {
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "inertia_g_mm2": {
        "description": "The total inertia tensor about it, in world axes (g·mm²); null when it is not known.",
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "point": {
        "description": "The point, in mm.",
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
      "point",
      "inertia_g_mm2"
    ],
    "type": "object"
  },
  {
    "properties": {
      "axis": {
        "$ref": "#/$defs/AboutAxis"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "moment_g_mm2": {
        "description": "The total moment of inertia about it (g·mm²), the same whichever way it points; null\nwhen it is not known.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "radius_of_gyration_mm": {
        "description": "How far from it the whole mass would sit for the same moment: √(moment / mass), in mm.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "axis",
      "moment_g_mm2",
      "radius_of_gyration_mm"
    ],
    "type": "object"
  }
]
```

#### Value pair 4: ` /$defs/InertiaAbout/properties `

**0.74.0**

```json
{
  "finished_sketch": {
    "description": "Name of the sketch finished before this edit started.",
    "type": "string"
  },
  "inertia_g_mm2": {
    "description": "The total inertia tensor about it (g·mm²); null when it is not known.",
    "items": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": [
      "array",
      "null"
    ]
  },
  "point": {
    "description": "The point, in mm.",
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": "array"
  }
}
```

**0.75.0**

Not present.

Native metadata comparison only; runtime compatibility is not verified.
