{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch.offset",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch.offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch.offset.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch.offset.json)

## Native command JSON Schema

Offsets a chain of joined curves, or a closed curve, to its right (a closed curve: positive is out). Its reference: model\_reference \{"command": "sketch.offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.offset" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The chain (c\<n\>) |  |
| ` distance ` | ` number \| string ` | Yes | The distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` corners ` | ` string ` | No | The outer corners | default: ` "sharp" `; enum: ` ["sharp", "round"] ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.offset",
    "curves": [
      "c1",
      "c2",
      "c3",
      "c4"
    ],
    "distance": 2,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Offsets a chain of joined curves, or a closed curve, to its right (a closed curve: positive is out). Its reference: model_reference {\"command\": \"sketch.offset\"}.",
  "examples": [
    {
      "cmd": "sketch.offset",
      "curves": [
        "c1",
        "c2",
        "c3",
        "c4"
      ],
      "distance": 2,
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.offset"
    },
    "corners": {
      "default": "sharp",
      "description": "The outer corners",
      "enum": [
        "sharp",
        "round"
      ],
      "type": "string"
    },
    "curves": {
      "description": "The chain (c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "distance": {
      "description": "The distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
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
    "curves",
    "distance"
  ],
  "title": "sketch.offset",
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
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value), `corners` (`"sharp"`, default, or `"round"`: see [Rounded corners of offsets](#rounded-corners-of-offsets-and-partly-implied-constraints)) | to the right of the chain direction (a closed curve: positive is out); one parameter for the distance; an `offsets` record (derived with ellipses and splines); result `constraints` [the offset's id] and `warnings`; a curve the same as another counts once, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets); curves that vanish at the distance are left out and their neighbors trimmed to meet, named in the record's `dropped` and the result's `notes` (mitcad#1234, see `offsets` in the sketch definition); lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`, mitcad#1244); `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry (mitcad#1755) |

### Sketch commands > Rounded corners of offsets and partly implied constraints

- **Corners: Round** (`sketch.offset` and `sketch.edit_offset` with
  `"corners": "round"`, the record's `round`): at each corner where two
  curves of the chain meet at an angle, two lines, a line and an arc, or
  two arcs (mitcad#1786), and the chain turns away from the offset (it
  turns left there for an offset to its right, a positive distance; the
  ends of the two results lie apart by more than 1e-7 of the chain's
  size, as a derived offset's outer corners are judged), the two results
  no longer meet; an arc about the source's corner point (its centre is
  that point, so it follows the source) joins their ends,
  counter-clockwise, and is listed in the record's `corners`
  (`{"join": 0, "arc": "c12"}`, `join` the result before it). Its radius
  is the distance: a line's result lies at the distance from the corner,
  an arc's result ends at the distance from it along the arc's radius, so
  that the corner arc touches both. It has no dimension: the solve holds
  it tangent to both results at their ends (`offset::tangent_corners`,
  the offset's own, not stored), and leaves out the own dimension of the
  curve after each arc (`offset::independent`: the arc places it, its
  radius that of the curve before it): a line's distance, an arc's helper
  length. So the outline is fully defined by the offset and its arcs
  follow a new distance. Of an outline whose every result is so placed
  (a closed chain rounded at every corner, or rounded and tangent all
  round), the first result keeps its own dimension, and the loop of
  tangencies that closes on it is the offset's own, not listed in
  `redundant` (`Extra::restating`). The offsets of a line and an arc, or
  of two arcs, need not cross at an outer corner: with Round they are not
  sought there, and what vanishes at the distance is found with the
  outer corners round, as for a derived offset (`exact_vanishing`'s
  `sharp`). Corners the chain turns toward the offset at (inner corners)
  stay trimmed, and tangent joins stay one shared point. A changed
  `corners` makes the offset again (`SketchEdit::set_offset_corners`), the
  user's constraints on its curves kept. Freed from its source, a corner
  arc gets a centre of its own and its tangencies become `tangent`
  constraints, as an offset's tangent corners do.

### Sketch commands > Projected outlines and their offsets

An edge projected again, or a face projected after one of its edges,
used to add a second curve on the edge with points of its own, so the
outline was no chain for `sketch.offset` (mitcad#741). Now:

- `sketch.project` joins the new entities to the projected geometry
  already in the sketch (`sketch/project.rs`, `join_existing`): a curve
  the same as one there is not added again (the result's `warnings`
  name it), and ends and loose points where an end or a loose point is
  are that point. A linked projection joins only the entities of linked
  projections of the same body and link, an unlinked one only projected
  entities in no projection, so a static curve never ends on a point
  that follows a source. Points of arcs are never shared between linked
  projections (a line takes either place when two sources part, an arc
  would no longer fit its centre); an arc the same as one there is left
  out only when no other new curve ends on it. A join that would make
  three non-construction curves end at one point is not made: a face
  projected beside one it shares an edge with keeps its own line on that
  edge, so that each outline stays a chain (Chain Selection stops where
  three curves meet). A projection that adds nothing gets no record. Within one projection, ends closer than half
  of 1e-7 of its size share a point (a model's edges meet within its
  tolerance), as following allows.

- `sketch.offset` counts curves that are the same (within 1e-7 of the
  sketch's size, a line or a spline either way round) once: of such a
  pair, picked or not, it takes the one that shares its ends with more of
  the other listed curves, the listed one when that is as good, and
  `warnings` says so ("c3 lies on c9 (the same curve twice): c9 is
  offset"). Curves that are no chain are refused with the reason: where
  they branch, or the curve that does not join and how far its nearest
  end is from theirs (two ends within 0.01 mm that are two points: a
  Coincident constraint joins them). An open chain whose free end lies
  within 0.01 mm of another curve's end on a point of its own (of the
  same construction kind) warns. The exact offset's refusal at a corner
  names the two curves.

- A sweep's or a pipe's sketch path (`path.rs`) takes a curve the same as
  an earlier one once, chained or listed.

- Chain Selection in the application (Offset) starts from the curve a
  picked one lies on when the picked one joins nothing and that one
  does.
