{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "canvas.to_sketch",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/canvas.to_sketch.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/canvas.to_sketch.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/canvas.to_sketch.json)

## Input JSON Schema

Trace a canvas or decal image into a new sketch lying exactly on its plane: the drawing is told from the background, its outlines become lines and cubic splines, and its holes stay holes. Give \`at\` to trace one region of one colour instead (a click-to-pick). The picture is read at up to 512 pixels on a side, at most 40 megapixels.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` TracePoints `](#input-json-schema-type-tracepoints) \| ` null ` | No | A point on the canvas's plane, in mm, \[x, y\] (as \`canvas.calibrate\` takes them). Given, only the region of the picture around that point is traced: every pixel joined to it whose colour is within \`tolerance\` of the colour there, instead of the drawing told from the background. A list of points traces the regions of all of them together, as one sketch (touching regions make one outline). Refused when a point is off the image or the region is none of it or all of it. |  |
| ` canvas ` | ` number \| string \| null ` | No | The canvas, by id or name. Default: the last canvas in the design. |  |
| ` keep_small_contours ` | ` boolean \| null ` | No | Keep small contours when tracing explicit regions. Omitted or false keeps existing filtering. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The new sketch's name. Default: \`\<the canvas's name\> sketch\`. | default: ` null ` |
| ` regions ` | ` array \| null ` | No | Regions traced together with their own colour tolerances. Takes 1 to 64 regions. Cannot be combined with \`at\` or \`tolerance\`. | minItems: ` 1 `; maxItems: ` 64 ` |
| ` resolution ` | ` integer \| null ` | No | Longest working side in pixels, 1 to 40000000. Default: 512. A smaller source is never enlarged. Larger values preserve finer details but use more time and memory. | default: ` null `; minimum: ` 1 `; maximum: ` 40000000 `; format: ` "uint32" ` |
| ` tolerance ` | ` number \| null ` | No | With \`at\`: how far a pixel's colour may differ from the colour at \`at\` and still be part of the region, from 0 (the same colour only) to 100 (any colour). Default: 20. | default: ` null `; minimum: ` 0.0 `; maximum: ` 100.0 `; format: ` "double" ` |


### Structure: ` at `

- ` anyOf 1 ` — [` TracePoints `](#input-json-schema-type-tracepoints)
- ` anyOf 2 ` — ` null `

### Structure: ` regions `

- ` Array item ` — [` TraceRegion `](#input-json-schema-type-traceregion)

### Referenced types

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type TracePoints

[` Point2 `](#input-json-schema-type-point2) \| ` array ` of ([` Point2 `](#input-json-schema-type-point2))

\`at\` of \`canvas.to\_sketch\`: one point, or a list of points (1 to 64) whose regions are traced together.

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2): One point, \[x, y\].
- ` anyOf 2 ` — ` array ` of ([` Point2 `](#input-json-schema-type-point2)): Several points. minItems: ` 1 `; maxItems: ` 64 `
    - ` Array item ` — [` Point2 `](#input-json-schema-type-point2)

#### Input JSON Schema type TraceRegion

` object `

One connected colour region on the canvas plane.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) | Yes | Seed point on the canvas plane, in mm. |  |
| ` tolerance ` | ` number ` | Yes | Colour difference from the seed, from 0 to 100. | minimum: ` 0.0 `; maximum: ` 100.0 `; format: ` "double" ` |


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
    "TracePoints": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2",
          "description": "One point, [x, y]."
        },
        {
          "description": "Several points.",
          "items": {
            "$ref": "#/$defs/Point2"
          },
          "maxItems": 64,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "`at` of `canvas.to_sketch`: one point, or a list of points (1 to 64) whose regions are traced\ntogether."
    },
    "TraceRegion": {
      "additionalProperties": false,
      "description": "One connected colour region on the canvas plane.",
      "properties": {
        "at": {
          "$ref": "#/$defs/Point2",
          "description": "Seed point on the canvas plane, in mm."
        },
        "tolerance": {
          "description": "Colour difference from the seed, from 0 to 100.",
          "format": "double",
          "maximum": 100.0,
          "minimum": 0.0,
          "type": "number"
        }
      },
      "required": [
        "at",
        "tolerance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Trace a canvas or decal image into a new sketch lying exactly on its plane: the drawing is\ntold from the background, its outlines become lines and cubic splines, and its holes stay\nholes. Give `at` to trace one region of one colour instead (a click-to-pick). The picture is\nread at up to 512 pixels on a side, at most 40 megapixels.",
  "not": {
    "anyOf": [
      {
        "properties": {
          "at": {
            "not": {
              "type": "null"
            }
          }
        },
        "required": [
          "at"
        ]
      },
      {
        "properties": {
          "tolerance": {
            "not": {
              "type": "null"
            }
          }
        },
        "required": [
          "tolerance"
        ]
      }
    ],
    "properties": {
      "regions": {
        "not": {
          "type": "null"
        }
      }
    },
    "required": [
      "regions"
    ]
  },
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/TracePoints"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point on the canvas's plane, in mm, [x, y] (as `canvas.calibrate` takes them). Given, only\nthe region of the picture around that point is traced: every pixel joined to it whose colour\nis within `tolerance` of the colour there, instead of the drawing told from the background.\nA list of points traces the regions of all of them together, as one sketch (touching regions\nmake one outline). Refused when a point is off the image or the region is none of it or all of it."
    },
    "canvas": {
      "description": "The canvas, by id or name. Default: the last canvas in the design.",
      "type": [
        "number",
        "string",
        "null"
      ]
    },
    "keep_small_contours": {
      "default": null,
      "description": "Keep small contours when tracing explicit regions. Omitted or false keeps existing filtering.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The new sketch's name. Default: `<the canvas's name> sketch`.",
      "type": [
        "string",
        "null"
      ]
    },
    "regions": {
      "description": "Regions traced together with their own colour tolerances. Takes 1 to 64 regions.\nCannot be combined with `at` or `tolerance`.",
      "items": {
        "$ref": "#/$defs/TraceRegion"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "resolution": {
      "default": null,
      "description": "Longest working side in pixels, 1 to 40000000. Default: 512. A smaller source is\nnever enlarged. Larger values preserve finer details but use more time and memory.",
      "format": "uint32",
      "maximum": 40000000,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "tolerance": {
      "default": null,
      "description": "With `at`: how far a pixel's colour may differ from the colour at `at` and still be part of\nthe region, from 0 (the same colour only) to 100 (any colour). Default: 20.",
      "format": "double",
      "maximum": 100.0,
      "minimum": 0.0,
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "CanvasToSketchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.to\_sketch\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | The canvas that was traced, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` curves ` | ` integer ` | Yes | How many curves the sketch was given. | minimum: ` 0 `; format: ` "uint" ` |
| ` holes ` | ` integer ` | Yes | How many of them were holes. | minimum: ` 0 `; format: ` "uint" ` |
| ` info ` | [` SketchSolve `](#output-json-schema-type-sketchsolve) \| ` null ` | Yes | The sketch's solve: \`\{solved, dof\}\`; null when it was not solved again. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` outlines ` | ` integer ` | Yes | How many outlines the image held. | minimum: ` 0 `; format: ` "uint" ` |
| ` sketch ` | ` integer ` | Yes | The new sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` info `

- ` anyOf 1 ` — [` SketchSolve `](#output-json-schema-type-sketchsolve)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type SketchSolve

` object `

The sketch's solve after an edit.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | The degrees of freedom left, a sketch's drawn 3D curves' included (#10608). | minimum: ` 0 `; format: ` "uint" ` |
| ` solved ` | ` boolean ` | Yes | Whether the constraints solved, keeping the sketch's orientation. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` planar_dof ` | ` integer \| null ` | No | For a sketch with drawn 3D curves, or with infinite lines whose points slide along them: the planar sketch's own degrees of freedom, each such point's slide counted (#28843). | minimum: ` 0 `; format: ` "uint" ` |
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
          "description": "For a sketch with drawn 3D curves, or with infinite lines whose points slide along\nthem: the planar sketch's own degrees of freedom, each such point's slide counted (#28843).",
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
  "description": "What `canvas.to_sketch` returns.",
  "properties": {
    "canvas": {
      "description": "The canvas that was traced, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "curves": {
      "description": "How many curves the sketch was given.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "holes": {
      "description": "How many of them were holes.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
      "description": "The sketch's solve: `{solved, dof}`; null when it was not solved again."
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "outlines": {
      "description": "How many outlines the image held.",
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
      "description": "The new sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketch",
    "name",
    "canvas",
    "curves",
    "outlines",
    "holes",
    "info"
  ],
  "title": "CanvasTraced",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas?: id or name (default: the last canvas); name?: the new sketch's name. Traces the canvas image (dark drawing on a light background, or the reverse) into a new sketch on the canvas plane, lying exactly on the image: lines, splines and holes. at?: [x, y] a point on the canvas plane (mm), or a list of such points; given, only the region joined to each point whose colour is within tolerance of the colour there is traced, the regions of all the points together as one sketch; tolerance?: colour difference 0-100 (default 20), with at. regions?: [{at: [x, y], tolerance: 0-100}, ...] (1-64 regions) traces regions with independent tolerances; cannot be combined with at or tolerance. resolution?: longest working side in pixels, 1-40000000 (default 512); never enlarges the source image
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "canvas",
  "id": "canvas.to_sketch",
  "label": "Canvas to Sketch",
  "panel": "",
  "params": "canvas?: id or name (default: the last canvas); name?: the new sketch's name. Traces the canvas image (dark drawing on a light background, or the reverse) into a new sketch on the canvas plane, lying exactly on the image: lines, splines and holes. at?: [x, y] a point on the canvas plane (mm), or a list of such points; given, only the region joined to each point whose colour is within tolerance of the colour there is traced, the regions of all the points together as one sketch; tolerance?: colour difference 0-100 (default 20), with at. regions?: [{at: [x, y], tolerance: 0-100}, ...] (1-64 regions) traces regions with independent tolerances; cannot be combined with at or tolerance. resolution?: longest working side in pixels, 1-40000000 (default 512); never enlarges the source image",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/canvas.to_sketch.md) | metadata changed | input: modified |
| [0.56.0](../../0.56.0/commands/canvas.to_sketch.md) | metadata changed | input: modified |
| [0.54.1](../../0.54.1/commands/canvas.to_sketch.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.to_sketch.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/canvas.to_sketch.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/canvas.to_sketch.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/canvas.to_sketch.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.to_sketch.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/canvas.to_sketch.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/canvas.to_sketch.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/canvas.to_sketch.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
