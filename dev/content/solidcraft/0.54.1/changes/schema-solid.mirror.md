{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.mirror — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-solid.mirror.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/solid.mirror.md)

[Current command](../commands/solid.mirror.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Plane/anyOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/PlaneOrFace ` | See value pair 3 | See value pair 3 |
| ` /properties/plane/$ref ` | ` "#/$defs/Plane" ` | ` "#/$defs/PlaneOrFace" ` |
| ` /properties/plane/description ` | ` "The plane to mirror across. The mirror follows a construction plane, and an explicit\nplane's origin given as length expressions." ` | ` "The plane to mirror across. A picked planar face, construction plane or an explicit\nplane's origin given as length expressions is followed on rebuild." ` |

#### Value pair 1: ` /$defs/Direction3 `

**0.53.0**

Not present.

**0.54.1**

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

#### Value pair 2: ` /$defs/Plane/anyOf `

**0.53.0**

```json
[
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
]
```

**0.54.1**

```json
[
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
]
```

#### Value pair 3: ` /$defs/PlaneOrFace `

**0.53.0**

Not present.

**0.54.1**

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

Native metadata comparison only; runtime compatibility is not verified.
