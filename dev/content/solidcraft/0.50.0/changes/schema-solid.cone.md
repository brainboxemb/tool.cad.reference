{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.cone — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.cone.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.cone.md)

[Current command](../commands/solid.cone.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/AxisDir ` | See value pair 1 | See value pair 1 |
| ` /$defs/AxisDirExpr ` | See value pair 2 | See value pair 2 |
| ` /$defs/NumberExpr ` | See value pair 3 | See value pair 3 |
| ` /$defs/Point3 ` | See value pair 4 | See value pair 4 |
| ` /properties/axis/$ref ` | ` "#/$defs/AxisDir" ` | ` "#/$defs/AxisDirExpr" ` |
| ` /properties/axis/description ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /$defs/AxisDir `

**0.49.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "$ref": "#/$defs/Point3"
    }
  ],
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
}
```

**0.50.0**

Not present.

#### Value pair 2: ` /$defs/AxisDirExpr `

**0.49.0**

Not present.

**0.50.0**

```json
{
  "anyOf": [
    {
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    {
      "items": {
        "anyOf": [
          {
            "type": "number"
          },
          {
            "$ref": "#/$defs/NumberExpr"
          }
        ]
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
        },
        "y": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
        },
        "z": {
          "anyOf": [
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/NumberExpr"
            }
          ]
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
  "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero, each a number or an expression with no unit such as \"-sin(t)\" (a parameter added as a plain number is a length: \"n / 1 mm\")."
}
```

#### Value pair 3: ` /$defs/NumberExpr `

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
  "description": "A number with no unit, or an expression such as \"k / 2\"."
}
```

#### Value pair 4: ` /$defs/Point3 `

**0.49.0**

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

**0.50.0**

Not present.

#### Value pair 6: ` /properties/axis/description `

**0.49.0**

```json
"The direction `height` is measured along: from the base towards the top when `height` is\npositive. Default: Z."
```

**0.50.0**

```json
"The direction `height` is measured along: from the base towards the top when `height` is\npositive. X, Y, Z or `[x, y, z]`, each a number or an expression with no unit\n(`[\"0\", \"-sin(t)\", \"-cos(t)\"]`), which the cone follows as the parameters change. A\nparameter added as a plain number is a length: divide it by its unit (`\"n / 1 mm\"`).\nDefault: Z."
```

Native metadata comparison only; runtime compatibility is not verified.
