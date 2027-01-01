{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.redefine.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.redefine.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/AngleExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/AttachmentAxis ` | **Not present** | ` {"description": "Which in-plane axis to align with a direction.", "enum": ["x", "y"], "type": "string"} ` |
| ` /$defs/AttachmentParams ` | See value pair 3 | See value pair 3 |
| ` /$defs/GeoRef ` | See value pair 4 | See value pair 4 |
| ` /$defs/Plane ` | See value pair 5 | See value pair 5 |
| ` /$defs/PointExpr3 ` | See value pair 6 | See value pair 6 |
| ` /$defs/SketchRef ` | **Not present** | ` {"description": "A sketch's feature id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /anyOf ` | **Not present** | ` [{"required": ["plane"]}, {"not": {"anyOf": [{"required": ["offset"]}, {"required": ["flip"]}, {"required": ["frame"]}]}, "required": ["attachment"]}] ` |
| ` /properties/attachment ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/AttachmentParams"}, {"type": "null"}], "description": "Optional local origin, axis alignment, offsets and rotations on the support."} ` |
| ` /properties/plane/description ` | `` "The new plane, as `sketch.create` takes it. A picked face is read as it reads one." `` | `` "The new plane, as `sketch.create` takes it. Omit to edit just the attachment on the current support." `` |
| ` /required ` | ` ["sketch", "plane"] ` | ` ["sketch"] ` |

#### Value pair 1: ` /$defs/AngleExpr `

**0.77.0**

Not present.

**0.79.0**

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
  "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
}
```

#### Value pair 3: ` /$defs/AttachmentParams `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "additionalProperties": false,
  "description": "Place the local frame on its support after any offset and flip or reversal.",
  "properties": {
    "along": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeoRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Project a line or axis onto the support for the direction. Excludes toward."
    },
    "axis": {
      "anyOf": [
        {
          "$ref": "#/$defs/AttachmentAxis"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which axis follows along or toward. Defaults to x."
    },
    "offset": {
      "description": "Translate along local X, Y and Z before rotating.",
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "origin": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeoRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Project this point onto the support for the local origin."
    },
    "rotation": {
      "description": "Rotate about successive local X, Y and Z axes at the translated origin, in that order.",
      "items": {
        "$ref": "#/$defs/AngleExpr"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "toward": {
      "anyOf": [
        {
          "$ref": "#/$defs/GeoRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Aim from the local origin toward this point projected onto the support. Excludes along."
    }
  },
  "type": "object"
}
```

#### Value pair 4: ` /$defs/GeoRef `

**0.77.0**

Not present.

**0.79.0**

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

#### Value pair 5: ` /$defs/Plane `

**0.77.0**

Not present.

**0.79.0**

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

#### Value pair 6: ` /$defs/PointExpr3 `

**0.77.0**

Not present.

**0.79.0**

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

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/FailingFeature ` | See value pair 1 | See value pair 1 |
| ` /properties/failing ` | **Not present** | ` {"description": "Features that worked before and fail with the sketch on its new plane. Absent when there are\nnone.", "items": {"$ref": "#/$defs/FailingFeature"}, "type": "array"} ` |

#### Value pair 1: ` /$defs/FailingFeature `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A feature that worked before a change and now fails to build.",
  "properties": {
    "error": {
      "description": "Why it fails.",
      "type": "string"
    },
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "feature",
    "error"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
