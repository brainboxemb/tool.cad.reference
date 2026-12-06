{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch.polygon",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch.polygon.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch.polygon.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch.polygon.json)

## Native command JSON Schema

A regular polygon of joined lines on a construction circle. Its reference: model\_reference \{"command": "sketch.polygon"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its centre: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` cmd ` | ` "sketch.polygon" ` | Yes |  |  |
| ` sides ` | ` integer ` | Yes | Its number of sides | minimum: ` 3 `; maximum: ` 256 ` |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` vertex ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its first corner (inscribed), or a side's middle (circumscribed: a position of numbers): an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` construction ` | ` boolean ` | No | Construction lines | default: ` false ` |
| ` inscribed ` | ` boolean ` | No | Inscribed (vertex is a corner) or circumscribed | default: ` true ` |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` vertex `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      0,
      0
    ],
    "cmd": "sketch.polygon",
    "sides": 6,
    "sketch": "F1",
    "vertex": [
      10,
      0
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A regular polygon of joined lines on a construction circle. Its reference: model_reference {\"command\": \"sketch.polygon\"}.",
  "examples": [
    {
      "center": [
        0,
        0
      ],
      "cmd": "sketch.polygon",
      "sides": 6,
      "sketch": "F1",
      "vertex": [
        10,
        0
      ]
    }
  ],
  "properties": {
    "center": {
      "description": "Its centre: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
      "const": "sketch.polygon"
    },
    "construction": {
      "default": false,
      "description": "Construction lines",
      "type": "boolean"
    },
    "inscribed": {
      "default": true,
      "description": "Inscribed (vertex is a corner) or circumscribed",
      "type": "boolean"
    },
    "sides": {
      "description": "Its number of sides",
      "maximum": 256,
      "minimum": 3,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "vertex": {
      "description": "Its first corner (inscribed), or a side's middle (circumscribed: a position of numbers): an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    }
  },
  "required": [
    "cmd",
    "sketch",
    "center",
    "vertex",
    "sides"
  ],
  "title": "sketch.polygon",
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
| `sketch.polygon` | `center`, `vertex` (point inputs, mitcad#1269: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size; mitcad#303): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). Polygons stored earlier keep their constraints |

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.
