{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "construct.axis.through_cylinder — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-construct.axis.through_cylinder.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/construct.axis.through_cylinder.md)

[Current command](../commands/construct.axis.through_cylinder.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Plane/anyOf ` | See value pair 2 | See value pair 2 |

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

Native metadata comparison only; runtime compatibility is not verified.
