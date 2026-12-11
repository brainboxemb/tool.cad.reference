{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/form.prototype.tool.preview.md)

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/FormContinuity ` | **Not present** | `` {"anyOf": [{"pattern": "^\\s*[gG][0-4]\\s*$", "type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A continuity: `g0`, `g1` or `g2`, or its number (0, 1 or 2)."} `` |
| ` /$defs/LengthExpr ` | See value pair 3 | See value pair 3 |
| ` /$defs/MakeSymmetric ` | See value pair 4 | See value pair 4 |
| ` /$defs/Match/properties/order/$ref ` | **Not present** | ` "#/$defs/FormContinuity" ` |
| ` /$defs/Match/properties/order/default ` | ` 0 ` | **Not present** |
| ` /$defs/Match/properties/order/format ` | ` "uint" ` | **Not present** |
| ` /$defs/Match/properties/order/minimum ` | ` 0 ` | **Not present** |
| ` /$defs/Match/properties/order/type ` | ` "integer" ` | **Not present** |
| ` /$defs/MirrorKeep ` | See value pair 10 | See value pair 10 |
| ` /$defs/Plane ` | See value pair 11 | See value pair 11 |
| ` /$defs/PlaneOrFace ` | See value pair 12 | See value pair 12 |
| ` /$defs/Point3 ` | See value pair 13 | See value pair 13 |
| ` /$defs/PointExpr3 ` | See value pair 14 | See value pair 14 |
| ` /$defs/Surface/properties/continuity/$ref ` | **Not present** | ` "#/$defs/FormContinuity" ` |
| ` /$defs/Surface/properties/continuity/default ` | ` 0 ` | **Not present** |
| ` /$defs/Surface/properties/continuity/format ` | ` "uint" ` | **Not present** |
| ` /$defs/Surface/properties/continuity/minimum ` | ` 0 ` | **Not present** |
| ` /$defs/Surface/properties/continuity/type ` | ` "integer" ` | **Not present** |
| ` /properties/make_symmetric ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/MakeSymmetric"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/Direction3 `

**0.57.0**

Not present.

**0.61.0**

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

#### Value pair 3: ` /$defs/LengthExpr `

**0.57.0**

Not present.

**0.61.0**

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

#### Value pair 4: ` /$defs/MakeSymmetric `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "axis": {
      "description": "One of the Form's own mirror planes: 0 (YZ), 1 (XZ), 2 (XY). Give this or `plane`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "keep": {
      "$ref": "#/$defs/MirrorKeep"
    },
    "plane": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlaneOrFace"
        },
        {
          "type": "null"
        }
      ],
      "description": "Any other plane: an origin plane, a construction plane, {origin?, normal} or a picked\nplanar face {face, body?, index?}."
    },
    "tolerance": {
      "description": "In mm (0.01): the report counts differences larger than this. It changes nothing else.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 10: ` /$defs/MirrorKeep `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Which side of the mirror plane keeps its shape.",
  "oneOf": [
    {
      "const": "positive",
      "description": "The side the plane normal points to.",
      "type": "string"
    },
    {
      "const": "negative",
      "description": "The side opposite the plane normal.",
      "type": "string"
    },
    {
      "const": "average",
      "description": "Both sides meet halfway.",
      "type": "string"
    }
  ]
}
```

#### Value pair 11: ` /$defs/Plane `

**0.57.0**

Not present.

**0.61.0**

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

#### Value pair 12: ` /$defs/PlaneOrFace `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "anyOf": [
        {
          "required": [
            "body",
            "index"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "body"
                ]
              },
              {
                "required": [
                  "index"
                ]
              }
            ]
          }
        }
      ],
      "properties": {
        "body": {
          "minLength": 1,
          "type": "string"
        },
        "face": {
          "$ref": "#/$defs/Point3"
        },
        "fixed": {
          "type": "boolean"
        },
        "index": {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        "path": {
          "items": {
            "maximum": 18446744073709551615,
            "minimum": 1,
            "type": "integer"
          },
          "maxItems": 64,
          "type": "array"
        }
      },
      "required": [
        "face"
      ],
      "type": "object"
    },
    {
      "anyOf": [
        {
          "$ref": "#/$defs/Plane"
        }
      ],
      "not": {
        "required": [
          "face"
        ],
        "type": "object"
      }
    }
  ],
  "description": "A plane, or a planar face of a body {\"face\": [x, y, z] in world coordinates, \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, which the plane follows as the model changes (\"fixed\": true keeps it where the face is now). \"body\" (the picked body's world name) and \"index\" (the face's index in it) pick the face exactly and go together; \"path\" is the occurrence path of the body's placement, at most 64 ids."
}
```

#### Value pair 13: ` /$defs/Point3 `

**0.57.0**

Not present.

**0.61.0**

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

#### Value pair 14: ` /$defs/PointExpr3 `

**0.57.0**

Not present.

**0.61.0**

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

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/make_symmetric ` | **Not present** | ` {"description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."} ` |
| ` /properties/repair ` | **Not present** | ` {"description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).", "type": ["string", "null"]} ` |
| ` /properties/symmetry/description ` | **Not present** | ` "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included." ` |
| ` /properties/symmetry_plane ` | **Not present** | ` {"description": "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe."} ` |

Native metadata comparison only; runtime compatibility is not verified.
