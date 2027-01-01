{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_from_sketch",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_from_sketch.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_from_sketch.json)

2D drafting \> Sketch interop \> \`drafting\_from\_sketch\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_from_sketch.json)

## Native command JSON Schema

Copies a 2D sketch's curves into a drawing's model space, or with sheet into that sheet's paper space, as one undo step: lines, circles, arcs, ellipses and splines as the drafting entities of their shape, lone points as points, texts as their glyph outlines; construction curves and points and center lines on the layer construction, marked with MitCad's extended data MITCAD\_SKETCH (construction or centerline), the rest on layer 0; scaled into the drawing's unit; nothing constrained. Result: drawing, handles (in draw order), left\_out (curves no drafting entity holds). Its reference: model\_reference \{"command": "drafting\_from\_sketch"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_from_sketch" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` sketch ` | ` string ` | Yes | The 2D sketch's feature id (F1) |  |
| ` at ` | ` array ` of (` number `) | No | Where the base point goes, in the space's unit (the first item's first point, or the sketch's origin for the whole sketch); left out, at the base point itself | minItems: ` 2 `; maxItems: ` 2 ` |
| ` items ` | ` array ` of (` string `) | No | Its points, curves and texts to copy (p3, c4, t5), as sketch\_fragment takes them; left out, every curve, point and text but the axes and the origin |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the drawing's model space | minimum: ` 0 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` items `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_from_sketch",
    "drawing": "D1",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies a 2D sketch's curves into a drawing's model space, or with sheet into that sheet's paper space, as one undo step: lines, circles, arcs, ellipses and splines as the drafting entities of their shape, lone points as points, texts as their glyph outlines; construction curves and points and center lines on the layer construction, marked with MitCad's extended data MITCAD_SKETCH (construction or centerline), the rest on layer 0; scaled into the drawing's unit; nothing constrained. Result: drawing, handles (in draw order), left_out (curves no drafting entity holds). Its reference: model_reference {\"command\": \"drafting_from_sketch\"}.",
  "examples": [
    {
      "cmd": "drafting_from_sketch",
      "drawing": "D1",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the base point goes, in the space's unit (the first item's first point, or the sketch's origin for the whole sketch); left out, at the base point itself",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "drafting_from_sketch"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "items": {
      "description": "Its points, curves and texts to copy (p3, c4, t5), as sketch_fragment takes them; left out, every curve, point and text but the axes and the origin",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the drawing's model space",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The 2D sketch's feature id (F1)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sketch"
  ],
  "title": "drafting_from_sketch",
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

#### `drafting_from_sketch`

A sketch's curves, points and texts into a drawing's space.

```json
{"cmd": "drafting_from_sketch", "drawing": "D1", "sketch": "F1"}
```

```json
{"cmd": "drafting_from_sketch", "drawing": "D1", "sheet": 0, "sketch": "F1",
 "items": ["c4", "c7", "t2"], "at": [100, 50]}
```

- `drawing`, `sheet` (optional): the space, as `drafting_paste` takes it.
- `sketch`: a 2D sketch; a 3D sketch is refused in words.
- `items` (optional): its points, curves and texts as `sketch_fragment`
  takes them, the base point the first one's first point. Left out:
  every curve, point and text but the axes and the origin, the base point
  the sketch's origin.
- `at` (optional): where the base point goes; at the base point itself
  when left out, so a whole sketch keeps its coordinates.
- One undo step, `Copy Sketch1 into the model space of Drawing1`.
  Answer: `drawing`, `handles` (the new entities in draw order) and
  `left_out` (curves no entity holds, as a spline whose knots do not fit).
