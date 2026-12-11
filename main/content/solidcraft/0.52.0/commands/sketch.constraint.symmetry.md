{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "sketch.constraint.symmetry",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/sketch.constraint.symmetry.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/sketch.constraint.symmetry.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/sketch.constraint.symmetry.json)

## Input JSON Schema

Make two points, two lines or two circles or arcs mirror images about a line or a sketch axis (\`line\`), or about a point (\`point\`): each pair then joined by a construction line that the point is the middle of.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | Yes | The first point or curve (lines mirror their ends, circles and arcs their centres). It stays; the second moves onto its mirror image. |  |
| ` b ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | Yes | The second point or curve, as \`a\`. |  |
| ` line ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | The symmetry line's id, or \`x\` / \`y\` for the sketch's own axis (a curve with that id wins; an axis becomes a linked construction line, reported in \`created\`). A point's id (or \`origin\`) instead makes the symmetry about that point. Read when \`point\` is not given. |  |
| ` point ` | [` SketchOperand `](#input-json-schema-type-sketchoperand) | No | The point the symmetry is about. When the key is given (\`null\` too), \`line\` is ignored. |  |
| ` sketch ` | [` SketchKey `](#input-json-schema-type-sketchkey) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchKey `](#input-json-schema-type-sketchkey)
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

#### Input JSON Schema type SketchKey

` integer ` \| ` string `

A sketch's feature id (a whole number, 0 or more) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchOperand

` string ` \| ` not specified ` \| ` not specified `

A sketch point or curve by its id, or a model edge \{"edge": \[x, y, z\], "body"?\} or vertex \{"vertex": \[x, y, z\], "body"?\}, projected into the sketch first.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` not specified ` \| ` not specified `
    - ` body ` — ` string `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3)
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `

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
    "SketchKey": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a whole number, 0 or more) or its name."
    },
    "SketchOperand": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "anyOf": [
            {
              "required": [
                "edge"
              ]
            },
            {
              "required": [
                "vertex"
              ]
            }
          ],
          "properties": {
            "body": {
              "type": "string"
            },
            "edge": {
              "$ref": "#/$defs/Point3"
            },
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A sketch point or curve by its id, or a model edge {\"edge\": [x, y, z], \"body\"?} or vertex {\"vertex\": [x, y, z], \"body\"?}, projected into the sketch first."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "line"
      ]
    },
    {
      "required": [
        "point"
      ]
    }
  ],
  "description": "Make two points, two lines or two circles or arcs mirror images about a line or a sketch axis\n(`line`), or about a point (`point`): each pair then joined by a construction line that the\npoint is the middle of.",
  "properties": {
    "a": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The first point or curve (lines mirror their ends, circles and arcs their centres). It\nstays; the second moves onto its mirror image."
    },
    "b": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The second point or curve, as `a`."
    },
    "line": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The symmetry line's id, or `x` / `y` for the sketch's own axis (a curve with that id wins;\nan axis becomes a linked construction line, reported in `created`). A point's id (or\n`origin`) instead makes the symmetry about that point. Read when `point` is not given."
    },
    "point": {
      "$ref": "#/$defs/SketchOperand",
      "description": "The point the symmetry is about. When the key is given (`null` too), `line` is ignored."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch (default: the one being edited)."
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "SymmetryParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.constraint.symmetry\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The constraints added: one Symmetric for two points, two for two lines, a Symmetric and an Equal for two circles or arcs; about a point, one Midpoint constraint for each pair, on a new construction line (reported in \`created\`). |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.constraint.symmetry` returns.",
  "properties": {
    "constraints": {
      "description": "The constraints added: one Symmetric for two points, two for two lines, a Symmetric and an\nEqual for two circles or arcs; about a point, one Midpoint constraint for each pair, on\na new construction line (reported in `created`).",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraints",
    "sketch"
  ],
  "title": "SymmetryResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: two points or two curves (lines mirror their ends, circles/arcs their centres); line: symmetry line id, or x / y for the sketch's own axes (a curve with that id wins; an axis becomes a linked construction line on it, reported in created); or point (or a point id as line, "origin" too): symmetric about that point, each pair joined by a construction line it is the midpoint of; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_symmetry",
  "id": "sketch.constraint.symmetry",
  "label": "Symmetry",
  "panel": "CONSTRAINTS",
  "params": "a, b: two points or two curves (lines mirror their ends, circles/arcs their centres); line: symmetry line id, or x / y for the sketch's own axes (a curve with that id wins; an axis becomes a linked construction line on it, reported in created); or point (or a point id as line, \"origin\" too): symmetric about that point, each pair joined by a construction line it is the midpoint of; any of them may be a model edge {edge: [x,y,z], body?} or vertex {vertex: [x,y,z], body?}, projected into the sketch first (reported in created)",
  "shortcut": null,
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.constraint.symmetry.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.constraint.symmetry.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.constraint.symmetry.md) | unchanged | input: modified |
| [0.54.1](../../0.54.1/commands/sketch.constraint.symmetry.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.constraint.symmetry.md) | metadata changed | input: modified, output: modified |
| 0.52.0 (current) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.constraint.symmetry.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.constraint.symmetry.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.constraint.symmetry.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.constraint.symmetry.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.constraint.symmetry.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.constraint.symmetry.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
