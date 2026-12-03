{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "construct.plane.at_angle — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-construct.plane.at_angle.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/construct.plane.at_angle.md)

[Current command](../commands/construct.plane.at_angle.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/Plane/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/Plane/anyOf `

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
