{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.coil — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.coil.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.coil.md)

[Current command](../commands/solid.coil.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/AxisDir ` | See value pair 1 | See value pair 1 |
| ` /$defs/AxisDirExpr ` | See value pair 2 | See value pair 2 |
| ` /$defs/CoilAxis ` | See value pair 3 | See value pair 3 |
| ` /$defs/IdOrName ` | **Not present** | ` {"description": "A feature's id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /$defs/RevolveAxis ` | See value pair 5 | See value pair 5 |
| ` /properties/axis/$ref ` | ` "#/$defs/AxisDir" ` | ` "#/$defs/CoilAxis" ` |
| ` /properties/axis/description ` | See value pair 7 | See value pair 7 |
| ` /properties/clockwise/description ` | `` "A left-handed coil, turning the other way while still climbing along `axis`. Default: false." `` | ` "Turn clockwise about the selected axis without changing axial propagation. Default: false." ` |
| ` /properties/reversed ` | **Not present** | `` {"description": "Climb in the opposite direction along the axis, independently of `clockwise`. Default: false.", "type": "boolean"} `` |

#### Value pair 1: ` /$defs/AxisDir `

**0.49.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "$ref": "#/$defs/Point3"
    }
  ],
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
}
```

**0.50.0**

Not present.

#### Value pair 2: ` /$defs/AxisDirExpr `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "items": {
        "anyOf": [
          {
            "type": "number"
          },
          {
            "$ref": "#/$defs/NumberExpr"
          }
        ]
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
        },
        "y": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
        },
        "z": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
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
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero, each a number or an expression with no unit such as \"-sin(t)\" (a parameter added as a plain number is a length: \"n / 1 mm\")."
}
```

#### Value pair 3: ` /$defs/CoilAxis `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "properties": {
        "at": {
          "$ref": "#/$defs/Point3"
        },
        "author_path": {
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "maxItems": 65,
          "type": "array"
        },
        "body": {
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "path": {
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "maxItems": 65,
          "type": "array"
        },
        "type": {
          "enum": [
            "placed_edge"
          ]
        }
      },
      "required": [
        "type",
        "body",
        "path",
        "at",
        "name"
      ],
      "type": "object"
    },
    {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisDirExpr"
        },
        {
          "allOf": [
            {
              "$ref": "#/$defs/RevolveAxis"
            },
            {
              "anyOf": [
                {
                  "minLength": 1,
                  "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
                  "type": "string"
                },
                {
                  "type": "object"
                }
              ]
            }
          ]
        }
      ],
      "not": {
        "properties": {
          "type": {
            "enum": [
              "placed_edge"
            ]
          }
        },
        "required": [
          "type"
        ],
        "type": "object"
      }
    }
  ],
  "description": "X, Y or Z (any case), a non-zero direction [x, y, z] of numbers or unitless expressions, a named or picked axis in the same forms as Revolve, or an edge on a specific occurrence. Use the tagged sketch_axis form for the profile sketch's x or y axis. A placed edge names the definition body and persistent edge and records the pick point in the body's frame."
}
```

#### Value pair 5: ` /$defs/RevolveAxis `

**0.49.0**

Not present.

**0.50.0**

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
          }
        ]
      },
      "properties": {
        "axis": {
          "enum": [
            "x",
            "y"
          ]
        },
        "type": {
          "enum": [
            "sketch_axis"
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
          }
        ]
      },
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
            "world"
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
      "not": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "edge",
                  "face",
                  "sketch_axis",
                  "world"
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
        "curve": {
          "type": "string"
        },
        "sketch": {
          "$ref": "#/$defs/IdOrName"
        }
      },
      "required": [
        "curve"
      ],
      "type": "object"
    },
    {
      "not": {
        "anyOf": [
          {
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
              }
            ]
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "edge",
                  "face",
                  "sketch_axis",
                  "world"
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
          "$ref": "#/$defs/Point3"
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
    }
  ],
  "description": "The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); {\"sketch\"?: an id or name, \"curve\": an id} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; {\"type\": \"world\", \"axis\": X, Y or Z}, as timeline.inspect gives one back; {\"origin\"?: [x, y, z] (numbers or length expressions; default: the world origin), \"dir\": [x, y, z]}, which the revolve follows when parameters change; or an edge or face of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), about whose axis it turns, followed as the model changes."
}
```

#### Value pair 7: ` /properties/axis/description `

**0.49.0**

```json
"The direction the helix climbs. Default: Z."
```

**0.50.0**

```json
"The direction the helix climbs: X, Y, Z or `[x, y, z]`, each a number or an expression\nwith no unit (`[\"0\", \"-sin(t)\", \"-cos(t)\"]`), which the coil follows as the parameters\nchange (a parameter added as a plain number is a length: divide it by its unit,\n`\"n / 1 mm\"`); or an axis reference in the same forms as Revolve. Default: Z."
```

Native metadata comparison only; runtime compatibility is not verified.
