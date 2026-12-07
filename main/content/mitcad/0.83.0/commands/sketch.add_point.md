{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "sketch.add_point",
  "type": "reference",
  "url": "/mitcad/0.83.0/commands/sketch.add_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.83.0/commands/sketch.add_point.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.83.0/schemas/sketch.add_point.json)

## Native command JSON Schema

A new point. Its reference: model\_reference \{"command": "sketch.add\_point"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number \| string `) | Yes | Where: \[x, y\]; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.add_point" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` fixed ` | ` boolean ` | No | Fixed where it is | default: ` false ` |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      "w/2",
      5
    ],
    "cmd": "sketch.add_point",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A new point. Its reference: model_reference {\"command\": \"sketch.add_point\"}.",
  "examples": [
    {
      "at": [
        "w/2",
        5
      ],
      "cmd": "sketch.add_point",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where: [x, y]; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "items": {
        "type": [
          "number",
          "string"
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.add_point"
    },
    "fixed": {
      "default": false,
      "description": "Fixed where it is",
      "type": "boolean"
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
    "at"
  ],
  "title": "sketch.add_point",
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
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, mitcad#1897), `fixed` | |

### Commands > Undo, revisions and the saved state

- One user action is often several commands (a rectangle snapped to the
  origin is `sketch.add_point`, `sketch.rectangle` and a `coincident`
  constraint; a drag a `sketch.drag` per mouse move). The caller reads
  `undo_depth` (`document` query) before the action, runs its commands
  and merges them, or undoes back to that depth to take the action back.

## Signed point dimensions

follows the parameter `angle` through all four quadrants: a value that
changes sign moves `p3` to the other side of `p1`, where an unsigned
dimension would refuse it. To dimension a point from the sketch origin,
use a fixed point at [0, 0] (`sketch.add_point` with `"fixed": true`) as
`a`.

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.
