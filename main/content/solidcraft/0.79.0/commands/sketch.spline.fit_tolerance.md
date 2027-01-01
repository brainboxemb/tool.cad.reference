{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.spline.fit_tolerance",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.spline.fit_tolerance.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.spline.fit_tolerance.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.spline.fit_tolerance.json)

## Input JSON Schema

Fit one spline to a contour of many points within a tolerance (#20048), passing through as few of the points as the tolerance needs.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | [` ContourPoints `](#input-json-schema-type-contourpoints) | Yes | The contour's points, in order along it. |  |
| ` construction ` | ` boolean \| null ` | No | Make it construction geometry. Default: false. | default: ` null ` |
| ` periodic ` | [` Periodic `](#input-json-schema-type-periodic) | No | Close the contour smoothly. Default: false. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` tolerance ` | [` EquationTolerance `](#input-json-schema-type-equationtolerance) \| ` null ` | No | How far (mm) any given point may stray from the spline. Default: 0.01. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` EquationTolerance `](#input-json-schema-type-equationtolerance)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type ContourPoints

` array ` of (` array ` of (` number `))

The contour's points, 2 to 10000, in order along it, each \[x, y\]. minItems: ` 2 `; maxItems: ` 10000 `

- ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: format: ` "double" `

#### Input JSON Schema type EquationTolerance

` number `

How far (mm) the curve may stray from its formulas: 0.0001 to 10. Default 0.01. minimum: ` 0.0001 `; maximum: ` 10.0 `


#### Input JSON Schema type Periodic

` boolean `

Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false.


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ContourPoints": {
      "description": "The contour's points, 2 to 10000, in order along it, each [x, y].",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 10000,
      "minItems": 2,
      "type": "array"
    },
    "EquationTolerance": {
      "description": "How far (mm) the curve may stray from its formulas: 0.0001 to 10. Default 0.01.",
      "maximum": 10.0,
      "minimum": 0.0001,
      "type": "number"
    },
    "Periodic": {
      "description": "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false.",
      "type": "boolean"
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
  "description": "Fit one spline to a contour of many points within a tolerance (#20048), passing through as\nfew of the points as the tolerance needs.",
  "properties": {
    "construction": {
      "default": null,
      "description": "Make it construction geometry. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "periodic": {
      "$ref": "#/$defs/Periodic",
      "description": "Close the contour smoothly. Default: false."
    },
    "points": {
      "$ref": "#/$defs/ContourPoints",
      "description": "The contour's points, in order along it."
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
      "description": "The sketch (default: the one being edited)."
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/EquationTolerance"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far (mm) any given point may stray from the spline. Default: 0.01."
    }
  },
  "required": [
    "points"
  ],
  "title": "ToleranceSplineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.spline.fit\_tolerance\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed ` | ` boolean ` | Yes | The contour closes smoothly where it ends. |  |
| ` curve ` | ` string ` | Yes | The new curve's id. |  |
| ` curves ` | ` array ` of (` string `) | Yes | The new curve's id, as a list (as other drawing commands return it). |  |
| ` deviation ` | ` number ` | Yes | The largest distance (mm) found between the spline and the given points. | format: ` "double" ` |
| ` points ` | ` integer ` | Yes | How many of the given points the spline goes through (a closed contour's start counted once). | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What it added: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.spline.fit_tolerance` returns.",
  "properties": {
    "closed": {
      "description": "The contour closes smoothly where it ends.",
      "type": "boolean"
    },
    "created": {
      "description": "What it added: `{points, curves, constraints, dimensions}`."
    },
    "curve": {
      "description": "The new curve's id.",
      "type": "string"
    },
    "curves": {
      "description": "The new curve's id, as a list (as other drawing commands return it).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "deviation": {
      "description": "The largest distance (mm) found between the spline and the given points.",
      "format": "double",
      "type": "number"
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
    "points": {
      "description": "How many of the given points the spline goes through (a closed contour's start counted\nonce).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "curves",
    "curve",
    "points",
    "closed",
    "deviation",
    "sketch"
  ],
  "title": "ToleranceSplineResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
points: [[x,y]…] (2…10000, plain coordinates, in order along the contour): one fit point spline through as few of them as keep every given point within the tolerance, as a contour from a computation needs (traced, scanned or generated; sketch.spline.fit_point takes at most 500 and passes through each). tolerance?: mm (default 0.01, from 0.0001 to 10): how far any given point may stray from the spline. periodic?: boolean (default false): the contour closes smoothly (a closing repeat of the first point is dropped). Returns the curve, how many of the given points it passes through and the largest deviation reached (mm); when even 500 spline points do not reach the tolerance it refuses, naming the deviation, as sketch.equation_curve does; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline",
  "id": "sketch.spline.fit_tolerance",
  "label": "Fit Spline Within Tolerance",
  "panel": "CREATE",
  "params": "points: [[x,y]…] (2…10000, plain coordinates, in order along the contour): one fit point spline through as few of them as keep every given point within the tolerance, as a contour from a computation needs (traced, scanned or generated; sketch.spline.fit_point takes at most 500 and passes through each). tolerance?: mm (default 0.01, from 0.0001 to 10): how far any given point may stray from the spline. periodic?: boolean (default false): the contour closes smoothly (a closing repeat of the first point is dropped). Returns the curve, how many of the given points it passes through and the largest deviation reached (mm); when even 500 spline points do not reach the tolerance it refuses, naming the deviation, as sketch.equation_curve does; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
