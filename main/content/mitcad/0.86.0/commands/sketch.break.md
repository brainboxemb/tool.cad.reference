{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.break",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.break.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.break.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.break.json)

## Native command JSON Schema

Break (crossings) or Split at Point (point): splits a curve into pieces that all stay, sharing their ends; a line's pieces collinear, an arc's equal; constraints and dimensions go to the piece they belong to. Result: made (the pieces, the curve first), notes. Its reference: model\_reference \{"command": "sketch.break"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| string ` | Yes | The pick \[x, y\]; with mode point also an existing point id (p\<n\>) that becomes the shared end |  |
| ` cmd ` | ` "sketch.break" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The curve (c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` mode ` | ` string ` | No | crossings (default): at the crossings around the pick; point: at the curve point nearest the pick | enum: ` ["crossings", "point"] ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      5,
      0
    ],
    "cmd": "sketch.break",
    "curve": "c3",
    "sketch": "F1"
  },
  {
    "at": [
      2,
      0
    ],
    "cmd": "sketch.break",
    "curve": "c3",
    "mode": "point",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Break (crossings) or Split at Point (point): splits a curve into pieces that all stay, sharing their ends; a line's pieces collinear, an arc's equal; constraints and dimensions go to the piece they belong to. Result: made (the pieces, the curve first), notes. Its reference: model_reference {\"command\": \"sketch.break\"}.",
  "examples": [
    {
      "at": [
        5,
        0
      ],
      "cmd": "sketch.break",
      "curve": "c3",
      "sketch": "F1"
    },
    {
      "at": [
        2,
        0
      ],
      "cmd": "sketch.break",
      "curve": "c3",
      "mode": "point",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "The pick [x, y]; with mode point also an existing point id (p<n>) that becomes the shared end",
      "type": [
        "array",
        "string"
      ]
    },
    "cmd": {
      "const": "sketch.break"
    },
    "curve": {
      "description": "The curve (c<n>)",
      "type": "string"
    },
    "mode": {
      "description": "crossings (default): at the crossings around the pick; point: at the curve point nearest the pick",
      "enum": [
        "crossings",
        "point"
      ],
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
  "title": "sketch.break",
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
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay (mitcad#2108): `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them: crossing curves and sketch points lying on the curve (mitcad#3681; a crossing end on an existing point becomes that point, elsewhere a new point held on the crossing curve; a cut at a point lying on the curve splits there in that point, whose point-on-curve constraint goes); `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end (a projected or computed point holds a new end with a point-to-point `coincident`); the pieces share one point at each split; a line's pieces are `collinear`, each with the one before; an arc's or an elliptical arc's pieces keep the centre (and an ellipse's major point) and so stay on one circle or ellipse without an `equal`; a spline's pieces become splines by control points, `tangent` where they meet when the sketch still solves with it; a circle or an ellipse breaks between the two cuts around `at` into two arcs (the curve keeps the rest, a new curve the piece around `at`), a closed spline into two splines; constraints and dimensions of the curve go to the piece they belong to: one on an end point keeps naming it (on the piece that has it), a point-on-curve goes to the piece the point lies on, a `tangent` or `smooth` to the piece at its point or the piece that touches the other curve, the rest stay on the first piece, which the others follow (a radius, a horizontal, a parallel); a `midpoint` on the curve goes (no piece has the old middle), and so do a line's `equal`, a `symmetric` of the curve and an arc length, each counted in `notes` in words; a line's `length` becomes a driven `distance` between its old ends, with a note; refused in words for a split at an end of the curve, where nothing crosses it and no point lies on it (`crossings`), for a closed curve with fewer than two cuts or that `point` would open at one point, and for a projected curve (`sketch.convert_projected` first); an offset's or a pattern's curve is first freed with `sketch.trim`'s notes; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`) |

## Trim, Extend and Break start from the sketch as shown

`sketch.trim`, `sketch.extend` and `sketch.break` first store the
positions of the sketch as it solves now (as shown) in its definition,
and the solve after the edit starts from them. The stored positions are
not those shown after a parameter changes outside the sketch (the
Parameters dialog, an expression of a dimension): the sketch shows its solve
with the new values, while its definition keeps the positions of the
last edit. The edit makes the solve another system (a trimmed circle
becomes an arc, whose radius is its ends' distance from the centre), and
from the stored positions that system could solve to another of the
sketch's solutions: a click on a circle's cap above a chord whose ends
are held on the circle removed nothing that was shown, the chord's far
end went across to its other end and a point held on the circle went to
the other side. Now the cap goes between the chord's ends, the rest of
the circle becomes an arc ending at them, and the chord and everything
else stay where they were shown; one undo brings the circle back.

## Extend to Meet starts from the sketch as shown

`sketch.extend_to_meet` first stores the positions of the sketch as it
solves now (as shown) in its definition, as `sketch.trim`,
`sketch.extend` and `sketch.break` do (mitcad#2788): the ends it moves go
to the meeting point as solved, and the solve after the edit starts with
every other point where it is shown, not where the definition kept it
before a parameter change outside the sketch. The positions are stored
once the picks are taken: curves that never meet, or ends that already
meet there, are refused before it.

## Reported designs of four sheet, sketch and pattern fixes

- `cli.sketch_trim_points_reported` (`cloud-1325/`): `sketch.trim` at the
  report's two clicks over the top of Sketch2's circle leaves the circle
  as the bottom arc between its two lone points; `sketch.break` splits it
  into the two arcs between them.
