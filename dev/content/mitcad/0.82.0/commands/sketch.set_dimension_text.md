{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch.set_dimension_text",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch.set_dimension_text.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch.set_dimension_text.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch.set_dimension_text.json)

## Native command JSON Schema

Where a dimension's value is shown. Its reference: model\_reference \{"command": "sketch.set\_dimension\_text"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_dimension_text" ` | Yes |  |  |
| ` dimension ` | ` string ` | Yes | The dimension (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` text ` | ` array ` of (` number `) | Yes | Where: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` text `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_dimension_text",
    "dimension": "k3",
    "sketch": "F1",
    "text": [
      10,
      12
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Where a dimension's value is shown. Its reference: model_reference {\"command\": \"sketch.set_dimension_text\"}.",
  "examples": [
    {
      "cmd": "sketch.set_dimension_text",
      "dimension": "k3",
      "sketch": "F1",
      "text": [
        10,
        12
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_dimension_text"
    },
    "dimension": {
      "description": "The dimension (k<n>)",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "text": {
      "description": "Where: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "dimension",
    "text"
  ],
  "title": "sketch.set_dimension_text",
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
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] | where the value is shown; undo step `Move Dimension in Sketch1` |

### Sketch commands > Placed dimension values follow translated geometry

A dimension's placed value (`text`, set by `sketch.add_dimension` or
`sketch.set_dimension_text`) moves with its geometry in every
`sketch.drag` and `sketch.move` (mitcad#2580, GitHub mitcad/Mitcad#739):

- When every point of the geometry a dimension measures (a point
  itself, a curve's ends, centre and control points; an equal spacing's
  dimension, its constraint's) moves by the same offset, within 1e-5 mm,
  the value moves by that offset. It is the offset the solve made, not
  the one asked for: a move the constraints hold back carries the value
  as far as the geometry went, a blocked one leaves it in place.

- A dimension to geometry that stays (a fixed point, projected
  geometry, a point outside the moved set), or whose geometry changes
  shape (one end of a line dragged), keeps its value where it is; it
  goes on measuring and spanning its own references.

- A drag in many steps carries the value by each step's offset. The
  value is part of the sketch, so the same undo step takes back the
  geometry and the value, and a saved sketch keeps where it is.

- A rotation (`sketch.move` with `rotate`, mitcad#2586) turns placed
  values too: when the geometry a dimension measures turns and moves as
  one rigid motion (its points keep their places among themselves within
  1e-5 mm), the value goes with that motion, about the same centre by the
  same angle, so it keeps its place beside the geometry, also a value
  dragged by hand. As with an offset, the motion is the one the solve
  made. A dimension of a single point (a circle's diameter or radius)
  turns its value by the rotation when its point is among the moved ones
  and went where the rotation puts it, also when the circle turns about
  its own centre; held elsewhere, the value moves by the point's offset.
  A dimension to geometry that stays, or whose geometry changes shape,
  keeps its value where it is, as for an offset. `copy` leaves the
  original geometry and its values as they are; the copies get no
  dimensions.

- Other drags and moves only translate placed values: a drag that
  happens to turn a line about one of its ends leaves its value in
  place.

- A linear diameter to a point (a circle's centre; mitcad#2999, GitHub
  mitcad/Mitcad#1002) follows the span it draws its arrows on instead
  of its points: the point and its mirror image across the axis. When
  that span moves by one offset (or, in a rotation, as one rigid
  motion), the value goes with it, also when the axis and the point
  moved by different offsets: a circle slid along its centre line, a
  centre line pulled aslant while the dimension holds the circle's
  centre at its distance. A centre line slid along itself leaves the
  span, and so the value, in place. A linear diameter to a parallel
  line goes by its points as above.
