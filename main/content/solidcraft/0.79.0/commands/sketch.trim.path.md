{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.trim.path",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.trim.path.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.trim.path.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.trim.path.json)

## Input JSON Schema

Trim every piece a path drawn across the sketch crosses, as \`sketch.trim\` removes the piece at each crossing, in the order the path crosses them. A piece crossed again after it is gone is not trimmed twice. Projected geometry, infinite lines, offset outputs other than a single line's, and pieces \`sketch.trim\` refuses are passed over (the reply's \`skipped\` says why). One undo step; with \`dry\_run\`, nothing changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of ([` Point2 `](#input-json-schema-type-point2)) | Yes | The path: 2 to 2000 positions in mm. | minItems: ` 2 `; maxItems: ` 2000 ` |
| ` dry_run ` | ` boolean \| null ` | No | Report what would be trimmed without changing the design. Default: false. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — [` Point2 `](#input-json-schema-type-point2)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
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
  "description": "Trim every piece a path drawn across the sketch crosses, as `sketch.trim` removes the piece\nat each crossing, in the order the path crosses them. A piece crossed again after it is gone\nis not trimmed twice. Projected geometry, infinite lines, offset outputs other than a single\nline's, and pieces `sketch.trim` refuses are passed over (the reply's `skipped` says why).\nOne undo step; with `dry_run`, nothing changes.",
  "properties": {
    "dry_run": {
      "default": null,
      "description": "Report what would be trimmed without changing the design. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "points": {
      "description": "The path: 2 to 2000 positions in mm.",
      "items": {
        "$ref": "#/$defs/Point2"
      },
      "maxItems": 2000,
      "minItems": 2,
      "type": "array"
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
    "points"
  ],
  "title": "TrimPathParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.trim.path\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` removed ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each removed piece as a polyline of \[x, y\] points, in the same order. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` skipped ` | ` array ` of (` string `) | Yes | Why crossings were passed over, each reason once. |  |
| ` trimmed ` | ` array ` of ([` TrimOutcome `](#output-json-schema-type-trimoutcome)) | Yes | Each trim's result, in the order the path crossed the pieces. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` dry_run ` | ` boolean \| null ` | No | \`true\` for a \`dry\_run\`, which changed nothing; left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` released_patterns ` | ` array ` of (` string `) | No | The ids of the sketch patterns the trims released (in a \`dry\_run\`, would release): their copies are ordinary geometry now, and no longer follow the pattern's quantity or spacing. Left out when there is none. |  |
| ` warnings ` | ` array ` of (` string `) | No | The features the cut left on one piece of the line, and what each has now: a Frame Member that does not follow the other pieces, or gets new members on them, and an edge flange or hem on the side of a sheet. Left out when there is none. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` released_patterns `

- ` Array item ` — ` string `

### Structure: ` removed `

- ` Array item ` — ` array ` of (` array ` of (` number `))
    - ` Array item ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `

### Structure: ` skipped `

- ` Array item ` — ` string `

### Structure: ` trimmed `

- ` Array item ` — [` TrimOutcome `](#output-json-schema-type-trimoutcome)

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Created

` object `

What a command added to its sketch: the ids that the sketch has now and did not before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes | Constraint ids, dimensions not among them. |  |
| ` curves ` | ` array ` of (` string `) | Yes | Curve ids. |  |
| ` dimensions ` | ` array ` of (` string `) | Yes | Dimension ids. |  |
| ` points ` | ` array ` of (` string `) | Yes | Point ids. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` wires ` | ` array ` of (` string `) | No | The ids of 3D curves, when the command made any. |  |


#### Output JSON Schema type TrimOutcome

` object ` \| ` object ` \| ` object `

What \`sketch.trim\` removed from a curve, and what became of it.

- ` anyOf 1 ` — ` object `: Nothing crossed the curve: it went whole.
    - ` deleted ` — ` string ` (required in this object): The curve that went.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` offset_released ` — ` array ` of (` string `): Single-line offsets whose linked extents the trim released.
        - ` Array item ` — ` string `
- ` anyOf 2 ` — ` object `: A free-form curve (a spline) was trimmed: it was replaced by pieces.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` offset_released ` — ` array ` of (` string `): Single-line offsets whose linked extents the trim released.
        - ` Array item ` — ` string `
    - ` pieces ` — ` array \| null ` (required in this object): The ids of the pieces that are left; \`null\` when nothing was left to cut at.
        - ` Array item ` — ` string `
    - ` trimmed ` — ` string ` (required in this object): The curve that was trimmed.
- ` anyOf 3 ` — ` object `: The piece went; the curve keeps its id and the rest is joined to what cut it.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` follows ` — ` string \| null `: The projected curve the kept piece follows when the model changes: the trim cut a live copy of it and the curve itself stays, hidden, in its link.
    - ` offset_released ` — ` array ` of (` string `): Single-line offsets whose linked extents the trim released.
        - ` Array item ` — ` string `
    - ` trimmed ` — ` string ` (required in this object): The curve that was trimmed.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Created": {
      "description": "What a command added to its sketch: the ids that the sketch has now and did not before.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
    "TrimOutcome": {
      "anyOf": [
        {
          "description": "Nothing crossed the curve: it went whole.",
          "properties": {
            "deleted": {
              "description": "The curve that went.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "offset_released": {
              "description": "Single-line offsets whose linked extents the trim released.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "deleted"
          ],
          "type": "object"
        },
        {
          "description": "A free-form curve (a spline) was trimmed: it was replaced by pieces.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "offset_released": {
              "description": "Single-line offsets whose linked extents the trim released.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "pieces": {
              "description": "The ids of the pieces that are left; `null` when nothing was left to cut at.",
              "items": {
                "type": "string"
              },
              "type": [
                "array",
                "null"
              ]
            },
            "trimmed": {
              "description": "The curve that was trimmed.",
              "type": "string"
            }
          },
          "required": [
            "trimmed",
            "pieces"
          ],
          "type": "object"
        },
        {
          "description": "The piece went; the curve keeps its id and the rest is joined to what cut it.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "follows": {
              "description": "The projected curve the kept piece follows when the model changes: the trim cut a live\ncopy of it and the curve itself stays, hidden, in its link.",
              "type": [
                "string",
                "null"
              ]
            },
            "offset_released": {
              "description": "Single-line offsets whose linked extents the trim released.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "trimmed": {
              "description": "The curve that was trimmed.",
              "type": "string"
            }
          },
          "required": [
            "trimmed"
          ],
          "type": "object"
        }
      ],
      "description": "What `sketch.trim` removed from a curve, and what became of it."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.trim.path` returns.",
  "properties": {
    "created": {
      "anyOf": [
        {
          "$ref": "#/$defs/Created"
        },
        {
          "type": "null"
        }
      ],
      "description": "Everything the call added to the sketch: `{points, curves, constraints, dimensions}`."
    },
    "dry_run": {
      "description": "`true` for a `dry_run`, which changed nothing; left out otherwise.",
      "type": [
        "boolean",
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
    "released_patterns": {
      "description": "The ids of the sketch patterns the trims released (in a `dry_run`, would release): their copies are ordinary geometry now, and\nno longer follow the pattern's quantity or spacing. Left out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed": {
      "description": "Each removed piece as a polyline of [x, y] points, in the same order.",
      "items": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "skipped": {
      "description": "Why crossings were passed over, each reason once.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "trimmed": {
      "description": "Each trim's result, in the order the path crossed the pieces.",
      "items": {
        "$ref": "#/$defs/TrimOutcome"
      },
      "type": "array"
    },
    "warnings": {
      "description": "The features the cut left on one piece of the line, and what each has now: a Frame Member that\ndoes not follow the other pieces, or gets new members on them, and an edge flange or hem on\nthe side of a sheet. Left out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "trimmed",
    "removed",
    "skipped",
    "sketch"
  ],
  "title": "TrimPathResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
points: [[x,y]…] (2…2000 positions: a path drawn across the sketch). Every piece the path crosses is removed as `sketch.trim` removes the piece at that crossing, in the order the path crosses them; a piece crossed again after it is gone is not trimmed twice; offset copies are trimmed as `sketch.trim` trims them, keeping their distance; projected geometry, infinite lines, offset copies trim can't release and pieces trim refuses are passed over (why in `skipped`). dry_run?: bool (report without changing the design). One undo step → trimmed: [each trim's result], removed: [[[x,y]…]] (each removed piece as a polyline), released_patterns: ids of the sketch patterns it releases, as `sketch.trim` does; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "trim",
  "id": "sketch.trim.path",
  "label": "Trim Along Path",
  "panel": "",
  "params": "points: [[x,y]…] (2…2000 positions: a path drawn across the sketch). Every piece the path crosses is removed as `sketch.trim` removes the piece at that crossing, in the order the path crosses them; a piece crossed again after it is gone is not trimmed twice; offset copies are trimmed as `sketch.trim` trims them, keeping their distance; projected geometry, infinite lines, offset copies trim can't release and pieces trim refuses are passed over (why in `skipped`). dry_run?: bool (report without changing the design). One undo step → trimmed: [each trim's result], removed: [[[x,y]…]] (each removed piece as a polyline), released_patterns: ids of the sketch patterns it releases, as `sketch.trim` does; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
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
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
