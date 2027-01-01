{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.solve",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.solve.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.solve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.solve.json)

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
| ` planar_dof ` | ` integer ` | Yes | The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and its infinite lines' points sliding along them counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
| ` profiles ` | ` integer ` | Yes | How many profiles the sketch has. | minimum: ` 0 `; format: ` "uint" ` |
| ` status ` | [` SolveOutcome `](#output-json-schema-type-solveoutcome) | Yes | The solver's status. |  |
| ` wires_solve ` | ` object \| null ` | Yes | The 3D constraints' solve (#10608): \`\{ok, dof, failing, ...\}\`, or null for a sketch with no drawn 3D curves. Its freedoms are counted in \`dof\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
      "description": "The planar sketch's own degrees of freedom, its drawn 3D curves' left out (#10608) and\nits infinite lines' points sliding along them counted (#28843).",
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
reports a sketch's solve as last evaluated: it does not solve again, and a sketch not yet evaluated is refused (a sheet sketch is solved now) → status (solved|failed), dof, planar_dof, failing: the constraints still violated, wires_solve: the 3D constraints' solve (null without drawn 3D curves), profiles: how many; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "compute",
  "id": "sketch.solve",
  "label": "Solve Sketch",
  "panel": "",
  "params": "reports a sketch's solve as last evaluated: it does not solve again, and a sketch not yet evaluated is refused (a sheet sketch is solved now) → status (solved|failed), dof, planar_dof, failing: the constraints still violated, wires_solve: the 3D constraints' solve (null without drawn 3D curves), profiles: how many; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
