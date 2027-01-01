{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.chamfer.distance_angle",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.chamfer.distance_angle.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.chamfer.distance_angle.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.chamfer.distance_angle.json)

## Input JSON Schema

Cut one or several corners of two lines with a straight line that is \`distance\` back along \`a\` and meets \`b\` at \`angle\` from \`a\`. A point's \`a\` is the first of its two lines in curve order. Two lines that share no end are first brought to where they meet, as in \`sketch.fillet\`. Every corner is cut alike, in one undo step, and a corner that cannot be cut refuses them all.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | The angle of the cut from \`a\`, in degrees (a number). It must leave room to meet the other line. | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` distance ` | ` number ` | Yes | How far back from the corner along \`a\`, in mm (a number). | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` a ` | ` string ` | No | One of the two curves that meet at the corner (used when \`point\` is not text). Two lines that share no end are first brought to where they meet. |  |
| ` b ` | ` string ` | No | The other curve of the corner (see \`a\`). |  |
| ` point ` | ` string \| null ` | No | A corner's point reference (\`l1.end\`): the point two curves share. Used when \`points\` is not a list; it takes the place of \`a\` and \`b\` when it is text. |  |
| ` points ` | ` array \| null ` | No | Several corners in one go, 1 to 500, all cut alike: each a point reference or \`\{a, b\}\` (an object with \`point\`, \`a\` or \`b\`). When it is a list, \`point\`, \`a\` and \`b\` are not used. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |


### Structure: ` points `

- ` Array item ` — [` SketchCorner `](#input-json-schema-type-sketchcorner)

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type SketchCorner

` string ` \| ` object ` \| ` object `

A corner: its point's reference ("l1.end"), or \{"point"\}, or \{"a", "b"\}, the two curves that meet there.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` point ` — ` string ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` a ` — ` string ` (required in this object)
    - ` b ` — ` string ` (required in this object)

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "SketchCorner": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "point": {
              "type": "string"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "properties": {
            "a": {
              "type": "string"
            },
            "b": {
              "type": "string"
            }
          },
          "required": [
            "a",
            "b"
          ],
          "type": "object"
        }
      ],
      "description": "A corner: its point's reference (\"l1.end\"), or {\"point\"}, or {\"a\", \"b\"}, the two curves that meet there."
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
        "point"
      ]
    },
    {
      "required": [
        "a",
        "b"
      ]
    },
    {
      "required": [
        "points"
      ]
    }
  ],
  "description": "Cut one or several corners of two lines with a straight line that is `distance` back along\n`a` and meets `b` at `angle` from `a`. A point's `a` is the first of its two lines in curve\norder. Two lines that share no end are first brought to where they meet, as in\n`sketch.fillet`. Every corner is cut alike, in one undo step, and a corner that cannot be\ncut refuses them all.",
  "properties": {
    "a": {
      "description": "One of the two curves that meet at the corner (used when `point` is not text). Two lines\nthat share no end are first brought to where they meet.",
      "type": "string"
    },
    "angle": {
      "description": "The angle of the cut from `a`, in degrees (a number). It must leave room to meet the\nother line.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "b": {
      "description": "The other curve of the corner (see `a`).",
      "type": "string"
    },
    "distance": {
      "description": "How far back from the corner along `a`, in mm (a number).",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "point": {
      "description": "A corner's point reference (`l1.end`): the point two curves share. Used when `points` is\nnot a list; it takes the place of `a` and `b` when it is text.",
      "type": [
        "string",
        "null"
      ]
    },
    "points": {
      "description": "Several corners in one go, 1 to 500, all cut alike: each a point reference or `{a, b}`\n(an object with `point`, `a` or `b`). When it is a list, `point`, `a` and `b` are not\nused.",
      "items": {
        "$ref": "#/$defs/SketchCorner"
      },
      "type": [
        "array",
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
    "distance",
    "angle"
  ],
  "title": "ChamferDistanceAngleParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the \`sketch.chamfer.\*\` commands return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The lines made, one per corner, in order. |  |
| ` moved_to_virtual_corner ` | ` array ` of (` string `) | Yes | The constraints and dimensions that moved to a virtual corner. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` virtual_corners ` | ` array ` of (` string `) | Yes | The points of corners kept as virtual sharp corners. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` offset_released ` | ` array ` of (` string `) | No | The offsets whose corners were cut, released into ordinary curves: their curve ids. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Says which projected curves had their link broken. Left out when none had. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` moved_to_virtual_corner `

- ` Array item ` — ` string `

### Structure: ` offset_released `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` virtual_corners `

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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the `sketch.chamfer.*` commands return.",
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
    "curves": {
      "description": "The lines made, one per corner, in order.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved_to_virtual_corner": {
      "description": "The constraints and dimensions that moved to a virtual corner.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "offset_released": {
      "description": "The offsets whose corners were cut, released into ordinary curves: their curve ids.",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "virtual_corners": {
      "description": "The points of corners kept as virtual sharp corners.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "warning": {
      "description": "Says which projected curves had their link broken. Left out when none had.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "curves",
    "virtual_corners",
    "moved_to_virtual_corner",
    "sketch"
  ],
  "title": "ChamferResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
point | points: [corners] (every corner cut alike; a corner is a point reference or {a, b}, and a point's `a` is the first of its two lines in curve order) | a, b: a corner of two lines (two that share no end are first brought to where they meet, as in sketch.fillet); distance: along a, angle: deg from a; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_chamfer_angle",
  "id": "sketch.chamfer.distance_angle",
  "label": "Distance and Angle Chamfer",
  "panel": "MODIFY",
  "params": "point | points: [corners] (every corner cut alike; a corner is a point reference or {a, b}, and a point's `a` is the first of its two lines in curve order) | a, b: a corner of two lines (two that share no end are first brought to where they meet, as in sketch.fillet); distance: along a, angle: deg from a; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Distance and Angle Chamfer",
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
