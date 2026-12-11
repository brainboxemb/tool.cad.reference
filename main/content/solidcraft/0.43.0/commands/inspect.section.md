{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "inspect.section",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/inspect.section.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/inspect.section.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/inspect.section.json)

Section Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | World coordinate on a named plane's normal axis; mutually exclusive with offset. |  |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` flip ` | ` boolean \| null ` | No |  |  |
| ` hatch ` | ` boolean \| null ` | No |  |  |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Signed distance along the original plane normal, in design units or an expression. |  |
| ` plane ` | [` Plane `](#input-json-schema-type-plane) | No | Required unless clearing. XY/XZ/YZ, construction name/id, or \{origin?,normal\}. |  |


### Structure: ` at `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` offset `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AxisDir

` string ` \| [` Point3 `](#input-json-schema-type-point3)

An axis: X, Y or Z (any case), or a direction \[x, y, z\] that isn't zero.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Plane

` string ` \| ` integer ` \| ` object `



- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `
- ` anyOf 3 ` — ` object `
    - ` normal ` — [` AxisDir `](#input-json-schema-type-axisdir) (required in this object)
    - ` origin ` — [` Point3 `](#input-json-schema-type-point3) \| ` null `
        - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
        - ` anyOf 2 ` — ` null `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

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
    "AxisDir": {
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
    "Plane": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        {
          "properties": {
            "normal": {
              "$ref": "#/$defs/AxisDir"
            },
            "origin": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Point3"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "required": [
            "normal"
          ],
          "type": "object"
        }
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "World coordinate on a named plane's normal axis; mutually exclusive with offset."
    },
    "clear": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "hatch": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Signed distance along the original plane normal, in design units or an expression."
    },
    "plane": {
      "$ref": "#/$defs/Plane",
      "description": "Required unless clearing. XY/XZ/YZ, construction name/id, or {origin?,normal}."
    }
  },
  "title": "SectionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` section ` | [` Section `](#output-json-schema-type-section) \| ` null ` | Yes |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` section `

- ` anyOf 1 ` — [` Section `](#output-json-schema-type-section)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type Section

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hatch ` | ` boolean ` | Yes |  |  |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` at ` | ` number \| null ` | No |  | format: ` "double" ` |
| ` axis ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Section": {
      "properties": {
        "at": {
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "axis": {
          "type": [
            "string",
            "null"
          ]
        },
        "hatch": {
          "type": "boolean"
        },
        "normal": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "origin",
        "normal",
        "hatch"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "section": {
      "anyOf": [
        {
          "$ref": "#/$defs/Section"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "required": [
    "section"
  ],
  "title": "SectionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr along the plane's normal (XY: +Z, XZ: +Y, YZ: +X); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool; hatch?: bool (hatch the cut faces, in each body's colour; default true); or clear: true. Returns the cut's origin and normal, and for a named plane its axis and at
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section",
  "label": "Section Analysis",
  "panel": "INSPECT",
  "params": "plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr along the plane's normal (XY: +Z, XZ: +Y, YZ: +X); at?: expr, the cut's world coordinate on the named plane's axis (XY: Z, XZ: Y, YZ: X), instead of offset; flip?: bool; hatch?: bool (hatch the cut faces, in each body's colour; default true); or clear: true. Returns the cut's origin and normal, and for a named plane its axis and at",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/inspect.section.md) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.section.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.section.md) | metadata changed | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/inspect.section.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.section.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/inspect.section.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.section.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.section.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.section.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.section.md) | metadata changed | input: modified, output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.section.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
