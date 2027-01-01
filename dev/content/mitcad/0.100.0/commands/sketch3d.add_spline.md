{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_spline",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_spline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_spline.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_spline.json)

## Native command JSON Schema

A spline through its points, or with degree by its control points. Result: made, spline\_points. Its reference: model\_reference \{"command": "sketch3d.add\_spline"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_spline" ` | Yes |  |  |
| ` points ` | ` array ` of (` string ` \| ` array ` of (` number \| string `)) | Yes | Its points in order | minItems: ` 2 ` |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` closed ` | ` boolean ` | No | Fit points only: periodic through the first point | default: ` false ` |
| ` construction ` | ` boolean ` | No | A construction spline | default: ` false ` |
| ` degree ` | ` integer ` | No | A B-spline by these control points; left out: a cubic through them | minimum: ` 1 ` |
| ` ends ` | ` array ` of (` string `) | No | An open fit-point spline's end conditions \[start, end\] | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` ends `

- ` Array item ` — ` string `: enum: ` ["natural", "free"] `

### Structure: ` points `

- ` Array item ` — ` string ` \| ` array ` of (` number \| string `): A point: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\})
    - ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
    - ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.add_spline",
    "points": [
      [
        0,
        0,
        0
      ],
      [
        10,
        5,
        2
      ],
      [
        20,
        0,
        "h"
      ]
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A spline through its points, or with degree by its control points. Result: made, spline_points. Its reference: model_reference {\"command\": \"sketch3d.add_spline\"}.",
  "examples": [
    {
      "cmd": "sketch3d.add_spline",
      "points": [
        [
          0,
          0,
          0
        ],
        [
          10,
          5,
          2
        ],
        [
          20,
          0,
          "h"
        ]
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "closed": {
      "default": false,
      "description": "Fit points only: periodic through the first point",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch3d.add_spline"
    },
    "construction": {
      "default": false,
      "description": "A construction spline",
      "type": "boolean"
    },
    "degree": {
      "description": "A B-spline by these control points; left out: a cubic through them",
      "minimum": 1,
      "type": "integer"
    },
    "ends": {
      "description": "An open fit-point spline's end conditions [start, end]",
      "items": {
        "enum": [
          "natural",
          "free"
        ],
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "points": {
      "description": "Its points in order",
      "items": {
        "description": "A point: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
        "oneOf": [
          {
            "pattern": "^p[0-9]+$",
            "type": "string"
          },
          {
            "items": {
              "type": [
                "number",
                "string"
              ]
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          }
        ]
      },
      "minItems": 2,
      "type": "array"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "points"
  ],
  "title": "sketch3d.add_spline",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

3D sketch commands > Drawing in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_spline` | `points` (point inputs), `degree` (left out: a cubic through the points, chord-length parameters; given: a B-spline by these control points, clamped uniform knots, weights 1), `closed` (fit points only: periodic through the first point), `ends` ([start, end] of an open fit-point spline: `natural`, the default, or `free`), `construction` | `made` the spline, `spline_points` its points in order; a fit-point spline's hidden control points are the solver's, not addressable; `Add Spline` |

#### 3D sketch commands > Drawing in a 3D sketch > Coordinates written as expressions

A 3D sketch's drawing commands take coordinates written as expressions as
the planar ones do ([core.md](core.md), "Point coordinates as
expressions"): a new point's `[x, y, z]`
coordinate is a number (millimetres in the sketch's frame) or a text, an
expression of the document's parameters read as a dimension's value is
(`["w", 0, "h / 2"]`). The fields: `sketch3d.add_point`'s `at`, and the
point inputs of `sketch3d.add_line`, `sketch3d.add_arc` (`start`, `end`, a
centre arc's `center`), `sketch3d.add_circle`, `sketch3d.add_spline`,
`sketch3d.add_ellipse`, `sketch3d.add_rectangle` and
`sketch3d.add_polygon`.
