{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "file.insert_step — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-file.insert_step.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/file.insert_step.md)

[Current command](../commands/file.insert_step.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /$defs/LengthExpr ` | See value pair 1 | See value pair 1 |
| ` /$defs/MoveMatrix ` | See value pair 2 | See value pair 2 |
| ` /$defs/MoveMatrixExprs ` | See value pair 3 | See value pair 3 |
| ` /properties/matrix/anyOf ` | ` [{"$ref": "#/$defs/MoveMatrix"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/MoveMatrixExprs"}, {"type": "null"}] ` |
| ` /properties/matrix/description ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/LengthExpr `

**0.42.0**

Not present.

**0.43.0**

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

#### Value pair 2: ` /$defs/MoveMatrix `

**0.42.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 12,
      "minItems": 12,
      "type": "array"
    },
    {
      "items": {
        "type": "number"
      },
      "maxItems": 16,
      "minItems": 16,
      "type": "array"
    },
    {
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 3,
      "type": "array"
    }
  ],
  "description": "A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4."
}
```

**0.43.0**

Not present.

#### Value pair 3: ` /$defs/MoveMatrixExprs `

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

#### Value pair 5: ` /properties/matrix/description `

**0.42.0**

```json
"Where the import goes in the active component, as a rigid move applied after `up`: a\nrow-major 3×4 (12 numbers) or 4×4 (16 numbers) matrix, flat or as rows, as\n`occurrence.move` takes it. The reply gives the placement it made as `transform`."
```

**0.43.0**

```json
"Where the import goes in the active component, as a rigid move applied after `up`: a\nrow-major 3×4 (12 numbers) or 4×4 (16 numbers) matrix, flat or as rows, as\n`occurrence.move` takes it; its translation column may be length expressions that name\nparameters, which the import then follows (#8192). The reply gives the placement it\nmade as `transform`."
```

Native metadata comparison only; runtime compatibility is not verified.
