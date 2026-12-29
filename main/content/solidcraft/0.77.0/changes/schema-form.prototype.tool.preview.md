{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/IdOrName ` | **Not present** | ` {"description": "A feature's id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /$defs/Revolve ` | See value pair 2 | See value pair 2 |
| ` /$defs/RevolveAxis ` | See value pair 3 | See value pair 3 |
| ` /properties/revolve ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Revolve"}, {"type": "null"}]} ` |

#### Value pair 2: ` /$defs/Revolve `

**0.76.0**

Not present.

**0.77.0**

```json
{
  "additionalProperties": false,
  "description": "One profile of sketch curves or CAD edges, open or closed, turned about an axis in its plane.\nAt most 128 curves or edges in one half-plane beside the axis. The profile may meet the axis\nat its ends, or along one whole side when it is closed; a curve that lies on the axis is the\naxis drawn beside the profile and is left out.",
  "properties": {
    "angle": {
      "description": "Degrees, 0.001..360 either way (360). A positive angle turns a profile drawn in a sketch\nout of the sketch plane towards the side the sketch's normal points, whichever way the\naxis points, as `solid.revolve` does; a profile of CAD edges or 3D sketch curves turns\nright-handed about the axis. 360 closes on itself.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "around": {
      "description": "Segments around the axis, 1..256 (16), and at least 3 for a full turn. A profile that\nmeets the axis takes the next multiple of 8 for a full turn, and of two for each started\nquarter of a partial one. Each segment spans less than a half turn, so a profile off the\naxis takes at least 2 from a half turn up. The cage has at most 1875 faces.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/RevolveAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "The axis to turn about, as `solid.revolve` takes its own, a construction line of the\nsketch included. A profile drawn in a sketch takes an axis in the sketch's plane. A\nprofile of CAD edges or 3D sketch curves has no such plane: it takes an edge or face, a\nconstruction axis, X, Y, Z, `{sketch, curve}` or `{origin, dir}`. Without an axis, the\nopen Form keeps the one it has. `{origin, dir}` and the point of `{edge|face}` are read in\nthe world, as a new feature's geometry is, and kept in the Form's component. The reply's\n`pipe` gives the picks of edges and faces in the world, and a stated line in that\ncomponent, as the design saves it: in a component placed elsewhere, send no axis to keep\nthe Form's rather than sending that line back."
    },
    "body": {
      "type": [
        "string",
        "null"
      ]
    },
    "caps": {
      "description": "Close both ends of a partial turn of a closed profile (true).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "corner_angle": {
      "description": "The change of direction in degrees above which the profile has a sharp corner, and above\nwhich a profile that leaves the axis makes a pointed tip, 1..180 (30).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "edges": {
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "regenerate": {
      "default": false,
      "type": "boolean"
    },
    "segments": {
      "description": "Segments along the profile, 1..256 (16), and at least 3 for a closed profile and for one\nthat meets the axis at both ends. Closed ends raise an odd number by one.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetric": {
      "description": "Half of the angle to each side of the profile (false).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 3: ` /$defs/RevolveAxis `

**0.76.0**

Not present.

**0.77.0**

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
    }
  ],
  "description": "The axis to turn about: a sketch line's id or name (a line of the profile's sketch wins over a construction axis of the same name); {\"sketch\"?: an id or name, \"curve\": an id} — a line of that sketch, which the revolve follows when that sketch is edited; x or y, the sketch's own axes; X, Y or Z, the world axes (any other case is a name); a construction axis's name, which the revolve follows when it is edited; {\"type\": \"world\", \"axis\": X, Y or Z}, as timeline.inspect gives one back; {\"origin\"?: [x, y, z] (numbers or length expressions; default: the world origin), \"dir\": [x, y, z]}, which the revolve follows when parameters change; or an edge or face of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on a straight or circular edge, or on a cylinder, cone or torus face, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), about whose axis it turns, followed as the model changes."
}
```

Native metadata comparison only; runtime compatibility is not verified.
