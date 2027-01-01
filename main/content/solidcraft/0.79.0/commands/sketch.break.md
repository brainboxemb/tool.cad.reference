{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.break",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.break.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.break.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.break.json)

## Input JSON Schema

Split a curve in two or more, at the boundaries around the pick (\`at\`) or at given positions (\`points\`). At a point where the curve ends and another curve meets, the curve gets its own end there and the two are no longer joined. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curve ` | ` string ` | Yes | The curve to break, by id. |  |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) | No | A point on the piece to split out, in mm. Each side ends at the nearest crossing or point constrained onto the curve. A drawn 3D line or arc splits at its point over this place instead. Used when \`points\` is not given. |  |
| ` points ` | ` array ` of ([` Point2 `](#input-json-schema-type-point2)) | No | Positions to break at, 1 to 1000, in mm, projected onto the curve; duplicates are merged. A position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre. When this key is there, \`at\` is not used. | maxItems: ` 1000 ` |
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
  "anyOf": [
    {
      "required": [
        "at"
      ]
    },
    {
      "required": [
        "points"
      ]
    }
  ],
  "description": "Split a curve in two or more, at the boundaries around the pick (`at`) or at given\npositions (`points`). At a point where the curve ends and another curve meets, the curve\ngets its own end there and the two are no longer joined. One undo step.",
  "properties": {
    "at": {
      "$ref": "#/$defs/Point2",
      "description": "A point on the piece to split out, in mm. Each side ends at the nearest crossing\nor point constrained onto the curve. A drawn 3D line or arc splits at its point over\nthis place instead. Used when `points` is not given."
    },
    "curve": {
      "description": "The curve to break, by id.",
      "type": "string"
    },
    "points": {
      "description": "Positions to break at, 1 to 1000, in mm, projected onto the curve; duplicates are\nmerged. A position on a point already held on the curve, such as a Divide Curve point,\nends both pieces on that point; on a line or arc this includes a point held at another\nline's middle, such as a center rectangle's centre. When this key is there, `at` is not\nused.",
      "items": {
        "$ref": "#/$defs/Point2"
      },
      "maxItems": 1000,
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
    "curve"
  ],
  "title": "BreakParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.break\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The curve's id and its new pieces' ids, in order along it. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | [` Created `](#output-json-schema-type-created) \| ` null ` | No | Everything the call added to the sketch: \`\{points, curves, constraints, dimensions\}\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` follows ` | ` string \| null ` | No | The projected curve the pieces follow when the model changes (it stays, hidden, in its link). |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` released_patterns ` | ` array ` of (` string `) | No | The ids of the sketch patterns the cut released: their copies are ordinary geometry now, and no longer follow the pattern's quantity or spacing. Left out when there is none. |  |
| ` warnings ` | ` array ` of (` string `) | No | The features the cut left on one piece of the line, and what each has now: a Frame Member that does not follow the other pieces, or gets new members on them, and an edge flange or hem on the side of a sheet. Left out when there is none. |  |


### Structure: ` created `

- ` anyOf 1 ` — [` Created `](#output-json-schema-type-created)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` Array item ` — ` string `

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
  "description": "What `sketch.break` returns.",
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
      "description": "The curve's id and its new pieces' ids, in order along it.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "follows": {
      "description": "The projected curve the pieces follow when the model changes (it stays, hidden, in its link).",
      "type": [
        "string",
        "null"
      ]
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
    "curves",
    "sketch"
  ],
  "title": "BreakResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged; a position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires. Breaking a circle of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_break",
  "id": "sketch.break",
  "label": "Break",
  "panel": "MODIFY",
  "params": "curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged; a position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires. Breaking a circle of a sketch pattern releases the pattern (released_patterns: ids): the copies stay as ordinary geometry; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Break",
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
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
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
