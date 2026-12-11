{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.offset",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.offset.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.offset.json)

## Native command JSON Schema

Offsets a chain of joined curves, or a closed curve, to its right (a closed curve: positive is out). Its reference: model\_reference \{"command": "sketch.offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.offset" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The chain (c\<n\>) |  |
| ` distance ` | ` number \| string ` | Yes | The distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` constrained ` | ` boolean ` | No | Constrain to Source: the curves stay an offset of the source; false: the same curves as plain, freely editable sketch geometry, without the offset's record, dimensions, helpers or tangents (mitcad#3860) | default: ` true ` |
| ` construction ` | ` boolean ` | No | Geometry Type: the curves made are construction geometry, which bounds no profile (mitcad#3860) | default: ` false ` |
| ` corners ` | ` string ` | No | The outer corners | default: ` "sharp" `; enum: ` ["sharp", "round"] ` |
| ` direction ` | ` string ` | No | two\_sides: a second offset on the other side by distance2; symmetric: by the same distance (mitcad#3215) | default: ` "one_side" `; enum: ` ["one_side", "two_sides", "symmetric"] ` |
| ` distance2 ` | ` number \| string ` | No | two\_sides: the other side's distance, above zero: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` keep_construction ` | ` boolean ` | No | Maintain Source Construction Mode (mitcad#3835): each copy takes its source curve's construction flag; off: every copy is an ordinary curve | default: ` false ` |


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
  },
  {
    "cmd": "sketch.offset",
    "curves": [
      "c1"
    ],
    "direction": "two_sides",
    "distance": 3,
    "distance2": 5,
    "sketch": "F1"
  },
  {
    "cmd": "sketch.offset",
    "constrained": false,
    "construction": true,
    "curves": [
      "c1",
      "c2"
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
    },
    {
      "cmd": "sketch.offset",
      "curves": [
        "c1"
      ],
      "direction": "two_sides",
      "distance": 3,
      "distance2": 5,
      "sketch": "F1"
    },
    {
      "cmd": "sketch.offset",
      "constrained": false,
      "construction": true,
      "curves": [
        "c1",
        "c2"
      ],
      "distance": 2,
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.offset"
    },
    "constrained": {
      "default": true,
      "description": "Constrain to Source: the curves stay an offset of the source; false: the same curves as plain, freely editable sketch geometry, without the offset's record, dimensions, helpers or tangents (mitcad#3860)",
      "type": "boolean"
    },
    "construction": {
      "default": false,
      "description": "Geometry Type: the curves made are construction geometry, which bounds no profile (mitcad#3860)",
      "type": "boolean"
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
    "direction": {
      "default": "one_side",
      "description": "two_sides: a second offset on the other side by distance2; symmetric: by the same distance (mitcad#3215)",
      "enum": [
        "one_side",
        "two_sides",
        "symmetric"
      ],
      "type": "string"
    },
    "distance": {
      "description": "The distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "distance2": {
      "description": "two_sides: the other side's distance, above zero: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "keep_construction": {
      "default": false,
      "description": "Maintain Source Construction Mode (mitcad#3835): each copy takes its source curve's construction flag; off: every copy is an ordinary curve",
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
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value), `corners` (`"sharp"`, default, or `"round"`: see [Rounded corners of offsets](#rounded-corners-of-offsets-and-partly-implied-constraints)), `constrained` (default `true`; `false`: the same curves as plain sketch geometry) and `construction` (default `false`): see [Offset's Constrain to Source and Geometry Type](#offsets-constrain-to-source-and-geometry-type-mitcad3860) | to the right of the chain direction (a closed curve: positive is out); one parameter for the distance; an `offsets` record (derived with ellipses and splines); result `constraints` [the offset's id] and `warnings`; a curve the same as another counts once, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets); curves that vanish at the distance are left out and their neighbors trimmed to meet, named in the record's `dropped` and the result's `notes` (mitcad#1234, see `offsets` in the sketch definition); lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`, mitcad#1244); `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry (mitcad#1755) |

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
  Coincident constraint joins them; held by an inactive one: turn it on,
  mitcad#3873). An open chain whose free end lies
  within 0.01 mm of another curve's end on a point of its own (of the
  same construction kind) warns. The exact offset's refusal at a corner
  names the two curves.

- A sweep's or a pipe's sketch path (`path.rs`) takes a curve the same as
  an earlier one once, chained or listed.

- Chain Selection in the application (Offset) starts from the curve a
  picked one lies on when the picked one joins nothing and that one
  does.

## An outward offset of the automatic face outline bounds a band

`sketch.offset` of a whole closed loop of the face's outline that the
sketch got when it was made (every curve of the chain a curve of a
projection the `sketch` query marks `automatic`, the chain closed) to its
outside also makes that loop's curves bound profiles, as
`sketch.set_profile_boundary` with them would
([Profile Boundary](#profile-boundary-mitcad2551)): they are added to the
projection's `boundaries` in the same command (one undo step). The band
between the loop and its offset is then a profile of its own, with the
loop as its hole, and an Extrude of it is a wall around the face, open in
the middle; the face inside the loop is a profile too. The loop's curves
stay the linked outline: the band's inner boundary follows the face, and
the choice is saved with the design (GitHub mitcad/Mitcad#953: before, a
3 mm offset outward around the outline gave one profile, the whole
rectangle, because the automatic outline does not split an area the
sketch's own curves close, mitcad#2197).

## Sketch offsets to both sides: Two Sides and Symmetric

`sketch.offset` takes `direction`: `"one_side"` (the default, the offset
as before), `"two_sides"` or `"symmetric"`. Two Sides makes the offset by
`distance` (its sign picks its side, as before) and, in the same command,
a second offset of the same chain on the other side by `distance2` (a
value of its own, above zero; required with `two_sides` and refused
otherwise). Symmetric makes the second offset by the first one's
parameter, so that one value is the distance from the source to each side.
Each side is an offset record of its own, made by the same code as one
side (`SketchEdit::offset_both_sides` calls `offset_cornered` and
`offset_with`): the same chain, the same `corners`, the same handling of
what vanishes, the same constraints holding it to the source. The two
records name each other in `pair` (`"pair": "k9"`), and a Symmetric pair
has `"symmetric": true` on both and the same `distance` parameter. The
answer's `made` lists the first side's curves, then the second's. A side
that cannot be made fails the command, and nothing of either side is kept;
the message says which side: `the first side cannot be offset: <why>` or
`the second side cannot be offset: <why>` (the first is `distance`'s).

## Edit Offset between One Side and a pair

`sketch.edit_offset`'s `direction` also changes an offset between one
side and a pair of both sides (mitcad#3215), each change one command and
one undo step (`SketchEdit::edit_offset_sides`):

- An offset to one side with `"two_sides"` and `distance2` (required:
  `two_sides needs distance2, the other side's distance`), or with
  `"symmetric"` (no `distance2`: `a symmetric offset has one distance for
  both sides; leave out the second`): `distance` and `flip` edit it as
  before, then its other side is made as `sketch.offset` makes it
  (`SketchEdit::add_other_side`, which `offset_both_sides` uses too): the
  same chain (the record's `curves`) on the other side of the source, the
  same `corners`, by `distance2` (above zero) or, Symmetric, by the
  offset's own parameter. The two records name each other in `pair`. A
  second side that cannot be made fails the command and nothing changes:
  `the second side cannot be offset: <why>` (an error of the edited side's
  own edit is `the first side cannot be offset: <why>`).

## One sketch dimension label per offset distance

An exact offset (`sketch.offset` of lines, arcs and circles) holds its
distance with a `line_distance` between each source line and its result
and a `length` on a construction helper across the gap at each arc or
circle, all on the offset's parameter. The definition keeps them all and
the solve its equations; the `sketch` query marks each of these distance
dimensions with `offset_label`:

```json
{"id": "k22", "type": "line_distance", "a": "c13", "b": "c21", "value": "d1",
 "offset_label": {"offset": "k20", "rank": 0}}
```

- `offset`: the offset whose distance the dimension shows; of a Symmetric
  pair (both sides on one parameter) the side with the lower id, so the
  pair has one distance. Two Sides has two, one per side.

- `rank`: the order a view takes the label in. 0 is the label; a later
  one is drawn only when those before it cannot be drawn. Of a Symmetric
  pair the first side's come first; on each side the line distances,
  then the lengths, each in the order they were made.

## Offset across a Coincident at a projected end

A Coincident between two curve ends merges them into one point
([Points that become one](#points-that-become-one)), except where a
point may not be merged: a linked projection's end, a pattern's or a
block instance's point, one a derived offset computes, or two fixed
points. There the constraint stays and each curve keeps its point, so a
line drawn to a projected arc's end and held there was no chain for
`sketch.offset` (GitHub mitcad/Mitcad#1336).

- `sketch.offset` (explicit curves in either order), Chain Selection in
  the application (`chainOf`, which reads the same map), the offset's
  solve after a change of the source and `sketch.edit_offset` all use
  that map, so the drawn line and the projected curve offset as one
  chain and their copies meet at the corner. One undo removes the offset.

## Offset's refusal at an inactive Coincident

Follow-up of [Offset across a Coincident at a projected end](#offset-across-a-coincident-at-a-projected-end-mitcad3832):
ends that an inactive point-to-point `coincident` holds still join
nothing, and `sketch.offset` still refuses such curves as no chain, but
its reason no longer suggests adding a Coincident that is already there.

## The places of Offset's chain refusal

Follow-up of [Offset's refusal at an inactive Coincident](#offsets-refusal-at-an-inactive-coincident-mitcad3873):
when `sketch.offset` refuses curves as "not one connected chain", the
refusal now carries `places` (`FeatureError`, the `[placed: …]` tail),
so that hovering its message paints where it is about. Its messages are
unchanged, in words, without ids or coordinates.

## Offset's Maintain Source Construction Mode

`sketch.offset` takes `keep_construction` (GitHub mitcad/Mitcad#1335):
with `true` the copy of a construction curve is a construction curve and
the copy of an ordinary curve an ordinary one; left out or `false`,
every copy is an ordinary curve when it is made, as before.

```json
{"cmd": "sketch.offset", "sketch": "F1", "curves": ["c2"], "distance": 0.5,
 "keep_construction": true}
```

## Offset's Constrain to Source and Geometry Type

`sketch.offset` takes two more fields, both optional; a call without them
makes a linked offset of normal curves, as before.
