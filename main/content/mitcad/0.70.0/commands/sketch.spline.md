{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.spline",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.spline.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.spline.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.spline.json)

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


### Structure: ` points `

- ` Array item ` — ` string ` \| ` array ` of (` number \| string `): A point: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\})
    - ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
    - ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number \| string `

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional, mitcad#783), `construction` | without `degree` a cubic through the points; with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth through it |

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.
