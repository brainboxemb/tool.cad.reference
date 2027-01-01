{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_point",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_point.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_point.json)

## Native command JSON Schema

A new point. Its reference: model\_reference \{"command": "sketch.add\_point"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number \| string `) | Yes | Where: \[x, y\]; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.add_point" ` | Yes |  |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` fixed ` | ` boolean ` | No | Fixed where it is | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` at `

- ` Array item ` — ` number \| string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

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
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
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
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "fixed": {
      "default": false,
      "description": "Fixed where it is",
      "type": "boolean"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "at"
  ],
  "title": "sketch.add_point",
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
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, see [Point coordinates as expressions](core.md#point-coordinates-as-expressions)), `fixed` (default false) | |

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.

### Commands > Undo, revisions and the saved state

**Merging steps.** One user action is often several commands (a rectangle
snapped to the origin is `sketch.add_point`, `sketch.rectangle` and a
`coincident` constraint; a drag a `sketch.drag` per mouse move). The
caller reads `undo_depth` (`document` query) before the action, runs its
commands and merges them with `merge_undo`, or undoes back to that depth
to take the action back. The library files the merged steps wrote go
with the merged step. MCP's live server makes each `model_command` call
one undo step by itself. Features that several of the merged steps deleted
(the selected features deleted together, a command each) went together:
the own parameter of one that a step left as a user parameter only because
a feature deleted by a later step used it goes at the merge, and the state
gets a new revision then.

### Kinds of sketch dimensions > Signed point dimensions

follows the parameter `angle` through all four quadrants, its x with the
sign of `cos(angle)`, its y with the sign of `sin(angle)` (drawn there
first, at a small `angle`). To dimension a point from the sketch origin,
use a fixed point at [0, 0] (`sketch.add_point` with `"fixed": true`) as
`a`.
