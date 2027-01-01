{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.move3d",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.move3d.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.move3d.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.move3d.json)

## Input JSON Schema

Move one fit point of a drawn 3D curve or point, or a point on the sketch plane, to a world point or by a world offset. The points joined to it move too. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by ` | [` Point3 `](#input-json-schema-type-point3) | No | How far the fit point moves, as a world offset \[dx, dy, dz\] in mm. Used when \`to\` is not given. |  |
| ` index ` | ` integer ` | No | Which fit point of the curve, or control point of a control point spline (0 is the first), below 500. Default: 0. | minimum: ` 0 `; maximum: ` 499 ` |
| ` point ` | ` string ` | No | Instead of \`wire\`: a point on the sketch plane (\`l1.end\`, \`p3\`: a line's or an arc's end, a fit point of a spline, a lone point). The lines, arcs and fit-point splines through it, or the lone point, become drawn 3D curves through the same places first (an arc an exact 3D arc); their constraints and dimensions go. Needs 3D Sketch on. |  |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch the curve is in: its feature id or its name. Default: the one being edited. |  |
| ` to ` | [` Point3 `](#input-json-schema-type-point3) | No | Where the fit point goes, as a world point \[x, y, z\] in mm. Wins over \`by\`. The schema requires \`to\` or \`by\`; the handler refuses a call with neither. |  |
| ` wire ` | ` string ` | No | The drawn 3D curve or point to move, by id. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "wire"
          ]
        },
        {
          "required": [
            "point"
          ]
        }
      ]
    },
    {
      "not": {
        "required": [
          "wire",
          "point"
        ]
      }
    },
    {
      "not": {
        "required": [
          "point",
          "index"
        ]
      }
    },
    {
      "anyOf": [
        {
          "required": [
            "to"
          ]
        },
        {
          "required": [
            "by"
          ]
        }
      ]
    }
  ],
  "description": "Move one fit point of a drawn 3D curve or point, or a point on the sketch plane, to a world\npoint or by a world offset. The points joined to it move too. One undo step.",
  "properties": {
    "by": {
      "$ref": "#/$defs/Point3",
      "description": "How far the fit point moves, as a world offset [dx, dy, dz] in mm. Used when `to` is not\ngiven."
    },
    "index": {
      "description": "Which fit point of the curve, or control point of a control point spline (0 is the\nfirst), below 500. Default: 0.",
      "maximum": 499,
      "minimum": 0,
      "type": "integer"
    },
    "point": {
      "description": "Instead of `wire`: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end,\na fit point of a spline, a lone point). The lines, arcs and fit-point splines through it,\nor the lone point, become drawn 3D curves through the same places first (an arc an exact\n3D arc); their constraints and dimensions go. Needs 3D Sketch on.",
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
      "description": "The sketch the curve is in: its feature id or its name. Default: the one being edited."
    },
    "to": {
      "$ref": "#/$defs/Point3",
      "description": "Where the fit point goes, as a world point [x, y, z] in mm. Wins over `by`. The schema\nrequires `to` or `by`; the handler refuses a call with neither."
    },
    "wire": {
      "description": "The drawn 3D curve or point to move, by id.",
      "type": "string"
    }
  },
  "title": "Move3dParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.move3d\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` moved ` | ` integer ` | Yes | How many fit points moved: the one asked for and the points joined to it. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` curves ` | ` array ` of (` string `) | No | With \`point\`: the drawn 3D curves the plane geometry through it became. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` index ` | ` integer \| null ` | No | With \`point\`: which fit point of \`wire\` it is, for moving it again with \`wire\` and \`index\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` wire ` | ` string \| null ` | No | With \`point\`: the drawn curve the moved point is on now (the first of \`curves\`). |  |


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

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.move3d` returns.",
  "properties": {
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
    "curves": {
      "description": "With `point`: the drawn 3D curves the plane geometry through it became.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "With `point`: which fit point of `wire` it is, for moving it again with `wire` and `index`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "moved": {
      "description": "How many fit points moved: the one asked for and the points joined to it.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    "wire": {
      "description": "With `point`: the drawn curve the moved point is on now (the first of `curves`).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "moved",
    "sketch"
  ],
  "title": "Move3dResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
wire: drawn 3D curve or point id, index?: fit point, or control point of a control point spline (default 0) | point: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end, a fit point of a spline, a lone point; needs 3D Sketch on); to: [x,y,z] | by: [dx,dy,dz] (world); points joined to it move too, and the sketch's 3D constraints are solved with the moved point held where it was put (refused when they cannot hold it there, or when it is fixed). A `point` on the plane first turns the lines, arcs and fit-point splines through it (or the lone point) into drawn 3D curves through the same places (an arc into an exact 3D arc), which `curves` lists (`wire` and `index` say where the point is now); their constraints and dimensions go. Circles, ellipses, conics and control-point or closed splines through it, and an arc's centre, are refused; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_move",
  "id": "sketch.move3d",
  "label": "Move 3D Point",
  "panel": "",
  "params": "wire: drawn 3D curve or point id, index?: fit point, or control point of a control point spline (default 0) | point: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end, a fit point of a spline, a lone point; needs 3D Sketch on); to: [x,y,z] | by: [dx,dy,dz] (world); points joined to it move too, and the sketch's 3D constraints are solved with the moved point held where it was put (refused when they cannot hold it there, or when it is fixed). A `point` on the plane first turns the lines, arcs and fit-point splines through it (or the lone point) into drawn 3D curves through the same places (an arc into an exact 3D arc), which `curves` lists (`wire` and `index` say where the point is now); their constraints and dimensions go. Circles, ellipses, conics and control-point or closed splines through it, and an arc's centre, are refused; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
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
| 0.57.0 | metadata changed | input: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | unchanged |
| 0.43.0 | metadata changed | input: modified, output: modified |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
