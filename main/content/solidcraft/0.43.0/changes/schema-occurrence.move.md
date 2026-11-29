{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "occurrence.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-occurrence.move.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/occurrence.move.md)

[Current command](../commands/occurrence.move.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/MoveMatrixExprs ` | See value pair 1 | See value pair 1 |
| ` /properties/matrix/$ref ` | ` "#/$defs/MoveMatrix" ` | ` "#/$defs/MoveMatrixExprs" ` |
| ` /properties/matrix/description ` | See value pair 3 | See value pair 3 |
| ` /properties/origin/$ref ` | ` "#/$defs/Point3" ` | ` "#/$defs/PointExpr3" ` |
| ` /properties/origin/description ` | `` "The point the turn is about, in mm. Default: the origin. Not with `matrix`." `` | `` "The point the turn is about, in mm, numbers or length expressions (kept when they name\nparameters, as `translate`'s are). Default: the origin. Not with `matrix`." `` |
| ` /properties/translate/description ` | `` "Move by this much, in mm. Default: no move. Not with `matrix`." `` | `` "Move by this much, in mm: numbers or length expressions. An occurrence moved by\nexpressions that name parameters keeps them and moves with them. Default: no move. Not with\n`matrix`." `` |

#### Value pair 1: ` /$defs/MoveMatrixExprs `

**0.42.0**

Not present.

**0.43.0**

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

#### Value pair 3: ` /properties/matrix/description `

**0.42.0**

```json
"A rigid move instead of `translate`, `axis`, `angle` and `origin`: a rotation and a\ntranslation. One that is a rotation only up to `tolerance` is made exact; a scale, shear or\nmirror is refused."
```

**0.43.0**

```json
"A rigid move instead of `translate`, `axis`, `angle` and `origin`: a rotation and a\ntranslation. One that is a rotation only up to `tolerance` is made exact; a scale, shear or\nmirror is refused. Its translation column may be length expressions (#8192)."
```

Native metadata comparison only; runtime compatibility is not verified.
