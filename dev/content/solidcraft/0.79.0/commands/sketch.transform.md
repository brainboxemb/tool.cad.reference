{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.transform",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.transform.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.transform.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.transform.json)

## Input JSON Schema

Scale, turn and move sketch curves and points in one step: the selection is scaled about \`center\`, then turned about it, then moved by \`translate\`. Circles and arcs scale their radii, an ellipse takes its axis lines along, and a fixed or projected point cannot move. The constraints tied to the sketch axes turn with the geometry, and the driving lengths wholly inside the selection scale with it. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` entities ` | [` StringList `](#input-json-schema-type-stringlist) | Yes | The curves and points to transform, by id (one id is taken as a list of one). |  |
| ` angle ` | ` number ` | No | The turn, in degrees (a number). Default: 0. | exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 ` |
| ` center ` | [` SketchPointOrId `](#input-json-schema-type-sketchpointorid) | No | What the scale and the turn keep in place: a point \[x, y\] in mm or a point's id. Default: the sketch origin. |  |
| ` factor ` | ` number ` | No | The factor, a number above 1e-9 and below 1e6. Default: 1, which leaves every size as it is. | exclusiveMinimum: ` 1e-09 `; exclusiveMaximum: ` 1000000.0 ` |
| ` scale_x ` | ` number ` | No | The width factor, along the sketch's X axis, a number above 1e-9 and below 1e6. Default: \`factor\`. With \`scale\_x\` and \`scale\_y\` apart, a circle becomes an ellipse, an ellipse stays one and an arc becomes the exact rational spline the stretch makes of it (the relations naming them as curves, and any other the stretch breaks, are let go); texts, groups and driving dimensions inside the selection are refused and nothing changes. | exclusiveMinimum: ` 1e-09 `; exclusiveMaximum: ` 1000000.0 ` |
| ` scale_y ` | ` number ` | No | The height factor, along the sketch's Y axis, as \`scale\_x\`. Default: \`factor\`. | exclusiveMinimum: ` 1e-09 `; exclusiveMaximum: ` 1000000.0 ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No | The sketch (default: the one being edited). |  |
| ` translate ` | [` Move2 `](#input-json-schema-type-move2) | No | The move, \`\[dx, dy\]\` in mm, applied after the scale and the turn. Default: none. |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Move2

` array ` of (` number `) \| ` object `

A move in the sketch, in mm, how far along its X and Y: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SketchPointOrId

[` Point2 `](#input-json-schema-type-point2) \| ` string `

A point of the sketch: \[x, y\] or \{"x", "y"\} in mm, or the id of an existing point.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Move2": {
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
      "description": "A move in the sketch, in mm, how far along its X and Y: [x, y] or {\"x\", \"y\"}."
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
    "SketchPointOrId": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "string"
        }
      ],
      "description": "A point of the sketch: [x, y] or {\"x\", \"y\"} in mm, or the id of an existing point."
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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Scale, turn and move sketch curves and points in one step: the selection is scaled about\n`center`, then turned about it, then moved by `translate`. Circles and arcs scale their radii,\nan ellipse takes its axis lines along, and a fixed or projected point cannot move. The\nconstraints tied to the sketch axes turn with the geometry, and the driving lengths wholly\ninside the selection scale with it. One undo step.",
  "properties": {
    "angle": {
      "description": "The turn, in degrees (a number). Default: 0.",
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    "center": {
      "$ref": "#/$defs/SketchPointOrId",
      "description": "What the scale and the turn keep in place: a point [x, y] in mm or a point's id.\nDefault: the sketch origin."
    },
    "entities": {
      "$ref": "#/$defs/StringList",
      "description": "The curves and points to transform, by id (one id is taken as a list of one)."
    },
    "factor": {
      "description": "The factor, a number above 1e-9 and below 1e6. Default: 1, which leaves every size as it is.",
      "exclusiveMaximum": 1000000.0,
      "exclusiveMinimum": 1e-09,
      "type": "number"
    },
    "scale_x": {
      "description": "The width factor, along the sketch's X axis, a number above 1e-9 and below 1e6. Default:\n`factor`. With `scale_x` and `scale_y` apart, a circle becomes an ellipse, an ellipse stays\none and an arc becomes the exact rational spline the stretch makes of it (the relations\nnaming them as curves, and any other the stretch breaks, are let go); texts, groups and\ndriving dimensions inside the selection are refused and nothing changes.",
      "exclusiveMaximum": 1000000.0,
      "exclusiveMinimum": 1e-09,
      "type": "number"
    },
    "scale_y": {
      "description": "The height factor, along the sketch's Y axis, as `scale_x`. Default: `factor`.",
      "exclusiveMaximum": 1000000.0,
      "exclusiveMinimum": 1e-09,
      "type": "number"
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
    "translate": {
      "$ref": "#/$defs/Move2",
      "description": "The move, `[dx, dy]` in mm, applied after the scale and the turn. Default: none."
    }
  },
  "required": [
    "entities"
  ],
  "title": "TransformParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.transform\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The curves that moved, by id (an ellipse's axes come with it). |  |
| ` released ` | ` array<any> ` | Yes | The constraints tying the transformed geometry to what stays that the transform let go, as \`\{id, kind\}\`. |  |
| ` sketch ` | ` not specified ` | Yes | The sketch's solve: \`\{solved, dof\}\`. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | Names the picked pattern copies that stayed where their pattern puts them while the rest moved, and how to move them. Left out when none stayed. |  |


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

### Structure: ` released `

- ` Array item ` — ` any `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.transform` returns.",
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
      "description": "The curves that moved, by id (an ellipse's axes come with it).",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "released": {
      "description": "The constraints tying the transformed geometry to what stays that the transform let go,\nas `{id, kind}`.",
      "items": true,
      "type": "array"
    },
    "sketch": {
      "description": "The sketch's solve: `{solved, dof}`."
    },
    "warning": {
      "description": "Names the picked pattern copies that stayed where their pattern puts them while the rest\nmoved, and how to move them. Left out when none stayed.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "curves",
    "released",
    "sketch"
  ],
  "title": "TransformResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
entities: [curve/point ids], factor?: number (scale), scale_x?, scale_y?: width and height factors apart, along the sketch's axes (default factor; a circle becomes an ellipse and an arc an exact rational spline; refused with texts, groups or driving dimensions in the selection), angle?: degrees (turn), center?: [x,y] or point ref (what scales and turns stay put; default [0,0]), translate?: [dx,dy] (applied last); scales, turns and moves in one step; a free point held only to the picked geometry (a rounded rectangle's centre) goes with it; returns `released`: the constraints tying the picked geometry to what stays that the change let go, as {id, kind}; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap ("mid:<line>", "on:<curve>:x,y", "x:<a>+<b>:x,y", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_move",
  "id": "sketch.transform",
  "label": "Transform",
  "panel": "MODIFY",
  "params": "entities: [curve/point ids], factor?: number (scale), scale_x?, scale_y?: width and height factors apart, along the sketch's axes (default factor; a circle becomes an ellipse and an arc an exact rational spline; refused with texts, groups or driving dimensions in the selection), angle?: degrees (turn), center?: [x,y] or point ref (what scales and turns stay put; default [0,0]), translate?: [dx,dy] (applied last); scales, turns and moves in one step; a free point held only to the picked geometry (a rounded rectangle's centre) goes with it; returns `released`: the constraints tying the picked geometry to what stays that the change let go, as {id, kind}; sketch?: id or name (the sketch to work in; with it the command works with no sketch open; default: the sketch being edited). A snap (\"mid:<line>\", \"on:<curve>:x,y\", \"x:<a>+<b>:x,y\", a model vertex or edge) is taken only in the sketch being edited, so give [x,y] in another sketch. While a drawing's sheet sketch is edited, `sketch` may only be that sketch's exact id. `enabled` in engine.commands describes the window's state: it is false while no sketch is open, and a call that names `sketch` still works",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Transform",
      "tab": "Sketch"
    }
  ],
  "shortcut": "G",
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
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | input: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
