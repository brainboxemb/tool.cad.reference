{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.loose_ends.tie",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.loose_ends.tie.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.loose_ends.tie.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.loose_ends.tie.json)

## Input JSON Schema

Tie each untied end to what it touches: coincident with another curve's end, or on another curve. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | [` PointIds `](#input-json-schema-type-pointids) \| ` null ` | No | The untied ends to tie, by point id (default: every untied end). An id that isn't an untied end is left as it is. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No |  |  |


### Structure: ` points `

- ` anyOf 1 ` — [` PointIds `](#input-json-schema-type-pointids)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type PointIds

` array ` of (` string `)

Point ids, such as \`p3\`. maxItems: ` 10000 `

- ` Array item ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "PointIds": {
      "description": "Point ids, such as `p3`.",
      "items": {
        "type": "string"
      },
      "maxItems": 10000,
      "type": "array"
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
  "description": "Tie each untied end to what it touches: coincident with another curve's end, or on another\ncurve. One undo step.",
  "properties": {
    "points": {
      "anyOf": [
        {
          "$ref": "#/$defs/PointIds"
        },
        {
          "type": "null"
        }
      ],
      "description": "The untied ends to tie, by point id (default: every untied end). An id that isn't an\nuntied end is left as it is."
    },
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "TieLooseEndsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.loose\_ends.tie\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | The ids of the constraints added, one per end tied. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` untied ` | ` array ` of ([` UntiedEnd `](#output-json-schema-type-untiedend)) | Yes | The untied ends left. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` untied `

- ` Array item ` — [` UntiedEnd `](#output-json-schema-type-untiedend)

### Referenced types

#### Output JSON Schema type Touches

` object ` \| ` object `

What an untied end touches.

- ` oneOf 1 ` — ` object `: Another curve's end, by point id.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` point ` — ` string \| null ` (required in this object)
- ` oneOf 2 ` — ` object `: A curve, by id.
    - ` curve ` — ` string \| null ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type UntiedEnd

` object `

An end that touches another curve only by position.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| null ` | Yes | Where it is, in sketch coordinates. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` curve ` | ` string \| null ` | Yes | The curve it ends. |  |
| ` point ` | ` string \| null ` | Yes | The end's point id. |  |
| ` touches ` | [` Touches `](#output-json-schema-type-touches) | Yes | What it touches: another curve's end, or a curve. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Touches": {
      "description": "What an untied end touches.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "Another curve's end, by point id.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "point": {
              "type": [
                "string",
                "null"
              ]
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A curve, by id.",
          "properties": {
            "curve": {
              "type": [
                "string",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "curve"
          ],
          "type": "object"
        }
      ]
    },
    "UntiedEnd": {
      "description": "An end that touches another curve only by position.",
      "properties": {
        "at": {
          "description": "Where it is, in sketch coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "curve": {
          "description": "The curve it ends.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The end's point id.",
          "type": [
            "string",
            "null"
          ]
        },
        "touches": {
          "$ref": "#/$defs/Touches",
          "description": "What it touches: another curve's end, or a curve."
        }
      },
      "required": [
        "point",
        "curve",
        "at",
        "touches"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.loose_ends.tie` returns.",
  "properties": {
    "constraints": {
      "description": "The ids of the constraints added, one per end tied.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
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
    "untied": {
      "description": "The untied ends left.",
      "items": {
        "$ref": "#/$defs/UntiedEnd"
      },
      "type": "array"
    }
  },
  "required": [
    "constraints",
    "sketch",
    "untied"
  ],
  "title": "TiedLooseEnds",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
points?: [point ids] (default: every untied end): ties each untied end to what it touches, coincident with another curve's end or on another curve. Returns constraints: [ids added], and the untied ends left; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "c_coincident",
  "id": "sketch.loose_ends.tie",
  "label": "Tie Loose Ends",
  "panel": "",
  "params": "points?: [point ids] (default: every untied end): ties each untied end to what it touches, coincident with another curve's end or on another curve. Returns constraints: [ids added], and the untied ends left; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
