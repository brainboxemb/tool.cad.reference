{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.construction",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.construction.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.construction.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.construction.json)

## Input JSON Schema

Switch curves and points between normal and construction. The selection switches together (a slot or polygon as a whole): to construction unless all of it already is. Projected curves may switch too. A centerline that becomes construction stops being a centerline, and a normal line is a finite one. A construction point is reference geometry that features reading a sketch's points (a Hole from the whole sketch) leave out. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | [` SketchEntityIds `](#input-json-schema-type-sketchentityids) \| ` null ` | No | The curves, by id. |  |
| ` points ` | [` SketchEntityIds `](#input-json-schema-type-sketchentityids) \| ` null ` | No | The points, by id (\`p3\`, \`l1.end\`). |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch. Default: the one being edited. |  |
| ` value ` | ` boolean \| null ` | No | True makes them construction, false makes them normal. Default: construction unless all of them already are. |  |


### Structure: ` curves `

- ` anyOf 1 ` — [` SketchEntityIds `](#input-json-schema-type-sketchentityids)
- ` anyOf 2 ` — ` null `

### Structure: ` points `

- ` anyOf 1 ` — [` SketchEntityIds `](#input-json-schema-type-sketchentityids)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchEntityIds

` array ` of (` string `) \| ` string `

Ids, as a list of text (at least one, at most 10000) or a single id.

- ` anyOf 1 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchEntityIds": {
      "anyOf": [
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        },
        {
          "type": "string"
        }
      ],
      "description": "Ids, as a list of text (at least one, at most 10000) or a single id."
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
        "curves"
      ]
    },
    {
      "required": [
        "points"
      ]
    }
  ],
  "description": "Switch curves and points between normal and construction. The selection switches together\n(a slot or polygon as a whole): to construction unless all of it already is. Projected\ncurves may switch too. A centerline that becomes construction stops being a centerline, and\na normal line is a finite one. A construction point is reference geometry that features\nreading a sketch's points (a Hole from the whole sketch) leave out. One undo step.",
  "properties": {
    "curves": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchEntityIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The curves, by id."
    },
    "points": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchEntityIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The points, by id (`p3`, `l1.end`)."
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
      "description": "The sketch. Default: the one being edited."
    },
    "value": {
      "description": "True makes them construction, false makes them normal. Default: construction unless all of\nthem already are.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "ConstructionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.construction\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` integer ` | Yes | How many curves changed. | minimum: ` 0 `; format: ` "uint" ` |
| ` construction ` | ` boolean ` | Yes | Whether they are construction now. |  |
| ` sketch ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve; null when it was not solved again. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type SketchSolve

` object `

The sketch's solve after an edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left, a sketch's drawn 3D curves' included (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the constraints solved, keeping the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planar_dof ` | ` integer \| null ` | No | For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` wires_solved ` | ` boolean \| null ` | No | For a sketch with drawn 3D curves: whether its 3D constraints hold. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SketchSolve": {
      "description": "The sketch's solve after an edit.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left, a sketch's drawn 3D curves' included (#10608).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "planar_dof": {
          "description": "For a sketch with drawn 3D curves: the planar sketch's own degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "solved": {
          "description": "Whether the constraints solved, keeping the sketch's orientation.",
          "type": "boolean"
        },
        "wires_solved": {
          "description": "For a sketch with drawn 3D curves: whether its 3D constraints hold.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "solved",
        "dof"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.construction` returns.",
  "properties": {
    "changed": {
      "description": "How many curves changed.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "construction": {
      "description": "Whether they are construction now.",
      "type": "boolean"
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
      "anyOf": [
        {
          "$ref": "#/$defs/SketchSolve"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve; null when it was not solved again."
    }
  },
  "required": [
    "changed",
    "construction",
    "sketch"
  ],
  "title": "ConstructionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curves: [ids], value?: bool (default: construction unless all of them already are)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "construction",
  "id": "sketch.construction",
  "label": "Normal/Construction",
  "panel": "CREATE",
  "params": "curves: [ids], value?: bool (default: construction unless all of them already are)",
  "shortcut": "X",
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
| [0.61.0](../../0.61.0/commands/sketch.construction.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.construction.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.construction.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.construction.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.construction.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.construction.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.construction.md) | unchanged | input: modified |
| [0.48.1](../../0.48.1/commands/sketch.construction.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.construction.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/sketch.construction.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.construction.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
