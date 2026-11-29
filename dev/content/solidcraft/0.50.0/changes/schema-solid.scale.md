{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.scale — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.scale.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.scale.md)

[Current command](../commands/solid.scale.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/GeoRef ` | See value pair 1 | See value pair 1 |
| ` /$defs/LengthExpr ` | See value pair 2 | See value pair 2 |
| ` /$defs/Plane ` | See value pair 3 | See value pair 3 |
| ` /$defs/PointExpr3 ` | See value pair 4 | See value pair 4 |
| ` /$defs/ScaleAboutParam ` | See value pair 5 | See value pair 5 |
| ` /$defs/ScaleCentre ` | **Not present** | ` {"description": "The bodies' centre, in either spelling.", "enum": ["centre", "center"], "type": "string"} ` |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/about ` | See value pair 8 | See value pair 8 |
| ` /properties/origin/description ` | ` "The point that stays where it is, in mm. Default: the origin." ` | `` "A fixed point that stays where it is, in mm. Default: the origin. Not with `about`." `` |

#### Value pair 1: ` /$defs/GeoRef `

**0.49.0**

Not present.

**0.50.0**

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

#### Value pair 2: ` /$defs/LengthExpr `

**0.49.0**

Not present.

**0.50.0**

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

#### Value pair 3: ` /$defs/Plane `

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

#### Value pair 4: ` /$defs/PointExpr3 `

**0.49.0**

Not present.

**0.50.0**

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

#### Value pair 5: ` /$defs/ScaleAboutParam `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ScaleCentre",
      "description": "The bodies' centre."
    },
    {
      "$ref": "#/$defs/GeoRef",
      "description": "A vertex, face, edge, sketch or construction point."
    }
  ],
  "description": "What a Scale grows its bodies about: the bodies' centre, or a reference."
}
```

#### Value pair 8: ` /properties/about `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ScaleAboutParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "What stays where it is, found again each time the design updates: `\"centre\"` (the centre\nof the bodies' box as the features before the Scale leave them) or a reference (a vertex,\na sketch or construction point, a circular edge's centre, a flat face's middle or a round\nface's end), which follows the model. Not with `origin`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
