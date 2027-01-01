{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.move_ink",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.move_ink.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.move_ink.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.move_ink.json)

## Input JSON Schema

Move or rotate one or more finished 3D Brush strokes in world coordinates.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` array ` of ([` InkStroke `](#input-json-schema-type-inkstroke)) | Yes |  | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` by ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` matrix ` | [` MoveMatrix `](#input-json-schema-type-movematrix) \| ` null ` | No |  |  |


### Structure: ` by `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` matrix `

- ` anyOf 1 ` — [` MoveMatrix `](#input-json-schema-type-movematrix)
- ` anyOf 2 ` — ` null `

### Structure: ` strokes `

- ` Array item ` — [` InkStroke `](#input-json-schema-type-inkstroke)

### Referenced types

#### Input JSON Schema type InkStroke

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) | Yes |  |  |
| ` wire ` | ` string ` | Yes |  |  |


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

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

A sketch's feature id (a number, never a name) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "InkStroke": {
      "additionalProperties": false,
      "properties": {
        "sketch": {
          "$ref": "#/$defs/SketchTarget"
        },
        "wire": {
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "wire"
      ],
      "type": "object"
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
    "SketchTarget": {
      "anyOf": [
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a number, never a name) or its name."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move or rotate one or more finished 3D Brush strokes in world coordinates.",
  "properties": {
    "by": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "matrix": {
      "anyOf": [
        {
          "$ref": "#/$defs/MoveMatrix"
        },
        {
          "type": "null"
        }
      ]
    },
    "strokes": {
      "items": {
        "$ref": "#/$defs/InkStroke"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "strokes"
  ],
  "title": "MoveInkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.move3d\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` moved ` | ` integer ` | Yes | How many fit points moved: the one asked for and the points joined to it. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` curves ` | ` array ` of (` string `) | No | With \`point\`: the drawn 3D curves the plane geometry through it became. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` index ` | ` integer \| null ` | No | With \`point\`: which fit point of \`wire\` it is, for moving it again with \`wire\` and \`index\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` wire ` | ` string \| null ` | No | With \`point\`: the drawn curve the moved point is on now (the first of \`curves\`). |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.move3d` returns.",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "curves": {
      "description": "With `point`: the drawn 3D curves the plane geometry through it became.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "With `point`: which fit point of `wire` it is, for moving it again with `wire` and `index`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "moved": {
      "description": "How many fit points moved: the one asked for and the points joined to it.",
      "format": "uint",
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
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "wire": {
      "description": "With `point`: the drawn curve the moved point is on now (the first of `curves`).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "moved",
    "sketch"
  ],
  "title": "Move3dResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
strokes: [{sketch: id or name, wire: stroke id}]; one of by: [dx,dy,dz] or matrix: rigid world transform. One undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch_move",
  "id": "sketch.move_ink",
  "label": "Move Brush Stroke",
  "panel": "",
  "params": "strokes: [{sketch: id or name, wire: stroke id}]; one of by: [dx,dy,dz] or matrix: rigid world transform. One undo step.",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
