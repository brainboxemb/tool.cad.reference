{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.insert_design",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.insert_design.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.insert_design.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.insert_design.json)

## Input JSON Schema

Insert a design file as a new component linked to it: its solid bodies as placed in that design, and a copy of its design properties. The link remembers the file, so \`component.update\_links\` can read it again. One undo step. With \`reuse\`, a design already linked gets another occurrence instead of another link. A design that has components of its own (an assembly) comes in as a subassembly: its components and their occurrences are kept as components inside the new one, each with its part properties, so a bill of materials counts them. They stay where that design has them and the subassembly moves as one, also by a joint made to one of its components. With \`flexible\`, the design's own joints are joints here too, for the occurrence made.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | [` MoveAngle `](#input-json-schema-type-moveangle) | No | The turn about \`axis\`: radians (a number; the reply adds \`angle\_note\` saying so) or an angle expression such as "90 deg". Default: 0. Not with \`matrix\` or \`to\_matrix\`. |  |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) | No | The axis to turn about. Default: \[0, 0, 1\]. Not with \`matrix\` or \`to\_matrix\`. |  |
| ` configuration ` | [` RowRef `](#input-json-schema-type-rowref) \| ` null ` | No | Source configuration row, by name or stable id. Omitted or null follows the source's saved state. The link stores the resolved id, so renaming the row keeps the selection. |  |
| ` configuration_identity ` | ` integer \| null ` | No | Expected creation identity of the selected configuration. An unsigned integer must match its identity; null requires a legacy row without one. Omitted does not check. Requires an explicit, non-null \`configuration\`. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` document ` | ` string ` | No | The design itself, as its JSON: a design open in the session that has no file yet. Its bodies come in as they are, and the link names no file. | minLength: ` 1 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` flexible ` | ` boolean \| null ` | No | Flexible: the design's own joints are joints here too, on this occurrence's own copy of its components, so they move by them. Default: false, which is rigid: they stay as the design was saved and it moves as one. Each occurrence is one or the other on its own (also with \`reuse\`). It keeps the design's components as \`structure\` does, and can't go with \`structure: false\`. | default: ` null ` |
| ` format ` | ` string \| null ` | No | An installed importer plugin's \`plugin.entry\`, to read \`path\` with it instead of as a design (default: the importer that claims the file's extension, when \`path\` is not a design). The link keeps the plugin's id and version, so Update Links reads the file again with it. Not with \`configuration\`. | default: ` null ` |
| ` matrix ` | [` MoveMatrixExprs `](#input-json-schema-type-movematrixexprs) | No | A rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column numbers or length expressions. Not with \`translate\`, \`axis\`, \`angle\`, \`origin\` or \`to\_matrix\`. |  |
| ` name ` | ` string \| null ` | No | The component's name. Default: the design's name. | default: ` null ` |
| ` options ` | ` object \| null ` | No | The importer's declared options, as \`file.import\` takes them. Kept with the link. | default: ` null ` |
| ` origin ` | [` Point3 `](#input-json-schema-type-point3) | No | The point the turn is about, in mm. Default: \[0, 0, 0\]. Not with \`matrix\` or \`to\_matrix\`. |  |
| ` parameters ` | ` object \| null ` | No | Values to build the design with on top of the selected row: its parameter names to expressions (\`\{"length": "600 mm"\}\`; a number is in the design's unit). The link keeps them, so Update Links builds the part with them again. A value outside the limits the design declares (a range or allowed-values rule) is refused, naming the rule. Not with a file an importer reads. |  |
| ` parent ` | [` ComponentRef `](#input-json-schema-type-componentref) | No | The component to put it in, by id or name. Default: the active one. |  |
| ` path ` | ` string ` | No | The design (\`.sc\`) to link, by file path. | maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` reuse ` | ` boolean \| null ` | No | Reuse an existing link to the same file and configuration when there is one, placing another occurrence of it. Default: false. | default: ` null ` |
| ` structure ` | ` boolean \| null ` | No | Keep the design's own components as components inside the new one (a linked subassembly). Default: false: every body goes into the one new component, whatever components the design has. \`flexible\` keeps them too. | default: ` null ` |
| ` to_matrix ` | [` MoveMatrixExprs `](#input-json-schema-type-movematrixexprs) | No | Absolute rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column numbers or length expressions. Not with \`translate\`, \`axis\`, \`angle\`, \`origin\` or \`matrix\`. |  |
| ` tolerance ` | [` MatrixTolerance `](#input-json-schema-type-matrixtolerance) \| ` null ` | No | With \`matrix\` or \`to\_matrix\`: largest accepted \|RᵀR − I\| per entry (default 1e-9, at most 1e-3). |  |
| ` translate ` | [` Translation `](#input-json-schema-type-translation) \| ` null ` | No | Where to place it, in mm from the parent's origin. Default: \[0, 0, 0\], also with \`reuse\`. Not with \`matrix\` or \`to\_matrix\`. |  |


### Structure: ` configuration `

- ` anyOf 1 ` — [` RowRef `](#input-json-schema-type-rowref)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` MatrixTolerance `](#input-json-schema-type-matrixtolerance)
- ` anyOf 2 ` — ` null `

### Structure: ` translate `

- ` anyOf 1 ` — [` Translation `](#input-json-schema-type-translation)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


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

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type RowRef

` string ` \| ` integer `

A configuration row: its name, or its id as \`config.table\` lists it.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type Translation

` array ` of (` number `) \| ` object `

A distance in mm, as \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    "RowRef": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "A configuration row: its name, or its id as `config.table` lists it."
    },
    "Translation": {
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
      "description": "A distance in mm, as [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "required": [
              "configuration_identity"
            ]
          }
        },
        {
          "properties": {
            "configuration": {
              "not": {
                "type": "null"
              }
            }
          },
          "required": [
            "configuration"
          ]
        }
      ]
    }
  ],
  "anyOf": [
    {
      "required": [
        "path"
      ]
    },
    {
      "required": [
        "document"
      ]
    }
  ],
  "description": "Insert a design file as a new component linked to it: its solid bodies as placed in that\ndesign, and a copy of its design properties. The link remembers the file, so\n`component.update_links` can read it again. One undo step. With `reuse`, a design already\nlinked gets another occurrence instead of another link.\n\nA design that has components of its own (an assembly) comes in as a subassembly: its\ncomponents and their occurrences are kept as components inside the new one, each with its\npart properties, so a bill of materials counts them. They stay where that design has them\nand the subassembly moves as one, also by a joint made to one of its components. With\n`flexible`, the design's own joints are joints here too, for the occurrence made.",
  "properties": {
    "angle": {
      "$ref": "#/$defs/MoveAngle",
      "description": "The turn about `axis`: radians (a number; the reply adds `angle_note` saying so) or an\nangle expression such as \"90 deg\". Default: 0. Not with `matrix` or `to_matrix`."
    },
    "axis": {
      "$ref": "#/$defs/Direction3",
      "description": "The axis to turn about. Default: [0, 0, 1]. Not with `matrix` or `to_matrix`."
    },
    "configuration": {
      "anyOf": [
        {
          "$ref": "#/$defs/RowRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "Source configuration row, by name or stable id. Omitted or null follows the source's\nsaved state. The link stores the resolved id, so renaming the row keeps the selection."
    },
    "configuration_identity": {
      "default": null,
      "description": "Expected creation identity of the selected configuration. An unsigned integer must\nmatch its identity; null requires a legacy row without one. Omitted does not check.\nRequires an explicit, non-null `configuration`.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "document": {
      "description": "The design itself, as its JSON: a design open in the session that has no file yet. Its\nbodies come in as they are, and the link names no file.",
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "flexible": {
      "default": null,
      "description": "Flexible: the design's own joints are joints here too, on this occurrence's own copy of\nits components, so they move by them. Default: false, which is rigid: they stay as the\ndesign was saved and it moves as one. Each occurrence is one or the other on its own\n(also with `reuse`). It keeps the design's components as `structure` does, and can't go\nwith `structure: false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "default": null,
      "description": "An installed importer plugin's `plugin.entry`, to read `path` with it instead of as a\ndesign (default: the importer that claims the file's extension, when `path` is not a\ndesign). The link keeps the plugin's id and version, so Update Links reads the file again\nwith it. Not with `configuration`.",
      "type": [
        "string",
        "null"
      ]
    },
    "matrix": {
      "$ref": "#/$defs/MoveMatrixExprs",
      "description": "A rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column\nnumbers or length expressions. Not with `translate`, `axis`, `angle`, `origin` or `to_matrix`."
    },
    "name": {
      "default": null,
      "description": "The component's name. Default: the design's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "options": {
      "additionalProperties": true,
      "default": null,
      "description": "The importer's declared options, as `file.import` takes them. Kept with the link.",
      "type": [
        "object",
        "null"
      ]
    },
    "origin": {
      "$ref": "#/$defs/Point3",
      "description": "The point the turn is about, in mm. Default: [0, 0, 0]. Not with `matrix` or `to_matrix`."
    },
    "parameters": {
      "additionalProperties": true,
      "description": "Values to build the design with on top of the selected row: its parameter names to\nexpressions (`{\"length\": \"600 mm\"}`; a number is in the design's unit). The link keeps\nthem, so Update Links builds the part with them again. A value outside the limits the\ndesign declares (a range or allowed-values rule) is refused, naming the rule. Not with a\nfile an importer reads.",
      "type": [
        "object",
        "null"
      ]
    },
    "parent": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component to put it in, by id or name. Default: the active one."
    },
    "path": {
      "description": "The design (`.sc`) to link, by file path.",
      "maxLength": 4095,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "reuse": {
      "default": null,
      "description": "Reuse an existing link to the same file and configuration when there is one, placing\nanother occurrence of it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "structure": {
      "default": null,
      "description": "Keep the design's own components as components inside the new one (a linked\nsubassembly). Default: false: every body goes into the one new component, whatever\ncomponents the design has. `flexible` keeps them too.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "to_matrix": {
      "$ref": "#/$defs/MoveMatrixExprs",
      "description": "Absolute rigid placement as a row-major 3x4 or 4x4 matrix, flat or as rows, its translation column\nnumbers or length expressions. Not with `translate`, `axis`, `angle`, `origin` or `matrix`."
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
      "description": "With `matrix` or `to_matrix`: largest accepted |RᵀR − I| per entry (default 1e-9, at most 1e-3)."
    },
    "translate": {
      "anyOf": [
        {
          "$ref": "#/$defs/Translation"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where to place it, in mm from the parent's origin. Default: [0, 0, 0], also with `reuse`.\nNot with `matrix` or `to_matrix`."
    }
  },
  "title": "InsertDesignParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`component.insert\_design\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_note ` | ` string \| null ` | No | When \`angle\` was a plain number: that it was read as radians, the turn in degrees, and how to give degrees instead. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "description": "With `reuse`, a link to the file existed: only a new placement of its component.",
      "properties": {
        "component": {
          "description": "The linked component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "The design's joints made here for the new occurrence, when it was asked for flexible\nand the design has any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "occurrence": {
          "description": "The new placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "warnings": {
          "description": "What of the call the link did not take, and what did not come across.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrence",
        "component"
      ],
      "type": "object"
    },
    {
      "description": "A new component, linked to the file.",
      "properties": {
        "bodies": {
          "description": "The bodies the link brought in.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The new component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "created_bodies": {
          "description": "The same bodies, as the commands that make bodies report them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "feature": {
          "description": "The Import feature that holds the bodies, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "The design's joints made here, when the link is flexible and the design has any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "name": {
          "description": "The component's name.",
          "type": "string"
        },
        "occurrence": {
          "description": "Its placement, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "path": {
          "description": "The file as the link stores it (relative to this design's folder when it is saved).\nEmpty when the design came from the session and has no file yet.",
          "type": "string"
        },
        "subcomponents": {
          "description": "The components made inside the new one for the design's own components, when it\nhas any.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "warnings": {
          "description": "What the design file gave that did not come in (such as mesh bodies).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "component",
        "occurrence",
        "name",
        "feature",
        "path",
        "bodies",
        "created_bodies",
        "warnings"
      ],
      "type": "object"
    }
  ],
  "description": "What `component.insert_design` returns.",
  "properties": {
    "angle_note": {
      "description": "When `angle` was a plain number: that it was read as radians, the turn in degrees, and\nhow to give degrees instead.",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "InsertDesignResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path: a .sc design, or a file an installed importer plugin reads (format?: its plugin.entry, default the importer that claims the extension; options?: its declared options) → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); configuration_identity?: expected row creation identity, an unsigned integer or null for a legacy row without one (requires an explicit non-null configuration; omitted: unchecked); parameters?: {name: expression} values to build the design with on top of the row (kept with the link; refused outside the limits the design declares); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or "30 deg", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions; component.list's transform is column-major: transpose it) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available; structure?: bool (default false: every body goes into the one new component, whatever components the design has; true: a design with components of its own (an assembly) comes in as a subassembly: its components and their occurrences are kept as components inside the new one, each with its part properties, and stay where that design has them, so it moves as one (rigid; a joint made here to one of its components moves the whole of it) → subcomponents); flexible?: bool (default false: rigid; true: the components are kept as with `structure`, and this occurrence is flexible: the design's own joints are joints here too, on this occurrence's own copy of its components, named as there or `<occurrence>: <name>` where the name is taken, so joint.drive moves them; each occurrence is rigid or flexible on its own and has its own pose; also with reuse; a design without joints stays rigid) → joints; with reuse and a link to the file there already → occurrence, component, and warnings when `structure` is not how that link keeps the design (component.link_mode changes a link); a design with more components than a link keeps (5000, or 20000 occurrences) is refused with `structure: true`, and with `flexible` alone comes in as one component, with a warning
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "component.insert_design",
  "label": "Insert Design",
  "panel": "ASSEMBLE",
  "params": "path: a .sc design, or a file an installed importer plugin reads (format?: its plugin.entry, default the importer that claims the extension; options?: its declared options) → a new component linked to it, holding its solid bodies as placed in that design, its canvases and decals where the design shows them, and a copy of its design properties; document?: the design itself, as its JSON, for a design open in the session that has no file yet: its bodies come in as they are and the link names no file (not with path); configuration?: a row name or id (null or omitted: the saved source state); configuration_identity?: expected row creation identity, an unsigned integer or null for a legacy row without one (requires an explicit non-null configuration; omitted: unchecked); parameters?: {name: expression} values to build the design with on top of the row (kept with the link; refused outside the limits the design declares); name? (default: the design's name); parent?: component id or name (default: the active one); translate?: [x,y,z] in mm from the destination parent's origin (default [0,0,0], also with reuse); axis?: [x,y,z], angle?: radians (a plain number; the reply adds angle_note saying so) or \"30 deg\", origin?: [x,y,z]; matrix?: [12 or 16 numbers] (row-major 3x4 or 4x4, its translation column numbers or length expressions; component.list's transform is column-major: transpose it) or to_matrix?: [12 or 16 numbers]; tolerance?: largest accepted |RᵀR − I| (default 1e-9, at most 1e-3); reuse?: bool (default false): insert a free occurrence, reusing an existing link to the same file and configuration when available; structure?: bool (default false: every body goes into the one new component, whatever components the design has; true: a design with components of its own (an assembly) comes in as a subassembly: its components and their occurrences are kept as components inside the new one, each with its part properties, and stay where that design has them, so it moves as one (rigid; a joint made here to one of its components moves the whole of it) → subcomponents); flexible?: bool (default false: rigid; true: the components are kept as with `structure`, and this occurrence is flexible: the design's own joints are joints here too, on this occurrence's own copy of its components, named as there or `<occurrence>: <name>` where the name is taken, so joint.drive moves them; each occurrence is rigid or flexible on its own and has its own pose; also with reuse; a design without joints stays rigid) → joints; with reuse and a link to the file there already → occurrence, component, and warnings when `structure` is not how that link keeps the design (component.link_mode changes a link); a design with more components than a link keeps (5000, or 20000 occurrences) is refused with `structure: true`, and with `flexible` alone comes in as one component, with a warning",
  "ribbon": [
    {
      "group": "Components",
      "in_menu": false,
      "label": "Insert",
      "tab": "Assemble"
    },
    {
      "group": "Files",
      "in_menu": true,
      "label": "Insert Design",
      "tab": "Insert"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | metadata changed | input: modified, output: modified |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | metadata changed | input: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
