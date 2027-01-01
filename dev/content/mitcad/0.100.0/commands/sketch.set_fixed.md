{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.set_fixed",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.set_fixed.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.set_fixed.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.set_fixed.json)

## Native command JSON Schema

Fixes points and curves where they are, or frees them. Its reference: model\_reference \{"command": "sketch.set\_fixed"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_fixed" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` fixed ` | ` boolean ` | No | Fixed | default: ` true ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_fixed",
    "entities": [
      "p1"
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
  "description": "Fixes points and curves where they are, or frees them. Its reference: model_reference {\"command\": \"sketch.set_fixed\"}.",
  "examples": [
    {
      "cmd": "sketch.set_fixed",
      "entities": [
        "p1"
      ],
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
    "cmd": {
      "const": "sketch.set_fixed"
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
    "entities": {
      "description": "The points and curves (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "fixed": {
      "default": true,
      "description": "Fixed",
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
    "entities"
  ],
  "title": "sketch.set_fixed",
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
| `sketch.set_fixed` | `entities` (points and curves), `fixed` (default true) | fixes them where they are, or frees them |

### Kinds of sketch constraints > Midpoints as constraint points

A constraint's point may be the midpoint of a line or an arc, written
`c<n>:mid` (`"c4:mid"`), without a point entity there:

- **Where.** Coincident's `point` and `entity`, Horizontal and Vertical of
  two points (`horizontal_points`, `vertical_points`: `a`, `b`) and
  Symmetry's `a` and `b` (as a point: the other one a point or a midpoint
  too) and its `axis` (a Symmetry about a center point). Among the
  dimensions, the distances between points and the distance from a line
  take it ("Sketch dimensions from midpoints" in
  [sketch-geometry.md](sketch-geometry.md)). Nothing else takes it: not
  Midpoint, Equal Spacing (whose `c4` anchor stays a line's midpoint or a
  circle's or arc's centre), Tangent's `at`, the other dimensions,
  `sketch.set_fixed`, `sketch.remove` or a selection; a plain entity id
  never reads as one.
