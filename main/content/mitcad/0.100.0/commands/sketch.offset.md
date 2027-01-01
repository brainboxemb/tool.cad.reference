{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.offset",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.offset.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.offset.json)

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
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value, not zero; its sign picks the side), `corners` (`"sharp"`, default, or `"round"`), `direction` (`"one_side"`, default, `"two_sides"` or `"symmetric"`), `distance2` (with `two_sides` only, and required there: the other side's distance, above zero), `keep_construction` (default `false`), `constrained` (default `true`), `construction` (default `false`) | offsets the chain to the right of its direction (a closed curve: a positive distance is out), held to the source by constraints on one parameter for the distance, as an `offsets` record of the sketch (derived, computed after every solve, when the chain has an ellipse, an elliptical arc or a spline); result `made` (the curves, the first side's then the second's), `constraints` [the offset's id; both sides' with `direction`], `warnings` and `notes`; a curve the same as another counts once; curves that vanish at the distance are left out and their neighbours trimmed to meet, named in the record's `dropped` and the result's `notes`; lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`); curves that are no chain are refused with the reason and its places; `constrained: false` makes the same curves as plain sketch geometry, `construction: true` makes them construction curves; `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry; one undo step; see [Sketch offsets](#sketch-offsets) |

#### Feature definitions > sketch > Offsets of a sketch

  **Both kinds.**
  - A chain is closed by a shared point only, not by ends that lie at the
    same place, when it is made and at every later solve. A curve of it is
    not removed alone: removing the offset leaves its curves as plain
    geometry (below).
  - The distance changes only in `sketch.edit_offset`. The source's
    constraints apply (a fixed source holds its offset). A copy
    (`sketch.move` with `copy`) is an ordinary curve that does not follow
    the source. Each corner's kind is fixed when the offset is made: an
    edit that would change it is refused (as `.f3d` offsets fail
    likewise), but for the curves that vanish (below).
  - **Freed from the source.** `sketch.trim`, `sketch.extend`,
    `sketch.fillet` and `sketch.chamfer` on a curve an offset made (a
    result or a corner arc, of either kind), `sketch.convert_projected`
    with one of them, and `sketch.remove` of the offset (`k8`) first turn
    all of that offset's curves into plain sketch geometry, in the same
    undo step (`SketchEdit::free_offset`): the record goes, with what tied
    the curves to the source (each line's `parallel` and `line_distance`,
    the helper lines with their points, constraints and length
    dimensions); a result arc or circle about its source's centre gets a
    centre point of its own at the same place (an offset of these curves
    goes round the new one too); the curves keep their ids, shapes, shared
    points and the user's constraints, and a tangent corner the solve held
    becomes a `tangent` constraint between them. The source is not
    changed. Trim cuts an exact offset's arc only at the curves it meets,
    not at its helper line. Nothing makes the curves again afterwards: a
    trimmed curve stays cut when the source changes, the distance's
    parameter is set elsewhere or the design is recomputed. The command's
    `notes` say `the offset is no longer linked to its source` (one for
    each offset freed; the agents' text names it, `offset k8 is no longer
    linked to its source`). Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_free_1755_tests.rs`.
  - **What vanishes is left out** (`offset::trim`): an arc whose offset
    radius is not above zero (1e-7 of the chain's size), a curve of
    another kind whose offset folds over (the distance passes its radius
    of curvature), and then, again until none is left, a curve whose
    offset turns inside out because its neighbours' offsets cross beyond
    it (a loop on the source's side). The offsets of the curves on either
    side are cut or run on (lines along themselves, arcs round their
    circles) to where they cross, so the overlap on the source's side is
    trimmed away and the outer outline is kept: a hexagon with 2 mm corner
    arcs offset 2 mm or more inward is a sharp hexagon. The record lists
    those source curves in `dropped` (`"dropped": ["c4", "c7"]`); `results`
    are those of the others in chain order, and the corners of a derived
    offset count their `join` between the results. An offset made by
    constraints joins the two results across a curve that vanished at a
    shared point (a coincidence) where their offset curves cross, which
    the results' own constraints place, so it stays fully constrained when
    its source is. An open chain keeps its free ends. It fails, naming the
    curve, where the curves on either side do not meet (`c2 vanishes at
    this distance, and the offsets of c1 and c3 on either side do not
    meet`: a slot offset inward past its arcs' radius, whose sides are
    parallel), where every curve (of a closed chain, all but one)
    vanishes, and where the point they meet at lies nearer than the
    distance to a curve that folds over (only part of it would vanish:
    `the offset is larger than c2's radius of curvature on that side`).
  - **Nothing left** (closed chains): where no area inside the chain is at
    least the distance from all of its lines and arcs (a triangle past its
    inscribed circle, a rectangle or a slot past half its width), the
    offset is refused with `nothing is left of the outline at this
    distance`; the agents' text adds the reason as above (`…: c2 vanishes
    at this distance, and …`), and the source outline is the error's
    `places` (`{"kind": "segment"}`). It is refused wherever it would
    arise: `sketch.offset` (of a pair, with the side: `the second side
    cannot be offset: …`), `sketch.edit_offset` and any edit that changes
    the source; a parameter set elsewhere, or a design saved with such an
    offset, fails the sketch with that error (`offset k8: nothing is left
    …`) until the distance or the source fits again. A chain that cannot
    be trimmed for another reason is refused with that reason the same way
    where its untrimmed offset would have a curve turned over or would
    cross itself (`offset::exact_vanishing`). Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_nothing_left_8031_tests.rs`.
  - **Notes**: the command's result has `notes` (not `warnings`):
    `corner arcs c4 and c7 vanish at this distance`, which the panel's
    preview shows as information.
  - **Curves that fold over in places** (derived offsets,
    `offset::split_folds`): a spline, ellipse or elliptical arc whose
    radius of curvature on the offset's side is smaller than the distance
    only in places (a tight bend of a short imported piece, an ellipse's
    ends) is cut there: the stretches whose offset folds over vanish, and
    the parts on either side meet where their offsets cross, or vanish in
    turn when their offsets lie in the overlap, as whole curves do. What
    is left of the curve is still its one result, a spline with a corner
    (a triple knot) where its parts meet; a single closed curve so cut is
    trimmed as a closed chain of its parts (an ellipse offset inward past
    the radius at its ends is a lens). The offset fails only when nothing
    is left, where the parts of one curve fall into different outlines
    (`the offset of a curve whose radius of curvature is smaller than the
    distance falls apart where it folds over`), or where a fold ends an
    open chain, where nothing trims it.
  - **What vanishes changes**: when an edit leaves other curves vanishing
    at the distance (`sketch.edit_offset` with a distance, or any edit
    that moves or resizes the source), the offset is made again with the
    curves it needs (`SketchEdit::settle_offsets`; an offset made by
    constraints at once from the source's stored places on a distance
    edit, so that it never solves in a shape that does not fit). The
    result of a source curve that has one before and after keeps its id,
    so constraints, dimensions and profile regions that name it keep
    working; a curve that comes back gets a new id. The user's constraints
    and dimensions on the results move onto the points made again in the
    same place of their curves; one on a result that vanishes is removed
    (`removed`) with a warning, `k12 is removed: it was on c30, which
    vanishes at this distance`.
  - **Outside the sketch**: when a parameter set elsewhere (the parameters
    table, an expression) or a linked projection that follows its source
    at a recompute changes what vanishes, the sketch's evaluation makes
    the offsets again the same way (`offset::retrim_for_evaluation`, from
    the evaluation's solve, or a solve of the sources without the offsets'
    curves when the stale offsets do not solve): kept results keep their
    ids, so the profile regions and the features made from them follow.
    The evaluation's output carries that definition with the stored one it
    was made from (`SketchOutput::retrimmed`); the `sketch` query shows it
    and the next edit of the sketch starts from it and stores it. The
    notes become the feature's information (`infos`) and the warnings its
    warnings. While the stored definition is the one it was made from, an
    evaluation makes it again the same way, with the same ids.
  - **Loops away from the joins**: where two neighbours' offsets do not
    meet, and after the joins are trimmed, a curve whose offset lies
    wholly nearer the source than the distance (sampled inside its range:
    the overlap on the source's side) is left out too, and the curves on
    either side meet instead; for example the walls of a neck narrower
    than twice the distance, whose offsets pass each other, so that the
    sides on either side of the neck meet at a sharp corner. When nothing
    would be left (a slot's two sides) the offset fails as above. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_vanishing_1234_tests.rs`.
  - **Lines on one line**: two lines whose offsets lie on one line,
    running the same way, across what vanished (a narrow notch in a
    straight side that the offset closes) are one result, that of the
    first along the chain: the later line is listed in `dropped` and in
    `merged` with the line it runs on along (`"merged": [{"curve": "c13",
    "into": "c1"}]`), and the result runs on to where the curve after the
    later line meets it (at an open chain's end, to the later line's end).
    The result is held by the first line's constraints, so the sketch
    stays fully constrained. The note says `c13's offset runs on along
    c1's at this distance`.
  - **Several outlines** (closed chains): across a waist narrower than
    twice the distance between two wider parts, the offsets of the curves
    on either side of the waist do not meet; where each meets the offset
    of a curve on the other side of the waist instead (on one line, or
    crossing no nearer any curve than the distance), the outline falls
    into two there, and so on for each such waist. The one record keeps
    all of them: `results` stay in the source's chain order (with the ids
    of their source curves as above), and `outlines` lists the results of
    each closed outline in order (`"outlines": [["c20", "c21", "c24",
    "c25"], ["c22", "c23", "c26", "c27"]]`, left out for one outline or an
    open chain, whose results follow each other in `results`' order). Each
    outline is joined at shared points like a single one, so each is
    fully constrained when its source is; a derived offset's corner arcs
    count their `join` by the result before them in `results`. The note
    says `the offset falls into 2 outlines at this distance`. A dog-bone
    offset inward past its waist is two outlines, each wall on either side
    of the waist running on along the one across it. Where no such
    pairing is found the offset fails. A design with
    `merged` and `outlines` is saved and read back the same
    (`a_dog_bone_offset_inward_past_its_waist_falls_into_two_outlines`).
  - **Offsets of offsets**: when an offset made by constraints is made
    again (its distance edited, its source changed, or at an evaluation),
    the offsets of its results, and theirs, are made again after it from
    its new results, with their ids, distances and sides and the user's
    constraints as above: an offset of all of its results takes all of the
    new ones (those that come back too), an offset of some keeps those
    that are kept (a result whose source runs on along another's becomes
    that one's) and notes the others (`offset k9 is made again without
    c31, which vanishes at this distance`); one whose curves all vanish is
    removed with a warning. The definition check accepts an offset of an
    offset whose middle arc vanishes. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_outlines_1244_tests.rs`.
  - **Offsets of derived offsets** (an ellipse's, a spline's or a mixed
    chain's offset offset again): the new offset's `curves` are the first
    offset's results and round corners, and it is `derived` itself, also
    when they are only lines or arcs (the solver knows none of them, so it
    makes no constraints on them; its outer corners are round). It is
    computed after the first one in every solve, so it follows that
    offset's distance, side and source, and is made again after it when
    what vanishes changes, as above; `sketch.remove` of the first offset
    (`k6`) leaves it an offset of the curves that stay. What is held on it
    (a point, a tangent circle, a perpendicular line, as on any derived
    offset) is solved on the exact offset of the first source curve by the
    distances together. Refused in words: a point at a place that follows
    a corner where the first offset is trimmed, such as the second
    offset's round corner about it (`a point cannot be held at this place
    of an offset of another offset: …`), and an offset toward the outside
    of a corner inside one result (an ellipse offset inward past the
    radius at its ends is a lens of one spline): `the curve has a corner
    that this offset would have to go round; offset the curve it was made
    from instead`; toward the inside that corner is trimmed. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_of_derived_6368_tests.rs`,
    `core/geom2d/src/offset_of_offset_6368_tests.rs`.
  - **Open parts, arcs on one circle, crossing walls, parts too small**
    (`offset::trim`):
    - An open chain falls into parts as a closed one does (a waist whose
      sides meet across it), and where the offsets on either side of what
      vanished do not meet at all and no such pairing is found, it ends on
      both sides, each part keeping its own end there, when those ends lie
      no nearer any curve than the distance (else it fails). The record
      lists every part in `outlines` and the last result of each open one
      in `ends` (`"ends": ["c24", "c29"]`); an outline whose last result is
      not in `ends` closes on its first. An open dog-bone (a dog-bone
      outline without one wall of its waist) offset inward past its waist
      is two open parts. As for any open chain, each part's two free ends
      slide along their curves (two degrees of freedom per part); the rest
      is held as above.
    - Two arcs whose offsets lie on one circle, running the same way,
      across what vanished (a notch in a circle that the offset closes)
      are one result, as two lines on one line are (`merged`): the result
      runs on round the circle to where the curve after the later arc
      meets it. An arc left alone in its outline whose offset circle lies
      no nearer any curve than the distance runs round its whole circle:
      its result is a circle about the arc's centre, held by the helper
      across the arc's middle, so a circle drawn as two arcs with a narrow
      notch, offset outward past it, is one circle, fully constrained.
    - Where the offsets of two curves that do not follow each other cross
      at a point no nearer any curve than the distance, and what runs on
      past the crossing lies nearer the source than the distance (the
      walls of a tapered waist, whose offsets cross on the source's side;
      an outline that merely crosses itself is left as it is), the outline
      is split there as across a waist: the first runs into the crossing
      and on along the second, and the curve before the second goes on to
      the one after the first; the loop between is then trimmed as above.
      A dog-bone whose waist is a trapezoid, offset inward past its narrow
      end, is two outlines with no crossing curves.
    - An outline left with one curve that cannot close, or what is left of
      a part between two neighbours whose offsets do not meet, which
      cannot close on its own while the curves on either side of it meet
      (a lobe narrower than twice the distance beyond a waist that
      vanished), is left out when anything else is left; it is listed in
      `dropped`, and the note says `the offset leaves out c5, a part too
      small for this distance`.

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

## Editing curves in a 3D sketch

`sketch3d.trim`, `sketch3d.extend`, `sketch3d.break` and `sketch3d.offset`
edit the lines, arcs, circles, ellipses, elliptical arcs and splines of a 3D
sketch as `sketch.trim`, `sketch.extend`, `sketch.break` and `sketch.offset`
edit a planar one's. Each is one undo step. A refusal says why in words and
changes nothing. Coordinates are the sketch's own, in millimetres.
