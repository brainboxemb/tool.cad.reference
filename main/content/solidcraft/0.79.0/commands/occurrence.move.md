{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "occurrence.move",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/occurrence.move.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/occurrence.move.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/occurrence.move.json)

## Input JSON Schema

Move an occurrence: by \`translate\`, or turned by \`angle\` about \`axis\` through \`origin\`, or by a rigid \`matrix\` instead of those. Nested occurrences' definitions stay shared. A grounded occurrence refuses unless \`move\_grounded\` is true. When joints hold it to something fixed and put it back, the reply says so (\`reverted\`).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | Yes | The occurrence, by id or name. |  |
| ` angle ` | [` MoveAngle `](#input-json-schema-type-moveangle) | No | The turn about \`axis\`: radians, or an angle expression. Default: 0. Not with \`matrix\`. |  |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) | No | The axis to turn about, not zero when \`angle\` is. Default: Z. Not with \`matrix\`. |  |
| ` base_transform ` | [` BaseTransform `](#input-json-schema-type-basetransform) | No | The transform the move starts from, in place of the occurrence's current one (what a drag in the Browser passes). |  |
| ` capture ` | ` boolean \| null ` | No | \`true\` makes the move the occurrence's placement now; \`false\` keeps it pending until \`component.capture\_position\`. Default: \`true\`. | default: ` null ` |
| ` keep_joints ` | ` boolean \| null ` | No | \`true\` keeps the joints that hold the occurrence (#24112): its rigid joints are changed in place (same names, same partners) to hold it where the move puts it, as \`joint.edit\`'s \`translate\_world\` would. A move by translation only; a joint that is not a plain rigid one toward the fixed parts refuses the move (what the part carries follows it). An offset that follows an expression keeps it, with the shift added to it. One undo step. Default: \`false\` (the joints put it back, \`reverted\`). | default: ` null ` |
| ` matrix ` | [` MoveMatrixExprs `](#input-json-schema-type-movematrixexprs) | No | A rigid move instead of \`translate\`, \`axis\`, \`angle\` and \`origin\`: a rotation and a translation. One that is a rotation only up to \`tolerance\` is made exact; a scale, shear or mirror is refused. Its translation column may be length expressions (#8192). |  |
| ` move_grounded ` | ` boolean \| null ` | No | \`true\` moves a grounded occurrence, which stays grounded. Default: \`false\`, which refuses. | default: ` null ` |
| ` origin ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | No | The point the turn is about, in mm, numbers or length expressions (kept when they name parameters, as \`translate\`'s are). Default: the origin. Not with \`matrix\`. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64), ending in \`occurrence\`. Needed with \`space: world\` for a placement inside a component placed more than once. |  |
| ` space ` | [` MoveSpace `](#input-json-schema-type-movespace) | No | The frame of the move: \`local\` is the parent's (the placement's own), \`world\` is world coordinates. Default: \`local\`. |  |
| ` to ` | [` MoveTo `](#input-json-schema-type-moveto) \| ` null ` | No | Absolute placement (#12150): where the occurrence goes in \`space\`, not a move. Not with \`translate\`, \`axis\`, \`angle\`, \`origin\`, \`matrix\`, \`to\_matrix\` or \`base\_transform\`. |  |
| ` to_matrix ` | [` MoveMatrix `](#input-json-schema-type-movematrix) | No | Absolute placement as a rigid matrix, in the form \`matrix\` takes: where the occurrence goes in \`space\`, not a move. Not with \`translate\`, \`axis\`, \`angle\`, \`origin\`, \`matrix\`, \`to\` or \`base\_transform\`. |  |
| ` tolerance ` | [` MatrixTolerance `](#input-json-schema-type-matrixtolerance) \| ` null ` | No | With \`matrix\` or \`to\_matrix\`: the largest accepted \|RᵀR − I\| per entry. Default: 1e-9. Read only with those. |  |
| ` translate ` | [` PointExpr3 `](#input-json-schema-type-pointexpr3) | No | Move by this much, in mm: numbers or length expressions. An occurrence moved by expressions that name parameters keeps them and moves with them. Default: no move. Not with \`matrix\`. |  |
| ` until_contact ` | [` UntilContact `](#input-json-schema-type-untilcontact) \| ` null ` | No | Stop at contact (#32341): \`translate\` gives the direction and the longest travel, and the occurrence moves along it only as far as it can before one of its bodies comes within \`clearance\` of another body, found on each moving body's exact swept volume, so nothing is passed through. A body it touches, or is within \`clearance\` of, where it starts stops it only where the move brings them closer, so it can slide along that body or away from it; a body it overlaps where it starts does not stop it, so a plug partly in its socket can be pushed home. Expressions in \`translate\` are not kept. A translation only, captured: not with \`axis\`, \`angle\`, \`origin\`, \`matrix\`, \`to\`, \`to\_matrix\`, \`base\_transform\`, \`keep\_joints\` or \`capture: false\`. The reply's \`until\_contact\` says how far it moved and what stopped it. |  |


### Structure: ` to `

- ` anyOf 1 ` — [` MoveTo `](#input-json-schema-type-moveto)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` MatrixTolerance `](#input-json-schema-type-matrixtolerance)
- ` anyOf 2 ` — ` null `

### Structure: ` until_contact `

- ` anyOf 1 ` — [` UntilContact `](#input-json-schema-type-untilcontact)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type BaseTransform

` array ` of (` array ` of (` number `))

A 4x4 matrix as 4 columns of 4 numbers, as a placement's \`transform\` is given (the translation is the last column): finite, affine (the fourth number of the first three columns is 0, of the last column 1) and invertible. minItems: ` 4 `; maxItems: ` 4 `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type MatrixTolerance

` number `

A number above 0 and at most 0.001. maximum: ` 0.001 `; exclusiveMinimum: ` 0 `


#### Input JSON Schema type MoveAngle

` number \| string `

An angle in radians (a number) or an angle expression such as "30 deg".


#### Input JSON Schema type MoveMatrix

` array ` of (` number `) \| ` array ` of (` number `) \| ` array ` of (` array ` of (` number `))

A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 12 `; maxItems: ` 12 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 16 `; maxItems: ` 16 `
    - ` Array item ` — ` number `
- ` anyOf 3 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `

#### Input JSON Schema type MoveMatrixExprs

` array<never> ` \| ` array<never> ` \| ` array<never> `

A rigid move as a row-major 3x4 (12 numbers) or 4x4 (16 numbers) matrix, flat or as 3 or 4 rows of 4. The translation column (the 4th entry of each of the first three rows) may be a number in mm or a length expression; one that names a parameter is kept, and the occurrence follows the parameter.

- ` anyOf 1 ` — ` array<never> `: minItems: ` 12 `; maxItems: ` 12 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` number `
    - ` Item 2 ` — ` number `
    - ` Item 3 ` — ` number `
    - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 5 ` — ` number `
    - ` Item 6 ` — ` number `
    - ` Item 7 ` — ` number `
    - ` Item 8 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 9 ` — ` number `
    - ` Item 10 ` — ` number `
    - ` Item 11 ` — ` number `
    - ` Item 12 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` array<never> `: minItems: ` 16 `; maxItems: ` 16 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` number `
    - ` Item 2 ` — ` number `
    - ` Item 3 ` — ` number `
    - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 5 ` — ` number `
    - ` Item 6 ` — ` number `
    - ` Item 7 ` — ` number `
    - ` Item 8 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 9 ` — ` number `
    - ` Item 10 ` — ` number `
    - ` Item 11 ` — ` number `
    - ` Item 12 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 13 ` — ` number `
    - ` Item 14 ` — ` number `
    - ` Item 15 ` — ` number `
    - ` Item 16 ` — ` number `
- ` anyOf 3 ` — ` array<never> `: minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` never `
    - ` Item 1 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 2 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 3 ` — ` array<never> `: minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` never `
        - ` Item 1 ` — ` number `
        - ` Item 2 ` — ` number `
        - ` Item 3 ` — ` number `
        - ` Item 4 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
    - ` Item 4 ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `

#### Input JSON Schema type MoveSpace

` string `

Which frame \`occurrence.move\` reads its move in: \`local\` or \`world\`. enum: ` ["local", "world"] `


#### Input JSON Schema type MoveTo

` object `

\`occurrence.move\`'s \`to\`: a placement as a position and a turn about an axis through it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` position ` | [` Point3 `](#input-json-schema-type-point3) | Yes | Where the occurrence's origin goes, in mm. |  |
| ` angle ` | [` MoveAngle `](#input-json-schema-type-moveangle) \| ` null ` | No | The turn about \`axis\`: radians, or an angle expression. Default: 0. |  |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No | The axis of its turn from the frame's axes. Default: Z. |  |


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PointExpr3

` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)) \| ` object `

A point: \[x, y, z\] or \{"x", "y", "z"\}, each a number in mm or a length expression.

- ` anyOf 1 ` — ` array ` of ([` LengthExpr `](#input-json-schema-type-lengthexpr)): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` object `
    - ` x ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` y ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)
    - ` z ` — [` LengthExpr `](#input-json-schema-type-lengthexpr) (required in this object)

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type UntilContact

` object `

\`occurrence.move\`'s \`until\_contact\`: what the occurrence stops at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` against ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies or occurrences (ids or names) it may meet. Default: every other solid body. |  |
| ` clearance ` | ` number \| null ` | No | Stop this far short of touching, in mm. Default: 0. | minimum: ` 0.0 `; maximum: ` 1000000.0 `; format: ` "double" ` |
| ` tolerance ` | ` number \| null ` | No | How close to the stop the move ends, in mm: it ends on the clear side, at most this far from it. Above 0, at most 1. Default: 0.01. | maximum: ` 1 `; exclusiveMinimum: ` 0 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "BaseTransform": {
      "description": "A 4x4 matrix as 4 columns of 4 numbers, as a placement's `transform` is given (the translation is the last column): finite, affine (the fourth number of the first three columns is 0, of the last column 1) and invertible.",
      "items": {
        "items": {
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    },
    "Direction3": {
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
    },
    "LengthExpr": {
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
    },
    "MatrixTolerance": {
      "description": "A number above 0 and at most 0.001.",
      "exclusiveMinimum": 0,
      "maximum": 0.001,
      "type": "number"
    },
    "MoveAngle": {
      "description": "An angle in radians (a number) or an angle expression such as \"30 deg\".",
      "type": [
        "number",
        "string"
      ]
    },
    "MoveMatrix": {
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
    },
    "MoveMatrixExprs": {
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
    },
    "MoveSpace": {
      "description": "Which frame `occurrence.move` reads its move in: `local` or `world`.",
      "enum": [
        "local",
        "world"
      ],
      "type": "string"
    },
    "MoveTo": {
      "additionalProperties": false,
      "description": "`occurrence.move`'s `to`: a placement as a position and a turn about an axis through it.",
      "properties": {
        "angle": {
          "anyOf": [
            {
              "$ref": "#/$defs/MoveAngle"
            },
            {
              "type": "null"
            }
          ],
          "description": "The turn about `axis`: radians, or an angle expression. Default: 0."
        },
        "axis": {
          "anyOf": [
            {
              "$ref": "#/$defs/Direction3"
            },
            {
              "type": "null"
            }
          ],
          "description": "The axis of its turn from the frame's axes. Default: Z."
        },
        "position": {
          "$ref": "#/$defs/Point3",
          "description": "Where the occurrence's origin goes, in mm."
        }
      },
      "required": [
        "position"
      ],
      "type": "object"
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "Point3": {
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
    },
    "PointExpr3": {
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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    },
    "UntilContact": {
      "additionalProperties": false,
      "description": "`occurrence.move`'s `until_contact`: what the occurrence stops at.",
      "properties": {
        "against": {
          "anyOf": [
            {
              "$ref": "#/$defs/StringList"
            },
            {
              "type": "null"
            }
          ],
          "description": "The bodies or occurrences (ids or names) it may meet. Default: every other solid body."
        },
        "clearance": {
          "description": "Stop this far short of touching, in mm. Default: 0.",
          "format": "double",
          "maximum": 1000000.0,
          "minimum": 0.0,
          "type": [
            "number",
            "null"
          ]
        },
        "tolerance": {
          "description": "How close to the stop the move ends, in mm: it ends on the clear side, at most this far\nfrom it. Above 0, at most 1. Default: 0.01.",
          "exclusiveMinimum": 0,
          "maximum": 1,
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "not": {
        "required": [
          "matrix",
          "translate"
        ]
      }
    },
    {
      "not": {
        "required": [
          "matrix",
          "axis"
        ]
      }
    },
    {
      "not": {
        "required": [
          "matrix",
          "angle"
        ]
      }
    },
    {
      "not": {
        "required": [
          "matrix",
          "origin"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "translate"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "axis"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "angle"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "origin"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "matrix"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "base_transform"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "translate"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "axis"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "angle"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "origin"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "matrix"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to_matrix",
          "base_transform"
        ]
      }
    },
    {
      "not": {
        "required": [
          "to",
          "to_matrix"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "axis"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "angle"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "origin"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "matrix"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "to"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "to_matrix"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "base_transform"
        ]
      }
    },
    {
      "not": {
        "required": [
          "until_contact",
          "keep_joints"
        ]
      }
    }
  ],
  "dependentRequired": {
    "until_contact": [
      "translate"
    ]
  },
  "description": "Move an occurrence: by `translate`, or turned by `angle` about `axis` through `origin`, or by\na rigid `matrix` instead of those. Nested occurrences' definitions stay shared. A grounded\noccurrence refuses unless `move_grounded` is true. When joints hold it to something fixed and\nput it back, the reply says so (`reverted`).",
  "properties": {
    "angle": {
      "$ref": "#/$defs/MoveAngle",
      "description": "The turn about `axis`: radians, or an angle expression. Default: 0. Not with `matrix`."
    },
    "axis": {
      "$ref": "#/$defs/Direction3",
      "description": "The axis to turn about, not zero when `angle` is. Default: Z. Not with `matrix`."
    },
    "base_transform": {
      "$ref": "#/$defs/BaseTransform",
      "description": "The transform the move starts from, in place of the occurrence's current one (what a drag\nin the Browser passes)."
    },
    "capture": {
      "default": null,
      "description": "`true` makes the move the occurrence's placement now; `false` keeps it pending until\n`component.capture_position`. Default: `true`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "keep_joints": {
      "default": null,
      "description": "`true` keeps the joints that hold the occurrence (#24112): its rigid joints are changed in\nplace (same names, same partners) to hold it where the move puts it, as `joint.edit`'s\n`translate_world` would. A move by translation only; a joint that is not a plain rigid one\ntoward the fixed parts refuses the move (what the part carries follows it). An offset that\nfollows an expression keeps it, with the shift added to it. One undo step.\nDefault: `false` (the joints put it back, `reverted`).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "matrix": {
      "$ref": "#/$defs/MoveMatrixExprs",
      "description": "A rigid move instead of `translate`, `axis`, `angle` and `origin`: a rotation and a\ntranslation. One that is a rotation only up to `tolerance` is made exact; a scale, shear or\nmirror is refused. Its translation column may be length expressions (#8192)."
    },
    "move_grounded": {
      "default": null,
      "description": "`true` moves a grounded occurrence, which stays grounded. Default: `false`, which refuses.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The occurrence, by id or name."
    },
    "origin": {
      "$ref": "#/$defs/PointExpr3",
      "description": "The point the turn is about, in mm, numbers or length expressions (kept when they name\nparameters, as `translate`'s are). Default: the origin. Not with `matrix`."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The occurrence's exact placement, as occurrence ids from the top of the design (1 to 64),\nending in `occurrence`. Needed with `space: world` for a placement inside a component\nplaced more than once."
    },
    "space": {
      "$ref": "#/$defs/MoveSpace",
      "description": "The frame of the move: `local` is the parent's (the placement's own), `world` is world\ncoordinates. Default: `local`."
    },
    "to": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveTo"
        },
        {
          "type": "null"
        }
      ],
      "description": "Absolute placement (#12150): where the occurrence goes in `space`, not a move. Not with\n`translate`, `axis`, `angle`, `origin`, `matrix`, `to_matrix` or `base_transform`."
    },
    "to_matrix": {
      "$ref": "#/$defs/MoveMatrix",
      "description": "Absolute placement as a rigid matrix, in the form `matrix` takes: where the occurrence goes\nin `space`, not a move. Not with `translate`, `axis`, `angle`, `origin`, `matrix`, `to` or\n`base_transform`."
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/MatrixTolerance"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `matrix` or `to_matrix`: the largest accepted |RᵀR − I| per entry. Default: 1e-9.\nRead only with those."
    },
    "translate": {
      "$ref": "#/$defs/PointExpr3",
      "description": "Move by this much, in mm: numbers or length expressions. An occurrence moved by\nexpressions that name parameters keeps them and moves with them. Default: no move. Not with\n`matrix`."
    },
    "until_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/UntilContact"
        },
        {
          "type": "null"
        }
      ],
      "description": "Stop at contact (#32341): `translate` gives the direction and the longest travel, and the\noccurrence moves along it only as far as it can before one of its bodies comes within\n`clearance` of another body, found on each moving body's exact swept volume, so nothing is\npassed through. A body it touches, or is within `clearance` of, where it starts stops it\nonly where the move brings them closer, so it can slide along that body or away from it; a\nbody it overlaps where it starts does not stop it, so a plug partly in its socket can be\npushed home. Expressions\nin `translate` are not kept. A translation only, captured: not with `axis`, `angle`,\n`origin`, `matrix`, `to`, `to_matrix`, `base_transform`, `keep_joints` or\n`capture: false`. The reply's `until_contact` says how far it moved and what stopped it."
    }
  },
  "required": [
    "occurrence"
  ],
  "title": "MoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.move\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` pending ` | ` boolean ` | Yes | Whether the move is pending, not captured. |  |
| ` transform ` | ` array ` of (` array ` of (` number `)) | Yes | Its placement in its parent now, as a 4×4 matrix (its pending one with \`capture: false\`). | minItems: ` 4 `; maxItems: ` 4 ` |
| ` angle_note ` | ` string \| null ` | No | When \`angle\` or \`to.angle\` was a plain number: that it was read as radians, the turn in degrees, and how to give degrees instead. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reverted ` | ` boolean ` | No | Present, and \`true\`, when joints hold the occurrence to something fixed and put it back: \`transform\` is where it is. |  |
| ` until_contact ` | [` UntilContactResult `](#output-json-schema-type-untilcontactresult) \| ` null ` | No | With \`until\_contact\`: how far the occurrence moved and what stopped it. |  |
| ` warning ` | ` string \| null ` | No | With \`reverted\`, or for a pending move that the joints will not keep: the joint that holds the occurrence and what to change instead. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` transform `

- ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
    - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` until_contact `

- ` anyOf 1 ` — [` UntilContactResult `](#output-json-schema-type-untilcontactresult)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type BodyPair

` object `

Two bodies, by world name.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes |  |  |
| ` b ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type UntilContactResult

` object `

What \`occurrence.move\` with \`until\_contact\` did.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` overlapping_at_start ` | ` array ` of ([` BodyPair `](#output-json-schema-type-bodypair)) | Yes | Pairs overlapping where it started: they did not stop it. |  |
| ` requested_mm ` | ` number ` | Yes | The length of \`translate\`: the longest it could have moved, in mm. | format: ` "double" ` |
| ` stopped_by ` | [` BodyPair `](#output-json-schema-type-bodypair) \| ` null ` | Yes | The pair it stopped at: a body of the occurrence (\`a\`) and the body it met (\`b\`). \`null\` when it met nothing and moved the whole of \`translate\`. |  |
| ` touching_at_start ` | ` array ` of ([` BodyPair `](#output-json-schema-type-bodypair)) | Yes | Pairs touching, or within \`clearance\`, where it started: they stopped it only where the move brought them closer. |  |
| ` travel_mm ` | ` number ` | Yes | How far it moved along \`translate\`, in mm: 0 when joints put it back (\`reverted\`). | format: ` "double" ` |
| ` unchecked ` | ` array ` of ([` BodyPair `](#output-json-schema-type-bodypair)) | Yes | Pairs whose distance could not be measured (a mesh or open body): they did not stop it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyPair": {
      "description": "Two bodies, by world name.",
      "properties": {
        "a": {
          "type": "string"
        },
        "b": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "a",
        "b"
      ],
      "type": "object"
    },
    "UntilContactResult": {
      "description": "What `occurrence.move` with `until_contact` did.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "overlapping_at_start": {
          "description": "Pairs overlapping where it started: they did not stop it.",
          "items": {
            "$ref": "#/$defs/BodyPair"
          },
          "type": "array"
        },
        "requested_mm": {
          "description": "The length of `translate`: the longest it could have moved, in mm.",
          "format": "double",
          "type": "number"
        },
        "stopped_by": {
          "anyOf": [
            {
              "$ref": "#/$defs/BodyPair"
            },
            {
              "type": "null"
            }
          ],
          "description": "The pair it stopped at: a body of the occurrence (`a`) and the body it met (`b`). `null`\nwhen it met nothing and moved the whole of `translate`."
        },
        "touching_at_start": {
          "description": "Pairs touching, or within `clearance`, where it started: they stopped it only where the\nmove brought them closer.",
          "items": {
            "$ref": "#/$defs/BodyPair"
          },
          "type": "array"
        },
        "travel_mm": {
          "description": "How far it moved along `translate`, in mm: 0 when joints put it back (`reverted`).",
          "format": "double",
          "type": "number"
        },
        "unchecked": {
          "description": "Pairs whose distance could not be measured (a mesh or open body): they did not stop it.",
          "items": {
            "$ref": "#/$defs/BodyPair"
          },
          "type": "array"
        }
      },
      "required": [
        "travel_mm",
        "requested_mm",
        "stopped_by",
        "touching_at_start",
        "overlapping_at_start",
        "unchecked"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.move` returns.",
  "properties": {
    "angle_note": {
      "description": "When `angle` or `to.angle` was a plain number: that it was read as radians, the turn in\ndegrees, and how to give degrees instead.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "occurrence": {
      "description": "The occurrence, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "pending": {
      "description": "Whether the move is pending, not captured.",
      "type": "boolean"
    },
    "reverted": {
      "description": "Present, and `true`, when joints hold the occurrence to something fixed and put it back:\n`transform` is where it is.",
      "type": "boolean"
    },
    "transform": {
      "description": "Its placement in its parent now, as a 4×4 matrix (its pending one with `capture: false`).",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 4,
        "minItems": 4,
        "type": "array"
      },
      "maxItems": 4,
      "minItems": 4,
      "type": "array"
    },
    "until_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/UntilContactResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `until_contact`: how far the occurrence moved and what stopped it."
    },
    "warning": {
      "description": "With `reverted`, or for a pending move that the joints will not keep: the joint that holds the\noccurrence and what to change instead.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "occurrence",
    "transform",
    "pending"
  ],
  "title": "MoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence; path?: exact placement; space?: local|world (default local); translate?: [x,y,z] (numbers or length expressions: an occurrence moved by expressions that name parameters keeps them and moves with them when the parameters change, along the axes the move was given in; other moves of it stay; a parameter they use can't be deleted, and a renamed one carries into them); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or "30 deg", origin?: [x,y,z] (numbers or length expressions, kept like translate's: the point the turn is about moves the part by what the turn leaves behind when a parameter in it changes); to?: {position: [x,y,z], axis?: [x,y,z], angle?} or to_matrix?: [12 or 16 numbers] (absolute placement: where it goes in space, not a move; row-major like matrix, so component.list's column-major transform goes in transposed; not with translate/axis/angle/origin/matrix); matrix?: [12 or 16 numbers] (instead of translate/axis/angle/origin: a rigid move as a row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, its translation column (entries 4, 8 and 12) numbers or length expressions that are kept and followed like translate's; one that is a rotation only up to rounding is orthonormalised, a scale, shear or mirror is refused); tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); capture?: bool (default true; false keeps it pending until Capture Position); move_grounded?: bool (default false: a grounded occurrence refuses; true moves it and it stays grounded). Nested occurrence definitions remain shared. Replies {occurrence, transform, pending} (with capture: false, also a warning when joints will put it back at the capture); when joints hold it to something fixed and put it back, transform is where it is and the reply adds reverted: true and a warning naming the joint. keep_joints?: true changes the plain rigid joints holding it in place (same names and partners) so they hold it where a translation puts it, as joint.edit translate_world, an offset that follows an expression keeping it with the shift added; a joint toward the fixed parts that is not plain rigid refuses the move, and parts it carries follow; one undo step (default false). until_contact?: {against?: [bodies or occurrences] (default every other solid body), clearance?: mm (default 0: stop this far short of touching), tolerance?: mm (above 0, at most 1, default 0.01)}: translate gives the direction and the longest travel, and the occurrence moves only as far as it can before one of its bodies comes within clearance of another, on the exact bodies (it ends on the clear side, within tolerance of the stop); found on the exact swept volume of each moving body, so nothing is passed through and no contact is missed; a body it touches, or is within clearance of, where it starts stops it only where the move brings them closer (into each other, when touching), one it overlaps does not stop it (a plug partly in its socket is pushed home); a body that cannot be swept refuses the move; translate's expressions are not kept; not with axis, angle, origin, matrix, to, to_matrix, base_transform, keep_joints or capture: false; the reply adds until_contact: {travel_mm (0 when joints put it back: reverted), requested_mm, stopped_by: {a: a body of the occurrence, b} | null (it met nothing and moved the whole translate), touching_at_start, overlapping_at_start, unchecked: [{a, b}] (mesh or open bodies: not measured, never a stop)}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "occurrence.move",
  "label": "Move Occurrence",
  "panel": "",
  "params": "occurrence; path?: exact placement; space?: local|world (default local); translate?: [x,y,z] (numbers or length expressions: an occurrence moved by expressions that name parameters keeps them and moves with them when the parameters change, along the axes the move was given in; other moves of it stay; a parameter they use can't be deleted, and a renamed one carries into them); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or \"30 deg\", origin?: [x,y,z] (numbers or length expressions, kept like translate's: the point the turn is about moves the part by what the turn leaves behind when a parameter in it changes); to?: {position: [x,y,z], axis?: [x,y,z], angle?} or to_matrix?: [12 or 16 numbers] (absolute placement: where it goes in space, not a move; row-major like matrix, so component.list's column-major transform goes in transposed; not with translate/axis/angle/origin/matrix); matrix?: [12 or 16 numbers] (instead of translate/axis/angle/origin: a rigid move as a row-major 3x4 rotation-and-translation or 4x4 matrix, flat or as rows, its translation column (entries 4, 8 and 12) numbers or length expressions that are kept and followed like translate's; one that is a rotation only up to rounding is orthonormalised, a scale, shear or mirror is refused); tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); capture?: bool (default true; false keeps it pending until Capture Position); move_grounded?: bool (default false: a grounded occurrence refuses; true moves it and it stays grounded). Nested occurrence definitions remain shared. Replies {occurrence, transform, pending} (with capture: false, also a warning when joints will put it back at the capture); when joints hold it to something fixed and put it back, transform is where it is and the reply adds reverted: true and a warning naming the joint. keep_joints?: true changes the plain rigid joints holding it in place (same names and partners) so they hold it where a translation puts it, as joint.edit translate_world, an offset that follows an expression keeping it with the shift added; a joint toward the fixed parts that is not plain rigid refuses the move, and parts it carries follow; one undo step (default false). until_contact?: {against?: [bodies or occurrences] (default every other solid body), clearance?: mm (default 0: stop this far short of touching), tolerance?: mm (above 0, at most 1, default 0.01)}: translate gives the direction and the longest travel, and the occurrence moves only as far as it can before one of its bodies comes within clearance of another, on the exact bodies (it ends on the clear side, within tolerance of the stop); found on the exact swept volume of each moving body, so nothing is passed through and no contact is missed; a body it touches, or is within clearance of, where it starts stops it only where the move brings them closer (into each other, when touching), one it overlaps does not stop it (a plug partly in its socket is pushed home); a body that cannot be swept refuses the move; translate's expressions are not kept; not with axis, angle, origin, matrix, to, to_matrix, base_transform, keep_joints or capture: false; the reply adds until_contact: {travel_mm (0 when joints put it back: reverted), requested_mm, stopped_by: {a: a body of the occurrence, b} | null (it met nothing and moved the whole translate), touching_at_start, overlapping_at_start, unchecked: [{a, b}] (mesh or open bodies: not measured, never a stop)}",
  "ribbon": [
    {
      "group": "Position",
      "in_menu": false,
      "label": "Move",
      "tab": "Assemble"
    },
    {
      "group": "Position",
      "in_menu": false,
      "label": "Move",
      "tab": "Assemble Mode"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
