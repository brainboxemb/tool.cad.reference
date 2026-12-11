{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "sketch.move3d",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/sketch.move3d.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/sketch.move3d.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/sketch.move3d.json)

## Input JSON Schema

Move one fit point of a drawn 3D curve or point, to a world point or by a world offset. The points joined to it move too. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` wire ` | ` string ` | Yes | The drawn 3D curve or point to move, by id. |  |
| ` by ` | [` Point3 `](#input-json-schema-type-point3) | No | How far the fit point moves, as a world offset \[dx, dy, dz\] in mm. Used when \`to\` is not given. |  |
| ` index ` | ` integer ` | No | Which fit point of the curve (0 is the first), below 500. Default: 0. | minimum: ` 0 `; maximum: ` 499 ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch the curve is in: its feature id or its name. Default: the one being edited. |  |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) | No | Where the fit point goes, as a world point \[x, y, z\] in mm. Wins over \`by\`. The schema requires \`to\` or \`by\`; the handler refuses a call with neither. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "to"
      ]
    },
    {
      "required": [
        "by"
      ]
    }
  ],
  "description": "Move one fit point of a drawn 3D curve or point, to a world point or by a world offset. The\npoints joined to it move too. One undo step.",
  "properties": {
    "by": {
      "$ref": "#/$defs/Point3",
      "description": "How far the fit point moves, as a world offset [dx, dy, dz] in mm. Used when `to` is not\ngiven."
    },
    "index": {
      "description": "Which fit point of the curve (0 is the first), below 500. Default: 0.",
      "maximum": 499,
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch the curve is in: its feature id or its name. Default: the one being edited."
    },
    "to": {
      "$ref": "#/$defs/Point3",
      "description": "Where the fit point goes, as a world point [x, y, z] in mm. Wins over `by`. The schema\nrequires `to` or `by`; the handler refuses a call with neither."
    },
    "wire": {
      "description": "The drawn 3D curve or point to move, by id.",
      "type": "string"
    }
  },
  "required": [
    "wire"
  ],
  "title": "Move3dParams",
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
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.move3d` returns.",
  "properties": {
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
wire: drawn 3D curve or point id, index?: fit point (default 0), to: [x,y,z] | by: [dx,dy,dz]; points joined to it move too
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_move",
  "id": "sketch.move3d",
  "label": "Move 3D Point",
  "panel": "",
  "params": "wire: drawn 3D curve or point id, index?: fit point (default 0), to: [x,y,z] | by: [dx,dy,dz]; points joined to it move too",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.move3d.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.move3d.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/sketch.move3d.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.move3d.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.move3d.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.move3d.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.move3d.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.move3d.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/sketch.move3d.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.move3d.md) | metadata changed | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.move3d.md) | metadata changed | input: modified, output: modified |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
