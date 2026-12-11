{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.insert_airfoil",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.insert_airfoil.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.insert_airfoil.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.insert_airfoil.json)

## Input JSON Schema

Insert an airfoil coordinate file (.dat, Selig or Lednicer) into a sketch as one fit point spline through every point of the file, at the chord given, with a line across an open trailing edge: the active sketch, or a new one when none is being edited. Give the file as \`path\` or as \`text\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` chord ` | [` PositiveMm `](#input-json-schema-type-positivemm) | Yes | The chord in mm, above 0: the file's \`x\` from 0 to 1 becomes 0 to \`chord\`. |  |
| ` angle ` | [` AngleDegrees `](#input-json-schema-type-angledegrees) | No | A turn in degrees about the pivot, counter-clockwise in the sketch. Default: 0. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | The sketch point, in mm, \[x, y\], where the pivot goes. Default: \[0, 0\]. |  |
| ` flip ` | ` boolean \| null ` | No | \`true\` mirrors the section across its chord line (the upper side goes to negative y), before the turn. Default: false. | default: ` null ` |
| ` format ` | [` AirfoilFormat `](#input-json-schema-type-airfoilformat) \| ` null ` | No | The file's layout, when the content should not decide: "selig" or "lednicer", any case. Default: told apart by the content. |  |
| ` name ` | ` not specified ` | No | Read only when no sketch is being edited: the new sketch's name. Ignored (and not checked) while a sketch is being edited. |  |
| ` path ` | ` not specified ` | No | The file to read (not blank, fewer than 4096 UTF-8 bytes). Used when \`text\` is not given; ignored when it is. |  |
| ` pivot ` | [` ChordShare `](#input-json-schema-type-chordshare) | No | Where along the chord the section is placed and turned, as a share of the chord: 0 is the leading edge, 0.25 the quarter-chord point, 1 the trailing edge. Default: 0. |  |
| ` plane ` | ` not specified ` | No | Read only when no sketch is being edited: the plane of the new sketch, as \`sketch.create\` takes it. Default: XY. Ignored (and not checked) while a sketch is being edited. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch to insert into: its feature id or its name. Default: the one being edited (a new one when none is). |  |
| ` text ` | [` AirfoilText `](#input-json-schema-type-airfoiltext) \| ` null ` | No | The file itself, as text. Wins over \`path\`. At most 1 MiB (\`MAX\_AIRFOIL\_BYTES\`). |  |
| ` tolerance ` | ` number \| null ` | No | The distance in mm within which points of the file become one sketch point, 1e-9 to 10 (a value outside is brought inside; one that is not above 0 reads as the default). Within it the trailing edge counts as closed. Default: 0.0001. | default: ` null `; format: ` "double" ` |


### Structure: ` at `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` format `

- ` anyOf 1 ` — [` AirfoilFormat `](#input-json-schema-type-airfoilformat)
- ` anyOf 2 ` — ` null `

### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` text `

- ` anyOf 1 ` — [` AirfoilText `](#input-json-schema-type-airfoiltext)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AirfoilFormat

` string `

The file's layout: "selig" (one loop from the trailing edge) or "lednicer" (point counts, then each side from the leading edge), in any case.


#### Input JSON Schema type AirfoilText

` string `




#### Input JSON Schema type AngleDegrees

` number `

An angle in degrees.


#### Input JSON Schema type ChordShare

` number `

A share of the chord: 0 is the leading edge, 1 the trailing edge.


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type PositiveMm

` number `

A size in mm, above 0. exclusiveMinimum: ` 0 `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AirfoilFormat": {
      "description": "The file's layout: \"selig\" (one loop from the trailing edge) or \"lednicer\" (point counts, then each side from the leading edge), in any case.",
      "type": "string"
    },
    "AirfoilText": {
      "type": "string"
    },
    "AngleDegrees": {
      "description": "An angle in degrees.",
      "type": "number"
    },
    "ChordShare": {
      "description": "A share of the chord: 0 is the leading edge, 1 the trailing edge.",
      "type": "number"
    },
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
    "PositiveMm": {
      "description": "A size in mm, above 0.",
      "exclusiveMinimum": 0,
      "type": "number"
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
        "text"
      ]
    },
    {
      "properties": {
        "path": {
          "maxLength": 4095,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      },
      "required": [
        "path"
      ]
    }
  ],
  "description": "Insert an airfoil coordinate file (.dat, Selig or Lednicer) into a sketch as one fit point spline through every point of the file, at the chord given, with a line across an open trailing edge: the active sketch, or a new one when none is being edited. Give the file as `path` or as `text`. One undo step.",
  "properties": {
    "angle": {
      "$ref": "#/$defs/AngleDegrees",
      "description": "A turn in degrees about the pivot, counter-clockwise in the sketch. Default: 0."
    },
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch point, in mm, [x, y], where the pivot goes. Default: [0, 0]."
    },
    "chord": {
      "$ref": "#/$defs/PositiveMm",
      "description": "The chord in mm, above 0: the file's `x` from 0 to 1 becomes 0 to `chord`."
    },
    "flip": {
      "default": null,
      "description": "`true` mirrors the section across its chord line (the upper side goes to negative y),\nbefore the turn. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "format": {
      "anyOf": [
        {
          "$ref": "#/$defs/AirfoilFormat"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file's layout, when the content should not decide: \"selig\" or \"lednicer\", any case.\nDefault: told apart by the content."
    },
    "name": {
      "description": "Read only when no sketch is being edited: the new sketch's name. Ignored (and not checked)\nwhile a sketch is being edited."
    },
    "path": {
      "description": "The file to read (not blank, fewer than 4096 UTF-8 bytes). Used when `text` is not given;\nignored when it is."
    },
    "pivot": {
      "$ref": "#/$defs/ChordShare",
      "description": "Where along the chord the section is placed and turned, as a share of the chord: 0 is the\nleading edge, 0.25 the quarter-chord point, 1 the trailing edge. Default: 0."
    },
    "plane": {
      "description": "Read only when no sketch is being edited: the plane of the new sketch, as `sketch.create`\ntakes it. Default: XY. Ignored (and not checked) while a sketch is being edited."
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
      "description": "The sketch to insert into: its feature id or its name. Default: the one being edited (a\nnew one when none is)."
    },
    "text": {
      "anyOf": [
        {
          "$ref": "#/$defs/AirfoilText"
        },
        {
          "type": "null"
        }
      ],
      "description": "The file itself, as text. Wins over `path`. At most 1 MiB (`MAX_AIRFOIL_BYTES`)."
    },
    "tolerance": {
      "default": null,
      "description": "The distance in mm within which points of the file become one sketch point, 1e-9 to 10 (a\nvalue outside is brought inside; one that is not above 0 reads as the default). Within it\nthe trailing edge counts as closed. Default: 0.0001.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "chord"
  ],
  "title": "InsertAirfoilParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.insert\_airfoil\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bulge ` | ` number ` | Yes | How far, at most, in mm the spline strays from the straight lines between the file's points, at the chord given: the kernel's certified bound of how far the curve bows between points, most at the nose. | format: ` "double" ` |
| ` created_sketch ` | ` integer \| null ` | Yes | The new sketch's id when no sketch was being edited and one was made; else null. | minimum: ` 0 `; format: ` "uint64" ` |
| ` curves ` | ` integer ` | Yes | How many curves were added: the spline, and a line across an open trailing edge. | minimum: ` 0 `; format: ` "uint" ` |
| ` deviation ` | ` number ` | Yes | How far, at most, in mm a merged point (or the last point of a trailing edge closed within \`tolerance\`) is from the spline point that stands for it, at the chord given: the kernel's certified bound, 0 when no point was merged. | format: ` "double" ` |
| ` format ` | ` string ` | Yes | The layout the file was read as: "selig" or "lednicer". |  |
| ` info ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve afterwards; null when it was not solved. |  |
| ` merged ` | ` integer ` | Yes | How many of those became one sketch point with the point before them (within \`tolerance\`), so the spline passes near, not through, them. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | The name line of the file (empty when it has none). |  |
| ` points ` | ` integer ` | Yes | How many points the file gave, a point written twice in a row counted once. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer ` | Yes | The sketch the section went into, by feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` te_gap ` | ` number ` | Yes | The distance in mm between the first and the last point, at the chord given. | format: ` "double" ` |
| ` trailing_edge ` | ` string ` | Yes | "closed" when the first and the last point are within \`tolerance\` of each other (the spline ends where it starts, sharp), else "open" (a line across the gap closes the profile). |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` info `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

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


#### Output JSON Schema type SketchSolve

` object `

A sketch's solve, as the sketch commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left (0 = fully constrained). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the solve kept the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "SketchSolve": {
      "description": "A sketch's solve, as the sketch commands report it.",
      "properties": {
        "dof": {
          "description": "The degrees of freedom left (0 = fully constrained).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "solved": {
          "description": "Whether the solve kept the sketch's orientation.",
          "type": "boolean"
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
  "description": "What `sketch.insert_airfoil` returns.",
  "properties": {
    "bulge": {
      "description": "How far, at most, in mm the spline strays from the straight lines between the file's\npoints, at the chord given: the kernel's certified bound of how far the curve bows\nbetween points, most at the nose.",
      "format": "double",
      "type": "number"
    },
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
    "created_sketch": {
      "description": "The new sketch's id when no sketch was being edited and one was made; else null.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "curves": {
      "description": "How many curves were added: the spline, and a line across an open trailing edge.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "deviation": {
      "description": "How far, at most, in mm a merged point (or the last point of a trailing edge closed within\n`tolerance`) is from the spline point that stands for it, at the chord given: the kernel's\ncertified bound, 0 when no point was merged.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The layout the file was read as: \"selig\" or \"lednicer\".",
      "type": "string"
    },
    "info": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchSolve"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sketch's solve afterwards; null when it was not solved."
    },
    "merged": {
      "description": "How many of those became one sketch point with the point before them (within\n`tolerance`), so the spline passes near, not through, them.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The name line of the file (empty when it has none).",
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
      "description": "How many points the file gave, a point written twice in a row counted once.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch the section went into, by feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "te_gap": {
      "description": "The distance in mm between the first and the last point, at the chord given.",
      "format": "double",
      "type": "number"
    },
    "trailing_edge": {
      "description": "\"closed\" when the first and the last point are within `tolerance` of each other (the\nspline ends where it starts, sharp), else \"open\" (a line across the gap closes the profile).",
      "type": "string"
    }
  },
  "required": [
    "sketch",
    "created_sketch",
    "curves",
    "name",
    "format",
    "points",
    "merged",
    "trailing_edge",
    "te_gap",
    "deviation",
    "bulge",
    "info"
  ],
  "title": "AirfoilInserted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path | text: airfoil coordinates (.dat, Selig or Lednicer, told apart by content; format?: "selig" | "lednicer" overrides); chord: mm (> 0); pivot?: share of the chord that `at` places and `angle` turns about (0 leading edge, 0.25 quarter chord, 1 trailing edge; default 0); at?: [x,y] mm (default [0,0]); angle?: degrees, counter-clockwise about the pivot; flip?: bool, mirror across the chord line; tolerance?: mm within which points join (default 0.0001; a trailing edge within it is closed, else a line closes it); plane?: (when no sketch is active, a new sketch on it; default XY); name?: the new sketch's name. One fit point spline through every point; replies with the point count, the trailing edge's gap, the largest deviation of merged points and the largest bulge of the spline between points. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "airfoil",
  "id": "sketch.insert_airfoil",
  "label": "Insert Airfoil",
  "panel": "INSERT",
  "params": "path | text: airfoil coordinates (.dat, Selig or Lednicer, told apart by content; format?: \"selig\" | \"lednicer\" overrides); chord: mm (> 0); pivot?: share of the chord that `at` places and `angle` turns about (0 leading edge, 0.25 quarter chord, 1 trailing edge; default 0); at?: [x,y] mm (default [0,0]); angle?: degrees, counter-clockwise about the pivot; flip?: bool, mirror across the chord line; tolerance?: mm within which points join (default 0.0001; a trailing edge within it is closed, else a line closes it); plane?: (when no sketch is active, a new sketch on it; default XY); name?: the new sketch's name. One fit point spline through every point; replies with the point count, the trailing edge's gap, the largest deviation of merged points and the largest bulge of the spline between points. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/sketch.insert_airfoil.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.insert_airfoil.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.insert_airfoil.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.insert_airfoil.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
