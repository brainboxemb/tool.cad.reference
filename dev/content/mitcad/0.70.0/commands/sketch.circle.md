{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "sketch.circle",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/sketch.circle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/sketch.circle.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/sketch.circle.json)

## Native command JSON Schema

A circle. Its reference: model\_reference \{"command": "sketch.circle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.circle" ` | Yes |  |  |
| ` mode ` | ` string ` | Yes | center (center, radius), two\_point (a, b: a diameter), three\_point (a, b, c), two\_tangent (lines \[2\], radius, near), three\_tangent (lines \[3\]) | enum: ` ["center", "two_point", "three_point", "two_tangent", "three_tangent"] ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` a ` | ` string ` \| ` array ` of (` number \| string `) | No | A point it passes; an existing point is held on it: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` b ` | ` string ` \| ` array ` of (` number \| string `) | No | A point it passes: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` c ` | ` string ` \| ` array ` of (` number \| string `) | No | A point it passes: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | center: the centre: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` construction ` | ` boolean ` | No | A construction circle | default: ` false ` |
| ` lines ` | ` array ` of (` string `) | No | The lines it touches (c\<n\>) |  |
| ` near ` | ` array ` of (` number `) | No | two\_tangent: which of the solutions: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` radius ` | ` number ` | No | The radius, mm (a number: dimension it afterwards) |  |


### Structure: ` a `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` b `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` c `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` lines `

- ` Array item ` — ` string `

### Structure: ` near `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      "w/2",
      0
    ],
    "cmd": "sketch.circle",
    "mode": "center",
    "radius": 5,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A circle. Its reference: model_reference {\"command\": \"sketch.circle\"}.",
  "examples": [
    {
      "center": [
        "w/2",
        0
      ],
      "cmd": "sketch.circle",
      "mode": "center",
      "radius": 5,
      "sketch": "F1"
    }
  ],
  "properties": {
    "a": {
      "description": "A point it passes; an existing point is held on it: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "b": {
      "description": "A point it passes: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "c": {
      "description": "A point it passes: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "center": {
      "description": "center: the centre: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "cmd": {
      "const": "sketch.circle"
    },
    "construction": {
      "default": false,
      "description": "A construction circle",
      "type": "boolean"
    },
    "lines": {
      "description": "The lines it touches (c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "mode": {
      "description": "center (center, radius), two_point (a, b: a diameter), three_point (a, b, c), two_tangent (lines [2], radius, near), three_tangent (lines [3])",
      "enum": [
        "center",
        "two_point",
        "three_point",
        "two_tangent",
        "three_tangent"
      ],
      "type": "string"
    },
    "near": {
      "description": "two_tangent: which of the solutions: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "radius": {
      "description": "The radius, mm (a number: dimension it afterwards)",
      "type": "number"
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
    "mode"
  ],
  "title": "sketch.circle",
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
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` (mitcad#1269) | tangent constraints for the tangent modes |

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.
