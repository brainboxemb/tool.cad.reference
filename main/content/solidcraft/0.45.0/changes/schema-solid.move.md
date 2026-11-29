{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.move.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.move.md)

[Current command](../commands/solid.move.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/GeoRef ` | See value pair 1 | See value pair 1 |
| ` /$defs/Plane ` | See value pair 2 | See value pair 2 |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/about ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/GeoRef `

**0.43.0**

Not present.

**0.45.0**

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

#### Value pair 2: ` /$defs/Plane `

**0.43.0**

Not present.

**0.45.0**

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

#### Value pair 4: ` /properties/about `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "$ref": "#/$defs/GeoRef",
  "description": "The edge or round face of the model the turn was picked on, `{edge|face: [x,y,z], body?}`:\nthe move keeps turning about it where it is, when an earlier step moves the body\n(#17974). `axis` and `origin` give the line where it is now and the turn's sense."
}
```

Native metadata comparison only; runtime compatibility is not verified.
