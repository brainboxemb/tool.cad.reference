{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.constraint.curvature",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.constraint.curvature.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.constraint.curvature.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.constraint.curvature.json)

## Input JSON Schema

Make two curves meet with curvature continuity (G2): they must share an end point.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` CurveId `](#input-json-schema-type-curveid) \| ` null ` | Yes | The first curve's id. |  |
| ` b ` | [` CurveId `](#input-json-schema-type-curveid) \| ` null ` | Yes | The second curve's id. |  |
| ` if_redundant ` | ` string \| null ` | No | \`refuse\` (any case) refuses the constraint when the others already determine it. Anything else keeps it, shown dimmed as redundant. Read only then. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` a `

- ` anyOf 1 ` — [` CurveId `](#input-json-schema-type-curveid)
- ` anyOf 2 ` — ` null `

### Structure: ` b `

- ` anyOf 1 ` — [` CurveId `](#input-json-schema-type-curveid)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CurveId

` string ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `

A curve's id in the sketch, such as \`c3\`, or a model edge or another sketch's curve projected into the sketch first.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified ` \| ` not specified `
    - ` axis ` — ` string `: enum: ` ["X", "Y", "Z"] `
    - ` body ` — ` string `
    - ` curve ` — ` string `
    - ` edge ` — [` Point3 `](#input-json-schema-type-point3)
    - ` plane ` — ` string `: An origin plane's name, or a construction plane's name or id: the line where it cuts the sketch.
    - ` point ` — ` string `
    - ` sketch ` — [` SketchKey `](#input-json-schema-type-sketchkey)
    - ` vertex ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 1 ` — ` not specified `
    - ` anyOf 2 ` — ` not specified `
    - ` anyOf 3 ` — ` not specified `
    - ` anyOf 4 ` — ` not specified `
    - ` anyOf 5 ` — ` not specified `
    - ` anyOf 6 ` — ` not specified `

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

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CurveId": {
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
            },
            {
              "required": [
                "sketch",
                "curve"
              ]
            },
            {
              "required": [
                "sketch",
                "point"
              ]
            },
            {
              "required": [
                "axis"
              ]
            },
            {
              "required": [
                "plane"
              ]
            }
          ],
          "properties": {
            "axis": {
              "enum": [
                "X",
                "Y",
                "Z"
              ],
              "type": "string"
            },
            "body": {
              "type": "string"
            },
            "curve": {
              "type": "string"
            },
            "edge": {
              "$ref": "#/$defs/Point3"
            },
            "plane": {
              "description": "An origin plane's name, or a construction plane's name or id: the line where it cuts the sketch.",
              "type": "string"
            },
            "point": {
              "type": "string"
            },
            "sketch": {
              "$ref": "#/$defs/SketchKey"
            },
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "type": "object"
        }
      ],
      "description": "A curve's id in the sketch, such as `c3`, or a model edge or another sketch's curve projected into the sketch first."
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
  "description": "Make two curves meet with curvature continuity (G2): they must share an end point.",
  "properties": {
    "a": {
      "anyOf": [
        {
          "$ref": "#/$defs/CurveId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The first curve's id."
    },
    "b": {
      "anyOf": [
        {
          "$ref": "#/$defs/CurveId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The second curve's id."
    },
    "if_redundant": {
      "default": null,
      "description": "`refuse` (any case) refuses the constraint when the others already determine it. Anything\nelse keeps it, shown dimmed as redundant. Read only then.",
      "type": [
        "string",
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
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "CurvatureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the curvature constraint returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraint ` | ` string ` | Yes | The new constraint's id. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` not specified ` | No | What the command added to its sketch, \`\{points, curves, constraints, dimensions\}\` (lists of ids): the session adds it to the reply of a sketch command, so the handler leaves it out. |  |
| ` determined_by ` | ` array \| null ` | No | The constraints that already determine it, as "id (Name)" (present only when redundant). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` redundant ` | ` boolean ` | No | \`true\` when the other constraints already determine it (present only then). |  |


### Structure: ` determined_by `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the curvature constraint returns.",
  "properties": {
    "constraint": {
      "description": "The new constraint's id.",
      "type": "string"
    },
    "created": {
      "description": "What the command added to its sketch, `{points, curves, constraints, dimensions}` (lists\nof ids): the session adds it to the reply of a sketch command, so the handler leaves it out."
    },
    "determined_by": {
      "description": "The constraints that already determine it, as \"id (Name)\" (present only when redundant).",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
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
    },
    "redundant": {
      "description": "`true` when the other constraints already determine it (present only then).",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    }
  },
  "required": [
    "constraint",
    "sketch"
  ],
  "title": "ConstraintAdded",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: two curves sharing an end point (curvature continuous, G2); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_smooth",
  "id": "sketch.constraint.curvature",
  "label": "Curvature",
  "panel": "CONSTRAINTS",
  "params": "a, b: two curves sharing an end point (curvature continuous, G2); sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Constrain",
      "in_menu": true,
      "label": "Curvature",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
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
