{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/component.insert_design.md)

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/MatrixTolerance ` | **Not present** | ` {"description": "A number above 0 and at most 0.001.", "exclusiveMinimum": 0, "maximum": 0.001, "type": "number"} ` |
| ` /$defs/MoveAngle ` | **Not present** | ` {"description": "An angle in radians (a number) or an angle expression such as \"30 deg\".", "type": ["number", "string"]} ` |
| ` /$defs/MoveMatrixExprs ` | See value pair 4 | See value pair 4 |
| ` /$defs/Point3 ` | See value pair 5 | See value pair 5 |
| ` /properties/angle ` | **Not present** | `` {"$ref": "#/$defs/MoveAngle", "description": "The turn about `axis`: radians (a number) or an angle expression such as \"90 deg\". Default: 0.\nNot with `matrix` or `to_matrix`."} `` |
| ` /properties/axis ` | **Not present** | `` {"$ref": "#/$defs/Point3", "description": "The axis to turn about. Default: [0, 0, 1]. Not with `matrix` or `to_matrix`."} `` |
| ` /properties/matrix ` | See value pair 8 | See value pair 8 |
| ` /properties/origin ` | **Not present** | `` {"$ref": "#/$defs/Point3", "description": "The point the turn is about, in mm. Default: [0, 0, 0]. Not with `matrix` or `to_matrix`."} `` |
| ` /properties/to_matrix ` | See value pair 10 | See value pair 10 |
| ` /properties/tolerance ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/MatrixTolerance"}, {"type": "null"}], "description": "With `matrix` or `to_matrix`: largest accepted \|RᵀR − I\| per entry (default 1e-9, at most 1e-3)."} `` |
| ` /properties/translate/description ` | `` "Where to place it, in mm from the parent's origin. Default: [0, 0, 0], also with `reuse`." `` | `` "Where to place it, in mm from the parent's origin. Default: [0, 0, 0], also with `reuse`.\nNot with `matrix` or `to_matrix`." `` |

#### Value pair 1: ` /$defs/LengthExpr `

**0.43.0**

Not present.

**0.45.0**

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

#### Value pair 4: ` /$defs/MoveMatrixExprs `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "items": false,
      "maxItems": 12,
      "minItems": 12,
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        }
      ],
      "type": "array"
    },
    {
      "items": false,
      "maxItems": 16,
      "minItems": 16,
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        }
      ],
      "type": "array"
    },
    {
      "items": false,
      "maxItems": 4,
      "minItems": 3,
      "prefixItems": [
        {
          "items": false,
          "maxItems": 4,
          "minItems": 4,
          "prefixItems": [
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            }
          ],
          "type": "array"
        },
        {
          "items": false,
          "maxItems": 4,
          "minItems": 4,
          "prefixItems": [
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            }
          ],
          "type": "array"
        },
        {
          "items": false,
          "maxItems": 4,
          "minItems": 4,
          "prefixItems": [
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "type": "number"
            },
            {
              "$ref": "#/$defs/LengthExpr"
            }
          ],
          "type": "array"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 4,
          "minItems": 4,
          "type": "array"
        }
      ],
      "type": "array"
    }
  ],
  "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4. The translation column (the 4th entry of each of the first three rows) may be a number in mm or a length expression; one that names a parameter is kept, and the occurrence follows the parameter."
}
```

#### Value pair 5: ` /$defs/Point3 `

**0.43.0**

Not present.

**0.45.0**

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

#### Value pair 8: ` /properties/matrix `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "$ref": "#/$defs/MoveMatrixExprs",
  "description": "A rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column\nnumbers or length expressions. Not with `translate`, `axis`, `angle`, `origin` or `to_matrix`."
}
```

#### Value pair 10: ` /properties/to_matrix `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "$ref": "#/$defs/MoveMatrixExprs",
  "description": "Absolute rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column\nnumbers or length expressions. Not with `translate`, `axis`, `angle`, `origin` or `matrix`."
}
```

Native metadata comparison only; runtime compatibility is not verified.
