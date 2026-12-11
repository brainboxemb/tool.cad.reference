{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.solve",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.solve.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.solve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.solve.json)

## Input JSON Schema

Report a sketch's solver status and degrees of freedom, as last evaluated. The design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default: the one being edited. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
  "description": "Report a sketch's solver status and degrees of freedom, as last evaluated. The design is not\nchanged.",
  "properties": {
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch. Default: the one being edited."
    }
  },
  "title": "SolveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.solve\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left (0: fully constrained). | minimum: ` 0 `; format: ` "uint" ` |
| ` failing ` | ` array ` of (` string `) | Yes | The constraints still violated after a failed solve, by id. |  |
| ` planar_dof ` | ` integer ` | Yes | The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` profiles ` | ` integer ` | Yes | How many profiles the sketch has. | minimum: ` 0 `; format: ` "uint" ` |
| ` status ` | [` SolveOutcome `](#output-json-schema-type-solveoutcome) | Yes | The solver's status. |  |
| ` wires_solve ` | ` object \| null ` | Yes | The 3D constraints' solve (#10608): \`\{ok, dof, failing, ...\}\`, or null for a sketch with no drawn 3D curves. Its freedoms are counted in \`dof\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` failing `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SolveOutcome

` string `

Whether the solver satisfied the constraints: \`solved\` or \`failed\`. enum: ` ["solved", "failed"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SolveOutcome": {
      "description": "Whether the solver satisfied the constraints: `solved` or `failed`.",
      "enum": [
        "solved",
        "failed"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.solve` returns.",
  "properties": {
    "dof": {
      "description": "The degrees of freedom left (0: fully constrained).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "failing": {
      "description": "The constraints still violated after a failed solve, by id.",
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
    "planar_dof": {
      "description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "profiles": {
      "description": "How many profiles the sketch has.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "status": {
      "$ref": "#/$defs/SolveOutcome",
      "description": "The solver's status."
    },
    "wires_solve": {
      "additionalProperties": true,
      "description": "The 3D constraints' solve (#10608): `{ok, dof, failing, ...}`, or null for a sketch with no\ndrawn 3D curves. Its freedoms are counted in `dof`.",
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "status",
    "dof",
    "planar_dof",
    "failing",
    "wires_solve",
    "profiles"
  ],
  "title": "SolveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
reports the solver status and degrees of freedom
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "compute",
  "id": "sketch.solve",
  "label": "Solve Sketch",
  "panel": "",
  "params": "reports the solver status and degrees of freedom",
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
| [0.61.0](../../0.61.0/commands/sketch.solve.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.solve.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.solve.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.solve.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/sketch.solve.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.solve.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
