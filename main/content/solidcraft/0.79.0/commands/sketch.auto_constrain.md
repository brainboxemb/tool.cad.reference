{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.auto_constrain",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.auto_constrain.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.auto_constrain.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.auto_constrain.json)

## Input JSON Schema

Infer the constraints the sketch's geometry nearly has (coincident points, horizontal and vertical lines, tangent joints), then dimension what is left until it is fully constrained. A constraint that removes no freedom or that the sketch could not solve with is dropped.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_tolerance ` | ` number \| null ` | No | How far a line may be from horizontal or vertical, or a joint from tangent, in degrees (a number of 0 or less, or of 1e9 or more, is read as the default). Default: 1. | default: ` null `; format: ` "double" ` |
| ` datum ` | ` string \| null ` | No | The point the position dimensions are measured from: a point id or a name the sketch resolves (as \`sketch.auto\_constrain\_from\_datum\` takes it). Default: the sketch origin. | default: ` null ` |
| ` dimensions ` | ` boolean \| null ` | No | Add dimensions (lengths, radii, diameters, distances from the datum). Default: true. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` tolerance ` | ` number \| null ` | No | How close two points must be to be made coincident, in mm (a number of 0 or less, or of 1e9 or more, is read as the default). Default: 0.01. | default: ` null `; format: ` "double" ` |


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
  "description": "Infer the constraints the sketch's geometry nearly has (coincident points, horizontal and\nvertical lines, tangent joints), then dimension what is left until it is fully constrained.\nA constraint that removes no freedom or that the sketch could not solve with is dropped.",
  "properties": {
    "angle_tolerance": {
      "default": null,
      "description": "How far a line may be from horizontal or vertical, or a joint from tangent, in degrees (a\nnumber of 0 or less, or of 1e9 or more, is read as the default). Default: 1.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "datum": {
      "default": null,
      "description": "The point the position dimensions are measured from: a point id or a name the sketch\nresolves (as `sketch.auto_constrain_from_datum` takes it). Default: the sketch origin.",
      "type": [
        "string",
        "null"
      ]
    },
    "dimensions": {
      "default": null,
      "description": "Add dimensions (lengths, radii, diameters, distances from the datum). Default: true.",
      "type": [
        "boolean",
        "null"
      ]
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
      "default": null,
      "description": "How close two points must be to be made coincident, in mm (a number of 0 or less, or of\n1e9 or more, is read as the default). Default: 0.01.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "AutoConstrainParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the Auto Constrain commands return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` added ` | ` array ` of (` string `) | Yes | The ids of the constraints and dimensions it added. |  |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left (0: fully constrained). | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What the command added to its sketch, \`\{points, curves, constraints, dimensions\}\` (lists of ids): the session adds it to the reply of a sketch command, so the handler leaves it out. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` stopped ` | ` boolean ` | No | True when it stopped at its limit of solves, with freedom left and some constraints or dimensions still untried: run it again to go on. |  |


### Structure: ` added `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the Auto Constrain commands return.",
  "properties": {
    "added": {
      "description": "The ids of the constraints and dimensions it added.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "created": {
      "description": "What the command added to its sketch, `{points, curves, constraints, dimensions}` (lists\nof ids): the session adds it to the reply of a sketch command, so the handler leaves it out."
    },
    "dof": {
      "description": "The degrees of freedom left (0: fully constrained).",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    },
    "stopped": {
      "description": "True when it stopped at its limit of solves, with freedom left and some constraints or\ndimensions still untried: run it again to go on.",
      "type": "boolean"
    }
  },
  "required": [
    "added",
    "dof",
    "sketch"
  ],
  "title": "AutoConstrainResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: mm (default 0.01), angle_tolerance?: deg (default 1), dimensions?: bool (default true), datum?: point ref the position dimensions are measured from (default the sketch origin; an unknown point is refused): infer constraints, then dimension until fully constrained; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "auto_constrain",
  "id": "sketch.auto_constrain",
  "label": "AutoConstrain",
  "panel": "CONSTRAINTS",
  "params": "tolerance?: mm (default 0.01), angle_tolerance?: deg (default 1), dimensions?: bool (default true), datum?: point ref the position dimensions are measured from (default the sketch origin; an unknown point is refused): infer constraints, then dimension until fully constrained; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "AutoConstrain",
      "tab": "Sketch"
    }
  ],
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
