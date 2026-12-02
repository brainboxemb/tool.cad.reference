{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.ruled — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.ruled.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.ruled.md)

[Current command](../commands/surface.ruled.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /properties/direction/anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/Direction3 `

**0.52.0**

Not present.

**0.53.0**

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

#### Value pair 2: ` /properties/direction/anyOf `

**0.52.0**

```json
[
  {
    "$ref": "#/$defs/Point3",
    "description": "Direction mode: the rulings' direction; angle mode: the reference the angle is measured from (a pull direction for a draft). Not zero. Required in direction mode; read in no other mode but angle."
  },
  {
    "type": "null"
  }
]
```

**0.53.0**

```json
[
  {
    "$ref": "#/$defs/Direction3",
    "description": "Direction mode: the rulings' direction; angle mode: the reference the angle is measured from (a pull direction for a draft). Not zero. Required in direction mode; read in no other mode but angle."
  },
  {
    "type": "null"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
