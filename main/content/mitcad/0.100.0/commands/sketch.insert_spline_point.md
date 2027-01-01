{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.insert_spline_point",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.insert_spline_point.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.insert_spline_point.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.insert_spline_point.json)

## Native command JSON Schema

A point on a spline where it is nearest a place. Result: made (the point). Its reference: model\_reference \{"command": "sketch.insert\_spline\_point"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Near where: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.insert_spline_point" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The spline (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      5,
      2
    ],
    "cmd": "sketch.insert_spline_point",
    "curve": "c3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A point on a spline where it is nearest a place. Result: made (the point). Its reference: model_reference {\"command\": \"sketch.insert_spline_point\"}.",
  "examples": [
    {
      "at": [
        5,
        2
      ],
      "cmd": "sketch.insert_spline_point",
      "curve": "c3",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "Near where: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.insert_spline_point"
    },
    "curve": {
      "description": "The spline (c<n>)",
      "type": "string"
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
    "curve",
    "at"
  ],
  "title": "sketch.insert_spline_point",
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
| `sketch.insert_spline_point` | `curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or near the curve) | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; one undo step `Insert Spline Point in <sketch>`; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) |

### Sketch commands > Insert Point on a spline

`sketch.insert_spline_point` (`sketch/spline_points.rs`): `sketch`,
`curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or
near the curve). One undo step, `Insert Spline Point in <sketch>`;
result `made`: the new point.

### Sketch commands > Remove Point on a spline

`sketch.remove_spline_point` (`sketch/spline_points.rs`), the pair of
`sketch.insert_spline_point`: `sketch`, `curve` (a `spline` or a
`fitted_spline`), `point` (one of the points it lists). One undo step,
`Remove Spline Point in <sketch>`; the result's `removed` lists the
point and the constraints and dimensions that went with it. The spline
keeps its id. `sketch.remove` of the point is another edit: it deletes
every curve that uses the point, the spline too.

- **Spline by control points:** the point leaves `control`, and one
  interior knot goes with it, the rest of the knots kept; `weights`
  follow, and `knots` and `weights` are written out in full. The knot is
  one of those the point's Greville abscissa averages (the knots whose
  removal changes that point): one whose removal leaves the curve as it
  is wins, else the one nearest the Greville abscissa. The control points
  that knot's removal changes (up to `degree - 1` beside the removed
  one) move, worked out from both sides (The NURBS Book, A5.8 with one
  removal): the curve changes only within that knot's spans. They keep
  their ids. So a point inserted with `sketch.insert_spline_point` and
  removed again gives back the curve it had, within 1e-6 mm, its control
  points where they were. The end point of a clamped spline has no such
  knot: the interior knot nearest its Greville abscissa goes, no other
  point moves, and the next control point becomes the end.
