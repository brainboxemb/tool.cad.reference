{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.spline",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.spline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.spline.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.spline.json)

## Native command JSON Schema

A spline through its points, or with degree by its control points. Its reference: model\_reference \{"command": "sketch.spline"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.spline" ` | Yes |  |  |
| ` points ` | ` array ` of (` string ` \| ` array ` of (` number \| string `)) | Yes | Its points in order | minItems: ` 2 ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` closed ` | ` boolean ` | No | Fit points only: closed and smooth through the first point | default: ` false ` |
| ` construction ` | ` boolean ` | No | A construction spline | default: ` false ` |
| ` degree ` | ` integer ` | No | A B-spline by these control points; left out: a cubic through them | minimum: ` 1 ` |
| ` tangents ` | ` array ` of (` array ` of (` number `) \| ` null `) | No | Fit points only: each point's own tangent \[dx, dy\] (dC/ds in the chord length, 1 about the speed of an automatic one), or null for an automatic one |  |


### Structure: ` points `

- ` Array item ` — ` string ` \| ` array ` of (` number \| string `): A point: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\})
    - ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
    - ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number \| string `

### Structure: ` tangents `

- ` Array item ` — ` array ` of (` number `) \| ` null `
    - ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `
    - ` anyOf 2 ` — ` null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.spline",
    "points": [
      [
        0,
        0
      ],
      [
        10,
        5
      ],
      [
        "w",
        0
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
  "description": "A spline through its points, or with degree by its control points. Its reference: model_reference {\"command\": \"sketch.spline\"}.",
  "examples": [
    {
      "cmd": "sketch.spline",
      "points": [
        [
          0,
          0
        ],
        [
          10,
          5
        ],
        [
          "w",
          0
        ]
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "closed": {
      "default": false,
      "description": "Fit points only: closed and smooth through the first point",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.spline"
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
    "points": {
      "description": "Its points in order",
      "items": {
        "description": "A point: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        ]
      },
      "minItems": 2,
      "type": "array"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "tangents": {
      "description": "Fit points only: each point's own tangent [dx, dy] (dC/ds in the chord length, 1 about the speed of an automatic one), or null for an automatic one",
      "items": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          {
            "type": "null"
          }
        ]
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "points"
  ],
  "title": "sketch.spline",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional), `tangents` (optional), `construction` | without `degree` a cubic through the points (a `fitted_spline`); with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth (C2) through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)); the result's `inputs` has `points` and, for an open spline, `start` and `end`: the points at the curve's own two ends (its first and last fit or control point), for a closed spline neither |

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.

### Sketch commands > Tangent handles of fit point splines

- `sketch.spline` takes `tangents` (fit points only): one entry per
  point, `[dx, dy]` or `null` for an automatic one (Fit Point Spline
  sends the drags made while placing points).
