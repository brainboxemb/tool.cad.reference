{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.fillet",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.fillet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.fillet.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.fillet.json)

## Native command JSON Schema

A tangent arc with a radius dimension at a corner, or at several corners. Its reference: model\_reference \{"command": "sketch.fillet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.fillet" ` | Yes |  |  |
| ` radius ` | ` number \| string ` | Yes | The radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` a ` | ` string ` | No | A curve of the corner (c\<n\>) |  |
| ` b ` | ` string ` | No | The other curve |  |
| ` curves ` | ` array ` of (` string `) | No | Several corners: where two of these lines end together |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` points ` | ` array ` of (` string `) | No | Several corners: these corner points (p\<n\>) |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` points `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": "c1",
    "b": "c2",
    "cmd": "sketch.fillet",
    "radius": 3,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A tangent arc with a radius dimension at a corner, or at several corners. Its reference: model_reference {\"command\": \"sketch.fillet\"}.",
  "examples": [
    {
      "a": "c1",
      "b": "c2",
      "cmd": "sketch.fillet",
      "radius": 3,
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
      "description": "A curve of the corner (c<n>)",
      "type": "string"
    },
    "b": {
      "description": "The other curve",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.fillet"
    },
    "curves": {
      "description": "Several corners: where two of these lines end together",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "points": {
      "description": "Several corners: these corner points (p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "radius": {
      "description": "The radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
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
    "radius"
  ],
  "title": "sketch.fillet",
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
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs or conics, ending together when either is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; the old corner stays as a point on both curves, a length dimension of either line becomes a distance to it, and its Midpoint, midpoint references and Equal length move to the line's full side between the kept corners; a conic or an elliptical arc is trimmed to its exact piece with Coincident and Tangent at the join; several corners: one arc each, one radius dimension and the others Equal to the first; one undo step `Fillet in <sketch>`; see [Sketch Fillet](#sketch-fillet) |

#### Feature definitions > sketch > Patterns of a sketch

- `patterns`: copy groups (`pattern.rs`), `{"id": "k5", "type":
  "circular", "center": "p3", "count": 6, "angle": "d4", "entities":
  ["c2", "p7"], "copies": [{"index": [1, 0], "entities": {"c2": "c9",
  "p7": "p10"}}, …]}` or `{"type": "rectangular", "direction": [1, 0],
  "count": [3, 2], "symmetric": [true, false], "spacing": ["d5", "d6"],
  …}`, with `"direction2": [0.5, 0.866]` when its second direction is not
  a quarter turn counter-clockwise from the first (left out otherwise).
  Slots `patterns[k5].angle`, `.spacing1`, `.spacing2`.
  - Each solve binds every copy to its original with the pattern's
    transform (solver constraints `Translated`, `Rotated`,
    `TurnedDirection`, `EqualSize`; not stored as constraints), so the
    copies follow the originals and add no degrees of freedom. Each copy
    is bound through its neighbour instance one step toward the originals,
    so the solve's cost grows about linearly with the copies.
  - A new count makes the copies again, keeping those that stay. A
    `symmetric` direction (an odd count) has the originals at its middle
    instance: the copies' indices count from the end against the
    direction, and the originals are the instance `[count / 2, 0]`.
    Copies cannot be patterned again or moved on their own.
  - A rectangular record may also have a guide curve (`guide`), a size
    increment (`size_increment`), a `distance_type` per direction and a
    `gap` ([Guided copies and size increments of sketch rectangular
    patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns),
    [Sketch Rectangular Pattern's Distance
    Type](#sketch-rectangular-patterns-distance-type)).
  - **Circular patterns: Symmetric and radial rows.** A circular record
    may have `"symmetric": true` (an odd `count`: the originals are the
    instance `[count / 2, 0]`, the others turned to both sides, the first
    and last `angle / 2` from the originals for a partial angle; a full
    turn stays an evenly spaced ring) and `"radial_count": 3,
    "radial_spacing": "d7"` (rows outward: the instance `[k, j]` is the
    k-th turn moved `j` radial spacings outward along the line from
    `center` through the middle of the originals' points, turned with it;
    slot `patterns[k5].radial_spacing`, positive). Each key is left out at
    its default (false, 1, none). The angle is signed (negative:
    clockwise), so a flipped direction is a negative angle and an
    expression-driven angle keeps working. An outer row's copy is bound by
    solver constraints `MovedOut` (its first point that no curve keeps at
    a distance: turned and moved outward along the line through the middle
    of the source's points, which follows the originals and the centre)
    and `TurnedVector` (its other points next to that one as the source's
    are), with `TurnedDirection` and `EqualSize` as above, so the copies
    keep the originals' shape and size at every radius and add no degrees
    of freedom. Radial rows need the originals' middle away from the
    centre (refused otherwise: `radial rows need the patterned objects
    away from the center`).
  - **Copies deleted, patterns freed.** `sketch.remove` of a copy (a curve
    or a point of one instance, while its original stays) leaves that
    instance out: its index goes into the record's `skipped` (`"skipped":
    [[2, 0]]`, sorted; left out when none), the pattern makes it no more,
    and the copies of that instance not deleted stay where they are as
    plain sketch geometry. The pattern stays editable:
    `sketch.edit_pattern` keeps each skip while its index is still an
    instance (a smaller count drops the skips past it; a larger one makes
    that instance anew).
  - Deleting the last copy, every instance left out while an original
    stays (one `sketch.remove` or several), removes the pattern as Free
    Pattern does, in the same command and undo step: the originals stay as
    plain sketch geometry, the edit releases the pattern's spacing or
    angle parameters that nothing else uses, and the `notes` say `the
    pattern was removed with its last copy` (the agents' text: `pattern k5
    was removed with its last copy`). Every sketch edit does this
    (`SketchEdit::sync_patterns`), so a design saved with a record whose
    every instance is left out loses it, with the same note, on the next
    edit of that sketch; opening it changes nothing. Deleting an original
    takes all its copies.
  - `sketch.trim`, `sketch.extend`, `sketch.fillet` and `sketch.chamfer`
    on a pattern's curve (an original or a copy) first free that pattern,
    as `sketch.remove` of the pattern (`k5`) does, in the same undo step
    (`SketchEdit::free_patterns_of`): the record goes, and as the solve
    bound the copies to their originals without stored constraints, every
    curve keeps its id, shape, shared points and the user's constraints;
    nothing makes the copies again afterwards. The command's `notes` say
    `the pattern's copies are now plain sketch geometry` (one for each
    pattern freed; the agents' text names it, `pattern k5's copies are now
    plain sketch geometry`).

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

### Sketch commands > Trim, Extend and Break

- **Refused** for a projected curve, linked or not (with the `reference`
  flag or listed by a linked projection): `sketch.convert_projected`
  first ([Convert to Unlinked Sketch
  Geometry](#convert-to-unlinked-sketch-geometry)); the same holds for
  `sketch.extend_to_meet`, `sketch.fillet` and `sketch.chamfer`.

- **Curves first freed.** On a curve an offset made (either kind) all of
  that offset's curves first become plain sketch geometry, not tied to
  the source nor made again from it, with the note `the offset is no
  longer linked to its source` (see `offsets` in [the sketch
  definition](#sketch)). On a pattern's curve (an original or a copy) that
  pattern is first freed into plain sketch geometry, with the note `the
  pattern's copies are now plain sketch geometry` (see `patterns` in [the
  sketch definition](#sketch)). A linked Convert to Curve record that uses
  the curve is first unlinked, with a note, so that the next refit does
  not undo the edit ([Linked and edited Convert to
  Curve](#linked-and-edited-convert-to-curve)).
  The same holds for `sketch.extend_to_meet`, `sketch.fillet` and
  `sketch.chamfer`.

### Sketch commands > Sketch Fillet

`sketch.fillet` rounds a corner, or several, with tangent arcs of one
radius (`radius`, a value: a number or an expression). A corner is given
by `a` and `b`, or by `curves` and/or `points` (several corners); giving
both forms is refused.

#### Sketch commands > Sketch Fillet > Rounded rectangles and fillets of several corners

`sketch.fillet` rounds several corners at once with `curves` and/or
`points` in place of `a` and `b`:

- `curves` (lines): every corner where two of them end at one point.
  Construction lines count only among construction lines, so a
  rectangle's construction diagonal does not spoil its corners; a point
  where three or more lines of one kind end is refused; two lines in
  line make no corner. Two lines without a shared end are the corner
  where they meet, as with `a` and `b`. Two lines whose ends are two
  points held together, as Trim leaves them, are a corner too, by the
  rule for arcs' held corners (below); a place where a third of the
  curves ends too, at a point of its own or at one of these two, is left
  out.

- `points`: each a point where exactly two lines of one kind end (the
  drawn ones, else the construction ones), or either of two line ends
  held together with no third curve at either; any other point is refused
  (`p9 is not the corner of two lines or arcs (no curve ends there)`).

```json
{"cmd": "sketch.rectangle", "sketch": "F1", "mode": "two_point",
 "a": [0, 0], "b": [40, 20], "radius": 5}
{"cmd": "sketch.fillet", "sketch": "F1", "curves": ["c1", "c2", "c3", "c4"], "radius": 5}
{"cmd": "sketch.fillet", "sketch": "F1", "points": ["p5", "p7"], "radius": "r1"}
```

The application's 2-Point and Center Rounded Rectangle and Sketch
Fillet's Curves or Corners send these (`app/COMMANDS.md`).

#### Sketch commands > Sketch Fillet > Fillets at corners of arcs

`sketch.fillet` rounds a corner where a circular arc ends together with a
line or with another circular arc, as it rounds two lines. The corner is
the point where the two curves end:

- `a` and `b`: a line and an arc, or two arcs, that end together at one
  point. Curves that end together at both ends (a half disc's line and
  arc, the two arcs of a lens) name no one corner and are refused (`c1
  and c2 end together at p3 and p4: pick the corner point to round`), as
  are curves that do not end together (`c1 and c2 do not end at one
  point: …`).

- `curves`: lines and arcs; every point where two of them end is a
  corner, as for lines (a whole profile of lines and arcs at once).

- `points`: each a point where exactly two lines or arcs of one kind end.

```json
{"cmd": "sketch.fillet", "sketch": "F1", "a": "c5", "b": "c2", "radius": 2}
{"cmd": "sketch.fillet", "sketch": "F1", "points": ["p3"], "radius": 2}
{"cmd": "sketch.fillet", "sketch": "F1", "curves": ["c5", "c2", "c6", "c3"], "radius": 2}
```

The geometry is `core/geom2d/src/fillet.rs` (with unit tests of the
tangent circles), the edit `SketchEdit::fillet_curves` in
`core/sketch/src/modify.rs`. The application's Sketch Fillet takes arcs
and such corner points (`app/COMMANDS.md`).

#### Sketch commands > Sketch Fillet > Sketch Fillet at elliptical arcs

`sketch.fillet` rounds a corner where an elliptical arc ends together
with a line (and with a circular arc, a conic or another elliptical arc),
with the corner selection of [Fillets at corners of
arcs](#fillets-at-corners-of-arcs): `a` and `b` ending together at one
point, `curves` (every point where two of them end), `points` (each
corner on its own). An ellipse trimmed by a line leaves the chord and the
arc over it ending together at both corners: either corner point rounds
that corner alone, both points or both curves in `curves` round both,
and the two curves as `a` and `b` are refused (`… pick the corner point
to round`).

```json
{"cmd": "sketch.fillet", "sketch": "F1", "points": ["p4"], "radius": 2}
{"cmd": "sketch.fillet", "sketch": "F1", "points": ["p3", "p4"], "radius": 2}
```

Tests: `core/model-tests/sketch-curves/src/sketch_rounded_rectangle_867_tests.rs`
(a 40 × 20 rounded rectangle of r 5 fully constrained by width, height,
radius and position, all four arcs following the radius parameter; the
centre variant; Sketch Fillet on a whole rectangle with length dimensions
giving the same, undone in one step; a Center Rectangle with its
diagonal; two corners by their points; the refusals);
`core/model-tests/sketch-curves/src/sketch_fillet_arcs_1192_tests.rs` (a
fully constrained quarter ring: its line–arc corners inside and outside
the arcs' circles by the two curves, a corner by its point and all four
corners at once by curves and by points, fully constrained after the
radius and following its parameter; the two corners of a lens of two arcs
by point, by curves and at once; a corner whose line end is held on the
arc apart from the arc's end, by either point, by curves and as `a` and
`b`; the refusals); `core.model-tests.sketch-curves`
(`sketch_fillet_elliptical_arc_3233_tests.rs`: the trimmed ellipse and
chord rounded at either corner and at both, the ellipse kept and the
joins tangent after the radius and the chord's height change, a radius
that does not fit refused without a change, a trimmed circle's chord
rounded); the unit tests of `core/geom2d/src/fillet.rs` (the fillet on
the ellipse's exact offset, a radius past its curvature has none); the
planar solver tests (`core/solver/tests/planar/ellipse_joins.rs`: a line
and a circular arc tangent at an elliptical
arc's end, the refused pairs).

#### Sketch commands > Sketch Chamfer > Sketch Chamfer at several corners at once

`sketch.chamfer` takes one of two selection forms: `a` and `b`, or
`curves` and/or `points` (together not empty) in their place, as
`sketch.fillet` takes them. Both forms together, `a` or `b` alone, or
neither are refused (`a chamfer takes "a" and "b", or "curves" and/or
"points" (not empty)`).

- The corners are found as `sketch.fillet` finds them (`corners_of`, its
  order too): where two of `curves` end together (construction lines among
  construction lines; a point where three of them end refused; two lines
  in line make no corner), each of `points` where exactly two lines of one
  kind end, and two lines alone without a shared end where they meet. Two
  lines whose ends are two points held together (a point-to-point
  coincident, or one end on the other line), as Trim and imports leave
  them, are a corner too, by either point or by the two lines. A corner
  found twice
  counts once. Only lines: a curve in `curves` that is no line is refused
  (`Sketch Chamfer bevels corners of lines, …`), and so is a corner a
  point finds with an arc or another curve (`a corner of a line and
  another kind of curve cannot be chamfered: …`), a point with no or
  several lines (`p9 is not the corner of two lines (3 curves end
  there)`) and parallel lines.

### Sketch commands > Sketch Chamfer and Fillet keep midpoints

`sketch.chamfer` and `sketch.fillet` trim the lines of each corner and keep
the old corner as a point on both lines (the virtual sharp); a length
dimension of a trimmed line becomes the distance from its far end to that
point. Constraints that hold a trimmed line's whole extent keep meaning
it too (a chamfer of a rectangle whose sides each hold a point at their
middle is not blocked by those points):

- A Midpoint on the line, the line's midpoint named by another constraint
  (`c4:mid` in a coincident, level, plumb or symmetry), an Equal length
  with another line, a Symmetric of the line as a curve (its ends
  mirrored) and an Equal Spacing anchor at the line's middle move to the
  line's **full side**: a new construction line from the line's far end to
  the kept corner, made only when such a constraint is there. Its ends are
  points the sketch has, so the sketch keeps its degrees of freedom and
  solves to the same places: no point moves but the trimmed ends.
  Constraints on the infinite line (a point on it, Horizontal, Parallel,
  an axis) stay on the line.

- A line trimmed at both ends (one corner after another, or all corners
  in one step, by lines or by corner points) has one full side, between
  its two kept corners: the shared corner point stays the full side's
  end. Where a corner's two lines, given as `a` and `b`, end in two points
  held together, Sketch Chamfer replaces them with one new corner point
  (a multi-corner Sketch Chamfer and every Sketch Fillet keep the held
  ends, each on its own curve): a full side
  made at the line's other corner, and a length dimension made a distance
  there, move to the new point.

- A conflict that remains is refused in words: the change and the
  constraints by their kind and what they are on, painted in the view
  ([conflict.rs](../../../sketch/src/conflict.rs) `blocked`, [Sketch
  conflict messages as whole
  messages](#sketch-conflict-messages-as-whole-messages)). A
  fillet of a line and an arc that shortens the line is not blocked by
  an Equal of the line with a line that cannot be shorter: the Equal keeps
  the line's whole side. An Equal blocks a fillet of two lines that meet
  only where they are extended, when the kept corner makes the line's
  whole side longer than the line it is Equal to can be.

#### Sketch commands > Sketch offsets > Deleting a derived offset's whole result

An offset's curves are freed from their source as plain sketch geometry
by `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or
`sketch.convert_projected` (Convert to Unlinked Sketch Geometry) on one
of them, and by `sketch.remove` of the offset by its id (`k6`). An exact
offset's (lines, arcs and circles) curves are deleted one by one, the
record going with its last result. A derived offset (one of a chain with
a spline or an ellipse, `derived` in the record, whose curves the sketch
computes from the source after every solve) has two paths in
`sketch.remove`:

- **All of its curves picked**, each result and each round corner of
  `SketchOffset::made`, with or without the points they use: they go with
  the offset's record in the one command (one undo step), so that nothing
  makes them again when the source or the distance changes. The points
  picked with them go with the curves, unless a curve outside the result
  still uses one, which then stays. What goes with deleted curves goes as
  for any curve (`drop_entities`): their constraints and dimensions (a
  point held on a result with a Coincident stays where it is, free), their
  helper lines. The source, the sketch's other geometry and the other side
  of a Two Sides or Symmetric offset stay; that side is an offset to one
  side from then on (its `pair` goes).

- **A part of it picked** (some of its curves, or only points it
  computes): refused, nothing changes, in words that say how to delete it:
  `… follows offset k6; select all of the offset's curves to delete them
  together, or use Convert to Unlinked Sketch Geometry` (the app shows `A
  curve follows an offset; …`).

### Sketch commands > Sketch blocks

- **What `finish_sketch_block` with `cancel` leaves beside the block:**
  points, curves and texts numbered from the opening on go, a text with the
  values made for it. A curve that the sketch had before and that is not the
  block's stays as it is now, with the points it uses: a line trimmed
  meanwhile (`sketch.trim`) keeps its new end, and both pieces of a line
  trimmed in its middle or broken (`sketch.break`) stay, and so does the arc
  or line of a fillet or chamfer between two such curves
  (`sketch.fillet`, `sketch.chamfer`). A pattern made while
  the block was open goes with its copies; what it copied stays. A constraint
  or dimension between such a new point and the block's geometry stays only
  where the block's geometry did not change, so that the curve is not pulled
  after the block that was put back.

## Sketch Fillet on a mirrored arc

`sketch.fillet` at a corner of a circular arc that a `symmetric` of the
whole curve ties to another arc (as `sketch.mirror` ties a copied arc, or
such a constraint added directly, also one of the ends only) rounds only
the picked corner:

- Before the arc's end moves to the fillet, the symmetry moves to a new
  construction arc along the arc's old extent (its **full side**: the
  same centre and the old ends), as `sketch.trim` and `sketch.extend` do
  ([`whole_full_side`](../../../sketch/src/modify.rs)). The symmetry keeps
  its strength (`radii`, `centres`). So the other arc keeps its ends where
  they were, joined to its neighbours, and its own corners can be rounded
  in turn, by curves or by corner points, one after another in either
  order or all at once.

- Either arc of the pair, and either arc of a line–arc or arc–arc corner,
  is handled; a line's symmetry already moved to the line's full side
  ([Sketch Chamfer and Fillet keep
  midpoints](#sketch-chamfer-and-fillet-keep-midpoints)).

- The old corner stays as a point on the arc's circle. While the arc and
  its full side still share the arc's other end, the full side holds the
  corner there; the point-on-curve that a fillet of an arc otherwise adds
  is left out, as it would repeat that. A fillet at the arc's other end
  adds it, which ties the arc to the full side's circle.

- The sketch solves with no new conflict or repeat and the freedom it had;
  a later dimension change still moves both arcs together. Each fillet is
  one undo step.
