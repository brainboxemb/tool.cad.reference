{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.trim",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.trim.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.trim.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.trim.json)

## Input JSON Schema

Remove the piece between the nearest boundaries around the pick. Crossings with other curves and points constrained onto the curve are boundaries. With no boundaries the whole curve goes. Trimming a curve that has offsets, or a piece of an offset's copy, releases the offset into the dimensions that held it (#8074). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` SketchPickPoint `](#input-json-schema-type-sketchpickpoint) | Yes | A point on the piece to remove, in mm (\`\[x, y\]\` on the sketch plane, or \`\[x, y, z\]\` in world space for a 3D sketch curve). |  |
| ` curve ` | ` string ` | Yes | The curve to trim, by id. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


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

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchPickPoint

[` Point2 `](#input-json-schema-type-point2) \| [` Point3 `](#input-json-schema-type-point3)

A point in mm: \[x, y\] on the sketch plane, or \[x, y, z\] in world space for a 3D sketch curve.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — [` Point3 `](#input-json-schema-type-point3)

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
    "SketchPickPoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "$ref": "#/$defs/Point3"
        }
      ],
      "description": "A point in mm: [x, y] on the sketch plane, or [x, y, z] in world space for a 3D sketch curve."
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
  "description": "Remove the piece between the nearest boundaries around the pick. Crossings with other curves\nand points constrained onto the curve are boundaries. With no boundaries the whole curve goes.\nTrimming a curve that has offsets, or a piece of an offset's copy, releases the offset into\nthe dimensions that held it (#8074). One undo step.",
  "properties": {
    "at": {
      "$ref": "#/$defs/SketchPickPoint",
      "description": "A point on the piece to remove, in mm (`[x, y]` on the sketch plane, or `[x, y, z]` in\nworld space for a 3D sketch curve)."
    },
    "curve": {
      "description": "The curve to trim, by id.",
      "type": "string"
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
    "curve",
    "at"
  ],
  "title": "TrimParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.trim\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` result ` | [` TrimOutcome `](#output-json-schema-type-trimoutcome) | Yes | What was removed. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` released_patterns ` | ` array ` of (` string `) | No | The ids of the sketch patterns the cut released: their copies are ordinary geometry now, and no longer follow the pattern's quantity or spacing. Left out when there is none. |  |
| ` warnings ` | ` array ` of (` string `) | No | The features the cut left on one piece of the line, and what each has now: a Frame Member that does not follow the other pieces, or gets new members on them, and an edge flange or hem on the side of a sheet. Left out when there is none. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` released_patterns `

- ` Array item ` — ` string `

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
  "description": "What `sketch.trim` returns.",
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
      "description": "The ids of the sketch patterns the cut released: their copies are ordinary geometry now, and\nno longer follow the pattern's quantity or spacing. Left out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "result": {
      "$ref": "#/$defs/TrimOutcome",
      "description": "What was removed."
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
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
    "result",
    "sketch"
  ],
  "title": "TrimResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: id, at: [x,y] (the piece to remove: between the nearest crossings or points constrained onto the curve). Trimming a line, circle or arc that has offsets, or a piece of an offset's copy (from one curve, or from several lines and arcs), releases the offset first (offset_released: curve ids): each copy keeps following its source at the offset's distance, held by dimensions that keep the offset's parameter. Cutting a curve of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "trim",
  "id": "sketch.trim",
  "label": "Trim",
  "panel": "MODIFY",
  "params": "curve: id, at: [x,y] (the piece to remove: between the nearest crossings or points constrained onto the curve). Trimming a line, circle or arc that has offsets, or a piece of an offset's copy (from one curve, or from several lines and arcs), releases the offset first (offset_released: curve ids): each copy keeps following its source at the offset's distance, held by dimensions that keep the offset's parameter. Cutting a curve of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": false,
      "label": "Trim",
      "tab": "Sketch"
    }
  ],
  "shortcut": "T",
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
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
