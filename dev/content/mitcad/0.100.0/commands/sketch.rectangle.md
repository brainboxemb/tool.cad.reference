{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.rectangle",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.rectangle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.rectangle.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.rectangle.json)

## Native command JSON Schema

Four joined lines, counter-clockwise; with radius four arcs too. Result: made (the lines, then the arcs). Its reference: model\_reference \{"command": "sketch.rectangle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.rectangle" ` | Yes |  |  |
| ` mode ` | ` string ` | Yes | two\_point (a, b: opposite corners), three\_point (side a-b, c on the opposite side) or center (center, corner) | enum: ` ["two_point", "three_point", "center"] ` |
| ` a ` | ` string ` \| ` array ` of (` number \| string `) | No | A corner: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` b ` | ` string ` \| ` array ` of (` number \| string `) | No | A corner: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` c ` | ` array ` of (` number `) | No | three\_point: a place on the opposite side: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | center: the center: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` construction ` | ` boolean ` | No | Construction lines | default: ` false ` |
| ` corner ` | ` string ` \| ` array ` of (` number \| string `) | No | center: a corner: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` radius ` | ` number \| string ` | No | Rounded corners of this radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` a `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` b `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` c `

- ` Array item ` — ` number `

### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` corner `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": [
      0,
      0
    ],
    "b": [
      "w",
      "h"
    ],
    "cmd": "sketch.rectangle",
    "mode": "two_point",
    "sketch": "F1"
  },
  {
    "center": "p1",
    "cmd": "sketch.rectangle",
    "corner": [
      20,
      10
    ],
    "mode": "center",
    "radius": 2,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Four joined lines, counter-clockwise; with radius four arcs too. Result: made (the lines, then the arcs). Its reference: model_reference {\"command\": \"sketch.rectangle\"}.",
  "examples": [
    {
      "a": [
        0,
        0
      ],
      "b": [
        "w",
        "h"
      ],
      "cmd": "sketch.rectangle",
      "mode": "two_point",
      "sketch": "F1"
    },
    {
      "center": "p1",
      "cmd": "sketch.rectangle",
      "corner": [
        20,
        10
      ],
      "mode": "center",
      "radius": 2,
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
    "a": {
      "description": "A corner: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
      "description": "A corner: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
      "description": "three_point: a place on the opposite side: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "center": {
      "description": "center: the center: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
      "const": "sketch.rectangle"
    },
    "construction": {
      "default": false,
      "description": "Construction lines",
      "type": "boolean"
    },
    "corner": {
      "description": "center: a corner: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "mode": {
      "description": "two_point (a, b: opposite corners), three_point (side a-b, c on the opposite side) or center (center, corner)",
      "enum": [
        "two_point",
        "three_point",
        "center"
      ],
      "type": "string"
    },
    "radius": {
      "description": "Rounded corners of this radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "mode"
  ],
  "title": "sketch.rectangle",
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
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |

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

#### Sketch commands > Sketch Fillet > Rounded rectangles and fillets of several corners

`sketch.rectangle` with `radius` (a value: a number or an expression)
makes the rectangle of its `mode` and rounds its four corners: four
tangent arcs (`made`: the four lines, then the four arcs), the first with
a radius dimension (comment `fillet radius`) and the other three Equal to
it, so the one parameter drives all four. A radius of half the shorter
side or more is refused (`the corner radius 10 mm must be less than half
the shorter side (10 mm)`), and nothing is added.

```json
{"cmd": "sketch.rectangle", "sketch": "F1", "mode": "two_point",
 "a": [0, 0], "b": [40, 20], "radius": 5}
{"cmd": "sketch.fillet", "sketch": "F1", "curves": ["c1", "c2", "c3", "c4"], "radius": 5}
{"cmd": "sketch.fillet", "sketch": "F1", "points": ["p5", "p7"], "radius": "r1"}
```

The application's 2-Point and Center Rounded Rectangle and Sketch
Fillet's Curves or Corners send these (`app/COMMANDS.md`).
