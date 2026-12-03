{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "occurrence.align — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-occurrence.align.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/occurrence.align.md)

[Current command](../commands/occurrence.align.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/AlignPlane/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/Direction3 ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/AlignPlane/anyOf `

**0.53.0**

```json
[
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "normal": {
        "$ref": "#/$defs/Point3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "normal"
    ],
    "type": "object"
  },
  {
    "properties": {
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      },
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
    ],
    "type": "object"
  }
]
```

**0.54.1**

```json
[
  {
    "maxLength": 4096,
    "minLength": 1,
    "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
    "type": "string"
  },
  {
    "maximum": 18446744073709551615,
    "minimum": 0,
    "type": "integer"
  },
  {
    "properties": {
      "normal": {
        "$ref": "#/$defs/Direction3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "normal"
    ],
    "type": "object"
  },
  {
    "properties": {
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      },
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
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/Direction3 `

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

Native metadata comparison only; runtime compatibility is not verified.
