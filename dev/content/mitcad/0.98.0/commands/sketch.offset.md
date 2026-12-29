{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch.offset",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/sketch.offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/sketch.offset.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/sketch.offset.json)

## Native command JSON Schema

Offsets a chain of joined curves, or a closed curve, to its right (a closed curve: positive is out). Its reference: model\_reference \{"command": "sketch.offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.offset" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | The chain (c\<n\>) |  |
| ` distance ` | ` number \| string ` | Yes | The distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` constrained ` | ` boolean ` | No | Constrain to Source: the curves stay an offset of the source; false: the same curves as plain, freely editable sketch geometry, without the offset's record, dimensions, helpers or tangents (mitcad#3860); with drawing\_sketch give false, the only value taken there | default: ` true ` |
| ` construction ` | ` boolean ` | No | Geometry Type: the curves made are construction geometry, which bounds no profile (mitcad#3860) | default: ` false ` |
| ` corners ` | ` string ` | No | The outer corners | default: ` "sharp" `; enum: ` ["sharp", "round"] ` |
| ` direction ` | ` string ` | No | two\_sides: a second offset on the other side by distance2; symmetric: by the same distance (mitcad#3215) | default: ` "one_side" `; enum: ` ["one_side", "two_sides", "symmetric"] ` |
| ` distance2 ` | ` number \| string ` | No | two\_sides: the other side's distance, above zero: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` keep_construction ` | ` boolean ` | No | Maintain Source Construction Mode (mitcad#3835): each copy takes its source curve's construction flag; off: every copy is an ordinary curve | default: ` false ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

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
      "const": "sketch.offset"
    },
    "constrained": {
      "default": true,
      "description": "Constrain to Source: the curves stay an offset of the source; false: the same curves as plain, freely editable sketch geometry, without the offset's record, dimensions, helpers or tangents (mitcad#3860); with drawing_sketch give false, the only value taken there",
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
    "keep_construction": {
      "default": false,
      "description": "Maintain Source Construction Mode (mitcad#3835): each copy takes its source curve's construction flag; off: every copy is an ordinary curve",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value, not zero; its sign picks the side), `corners` (`"sharp"`, default, or `"round"`), `direction` (`"one_side"`, default, `"two_sides"` or `"symmetric"`), `distance2` (with `two_sides` only, and required there: the other side's distance, above zero), `keep_construction` (default `false`), `constrained` (default `true`), `construction` (default `false`) | offsets the chain to the right of its direction (a closed curve: a positive distance is out), held to the source by constraints on one parameter for the distance, as an `offsets` record of the sketch (derived, computed after every solve, when the chain has an ellipse, an elliptical arc or a spline); result `made` (the curves, the first side's then the second's), `constraints` [the offset's id; both sides' with `direction`], `warnings` and `notes`; a curve the same as another counts once; curves that vanish at the distance are left out and their neighbours trimmed to meet, named in the record's `dropped` and the result's `notes`; lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`); curves that are no chain are refused with the reason and its places; `constrained: false` makes the same curves as plain sketch geometry, `construction: true` makes them construction curves; `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry; one undo step; see [Sketch offsets](#sketch-offsets) |

### Sketch commands > Sketch offsets

`sketch.offset` copies a chain of joined curves, or one closed curve, at a
distance, and `sketch.edit_offset` changes such a copy. The copy is an
offset record of the sketch (`offsets` in [the sketch's
definition](#sketch), which gives its stored form): the source chain, the
distance on a parameter of its own, the side and the curves made. A chain
of lines and arcs, or a circle, is offset exactly, by constraints that
hold the results to the source; a chain with an ellipse, an elliptical arc
or a spline is derived: its curves are computed from the solved source
after every solve. Either way the results follow the source and the
distance. The offset runs to the right of the chain's direction for a
positive distance (a closed curve: out); a distance of zero is refused
("the offset distance must not be zero").

```json
{"cmd": "sketch.offset", "sketch": "F1", "curves": ["c1", "c2", "c3", "c4"], "distance": 2}
{"cmd": "sketch.offset", "sketch": "F1", "curves": ["c1"], "distance": 3, "direction": "two_sides", "distance2": 5}
{"cmd": "sketch.offset", "sketch": "F1", "curves": ["c1", "c2"], "distance": 2, "constrained": false, "construction": true}
{"cmd": "sketch.edit_offset", "sketch": "F1", "offset": "k8", "distance": 3}
{"cmd": "sketch.edit_offset", "sketch": "F1", "offset": "k8", "direction": "two_sides", "distance2": 5}
```

Code: `core/sketch/src/offset.rs`, `SketchEdit::offset_cornered_as`,
`offset_both_sides_as` and `offset_with` in `core/sketch/src/modify.rs`;
the command in `core/model-api/src/sketch.rs`.

#### Sketch commands > Sketch offsets > Offset chains

- **Ends joined by a Coincident.** A Coincident between two curve ends
  merges them into one point ([Points that become
  one](#points-that-become-one)), except where a point may not be merged:
  a linked projection's end, a pattern's or a block instance's point, one
  a derived offset computes, or two fixed points. There the constraint
  stays and each curve keeps its point. The sketch's evaluation adds to
  `offset_point_aliases` the joins of its active `coincident` constraints
  between a point and a point that end different curves
  (`offset_joins::with_coincident_joins` in `core/sketch`), merged with
  the linked projections' joins: every point of a joined group names its
  lowest id. The points and the projection keep their ids; the link keeps
  following. `sketch.offset` (explicit curves in either order), Chain
  Selection in the application (`chainOf`, which reads the same map), the
  offset's solve after a change of the source and `sketch.edit_offset` all
  use that map, so a line drawn to a projected arc's end and held there
  by a Coincident offsets with the arc as one chain, and their copies
  meet at the corner. One undo removes the offset. Double-click selection
  uses shared points only.

#### Sketch commands > Sketch offsets > Rounded corners of offsets

Corners: Round (`sketch.offset` and `sketch.edit_offset` with `"corners":
"round"`, the record's `round`): at each corner where two curves of the
chain meet at an angle (two lines, a line and an arc, or two arcs) and
the chain turns away from the offset (it turns left there for an offset
to its right, a positive distance; the ends of the two results lie apart
by more than 1e-7 of the chain's size, as a derived offset's outer
corners are judged), the two results do not meet; an arc about the
source's corner point (its centre is that point, so it follows the
source) joins their ends, counter-clockwise, and is listed in the
record's `corners` (`{"join": 0, "arc": "c12"}`, `join` the result before
it). Its radius is the distance: a line's result lies at the distance
from the corner, an arc's result ends at the distance from it along the
arc's radius, so that the corner arc touches both.

#### Sketch commands > Sketch offsets > Edit Offset between One Side and a pair

`sketch.edit_offset`'s `direction` changes an offset between one side and
a pair of both sides, each change one command and one undo step
(`SketchEdit::edit_offset_sides`):

- An offset to one side with `"two_sides"` and `distance2` (required:
  `two_sides needs distance2, the other side's distance`), or with
  `"symmetric"` (no `distance2`: `a symmetric offset has one distance for
  both sides; leave out the second`): `distance` and `flip` edit it as for
  an offset to one side, then its other side is made as `sketch.offset`
  makes it (`SketchEdit::add_other_side`, which `offset_both_sides_as`
  uses too): the same chain (the record's `curves`) on the other side of
  the source, the same `corners`, by `distance2` (above zero) or,
  Symmetric, by the offset's own parameter. The two records name each
  other in `pair`. A second side that cannot be made fails the command
  and nothing changes: `the second side cannot be offset: <why>` (an
  error of the edited side's own edit is `the first side cannot be
  offset: <why>`).

#### Sketch commands > Sketch offsets > Offset's Maintain Source Construction Mode

```json
{"cmd": "sketch.offset", "sketch": "F1", "curves": ["c2"], "distance": 0.5,
 "keep_construction": true}
```

#### Sketch commands > Sketch offsets > An outward offset of the automatic face outline bounds a band

`sketch.offset` of a whole closed loop of the face's outline that the
sketch got when it was made (every curve of the chain a curve of a
projection the `sketch` query marks `automatic`, the chain closed) to its
outside also makes that loop's curves bound profiles, as
`sketch.set_profile_boundary` with them would ([Profile
Boundary](sketch-projections.md#profile-boundary)): they are
added to the projection's `boundaries` in the same command (one undo
step). The band between the loop and its offset is then a profile of its
own, with the loop as its hole, and an Extrude of it is a wall around the
face, open in the middle; the face inside the loop is a profile too. The
loop's curves stay the linked outline: the band's inner boundary follows
the face, and the choice is saved with the design. (Without the choice,
the automatic outline does not split an area the sketch's own curves
close, so an offset outward around it gives one profile.)

- Not chosen: an offset inward, an offset of part of the loop, a chain
  with a curve the user drew or projected, an offset made again by an
  edit (`sketch.edit_offset`), and an offset whose curves are all
  construction curves (`keep_construction`, `construction`). The other
  side that `sketch.edit_offset` adds to an offset is chosen as
  `sketch.offset` chooses it (`add_other_side`).

### Projections > Projected outlines and their offsets

Projected geometry is joined so that an outline stays one chain, for
`sketch.offset` and Chain Selection:

- `sketch.project` joins the new entities to the projected geometry
  already in the sketch (`sketch/project.rs`, `join_existing`): a curve the
  same as one there is not added again (the result's `warnings` name it),
  and ends and loose points where an end or a loose point is are that
  point.
  - A linked projection joins only the entities of linked projections of
    the same body and link, an unlinked one only projected entities in no
    projection, so a static curve never ends on a point that follows a
    source.
  - Points of arcs are never shared between linked projections (a line
    takes either place when two sources part, an arc would not fit its
    centre then); an arc the same as one there is left out only when no
    other new curve ends on it.
  - A join that would make three non-construction curves end at one point
    is not made: a face projected beside one it shares an edge with keeps
    its own line on that edge, so that each outline stays a chain (Chain
    Selection stops where three curves meet). The curves the same as one in
    the sketch are weighed together: a face's outline projected again is
    left out whole, each curve with a warning that it is in the sketch
    already, since its neighbours that are left out too do not count as
    curves that would make three end at one point. A twin whose neighbours
    stay keeps its own line (a face beside a face projected before).
  - A projection that adds nothing gets no record. Within one projection,
    ends closer than half of 1e-7 of its size share a point (a model's
    edges meet within its tolerance), as following allows.
  - With `construction` ([Projected curves as construction
    geometry](#projected-curves-as-construction-geometry)) a new curve is
    left out as the same as one there only when both are of the same kind.

- `sketch.offset` counts curves that are the same (within 1e-7 of the
  sketch's size, a line or a spline either way round) once: of such a pair,
  picked or not, it takes the one that shares its ends with more of the
  other listed curves, the listed one when that is as good, and `warnings`
  says so ("c3 lies on c9 (the same curve twice): c9 is offset"). Curves
  that are no chain are refused with the reason: where they branch, or the
  curve that does not join and how far its nearest end is from theirs (two
  ends within 0.01 mm that are two points: a Coincident constraint joins
  them; held by an inactive one: turn it on). An open chain whose free end
  lies within 0.01 mm of another curve's end on a point of its own (of the
  same construction kind) warns. The exact offset's refusal at a corner
  names the two curves.

- A sweep's or a pipe's sketch path (`path.rs`) takes a curve the same as
  an earlier one once, chained or listed.

- Chain Selection in the application (Offset) starts from the curve a
  picked one lies on when the picked one joins nothing and that one does.

## Trim, Extend, Break and Offset in a 3D sketch

`sketch3d.trim`, `sketch3d.extend`, `sketch3d.break` and `sketch3d.offset`
edit the lines, arcs, circles, ellipses, elliptical arcs and splines of a 3D
sketch as `sketch.trim`, `sketch.extend`, `sketch.break` and `sketch.offset`
edit a planar one's. Each is one undo step. A refusal says why in words and
changes nothing. Coordinates are the sketch's own, in millimetres.
