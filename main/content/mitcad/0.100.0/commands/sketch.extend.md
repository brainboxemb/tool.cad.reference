{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.extend",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.extend.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.extend.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.extend.json)

## Native command JSON Schema

Extends the end of a line or arc nearest a place to the next curve. Result: joined (the point reached). Its reference: model\_reference \{"command": "sketch.extend"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Near the end to extend: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch.extend" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The curve (c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      9,
      0
    ],
    "cmd": "sketch.extend",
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
  "description": "Extends the end of a line or arc nearest a place to the next curve. Result: joined (the point reached). Its reference: model_reference {\"command\": \"sketch.extend\"}.",
  "examples": [
    {
      "at": [
        9,
        0
      ],
      "cmd": "sketch.extend",
      "curve": "c3",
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
    "at": {
      "description": "Near the end to extend: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.extend"
    },
    "curve": {
      "description": "The curve (c<n>)",
      "type": "string"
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
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "curve",
    "at"
  ],
  "title": "sketch.extend",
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
| `sketch.extend` | `curve`, `at` [x, y] (a position only) | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one ([Points that become one](#points-that-become-one)); the solve starts from the sketch as shown, and a `symmetric` of the whole curve keeps holding the curve as it was ([Trim, Extend and Break](#trim-extend-and-break)) |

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

### Sketch-wide behaviour > The work steps of a sketch

- **Changed items.** Items a later command changes stay with the step
  that made them. A `sketch.trim` or `sketch.extend` is a step of its own
  all the same, also when it only shortens or lengthens its `curve`: the
  step names that curve as `changed` (and holds what it made, a piece or
  a constraint, as its own); `sketch.extend_to_meet` names both its
  curves, `sketch.edit_equation_curve` its curve. A changed curve deleted
  later leaves the step that changed it too.

### Sketch commands > Points that become one

Curves are joined only through a shared point (Offset's chains, the
chain selection, the free-end markers); two ends held together by a
point-to-point `coincident` are two ends. So (`sketch/points.rs`):

- `sketch.extend`: when the extension's nearest hit lies on an existing
  point (within the tolerance of the full-turn check), the extended end
  becomes that point: a point of the curve reached first, else any other
  (the lower id), never one of the extended curve. A projected point, or
  one a derived offset computes or a pattern makes, is the model's: the
  end is a new point with a point-to-point `coincident` to it. Elsewhere
  the end point stays: when only the extended curve ends it and it is not
  fixed, projected, computed or a pattern's, it moves onto the curve
  reached and keeps its id, its constraints and its dimensions (the extent
  constraints of the curve, its length, arc length and midpoints, go), and
  a `coincident` holds it on the curve; a dimension on it whose parameter
  is a plain number of its own takes the value it measures after the move,
  one with an expression or a shared parameter keeps its value and holds.
  Any other end is a new point on the curve reached. A hit in the middle
  of a curve (a T junction) is not a split; collinear lines stay two
  lines.

### Sketch commands > Trim, Extend and Break

`sketch.trim`, `sketch.extend` and `sketch.break` change one curve; their
fields, cuts and joins are in their rows above.

#### Sketch commands > Trim, Extend and Break > Starting from the sketch as shown

`sketch.trim`, `sketch.extend`, `sketch.break` and
`sketch.extend_to_meet` first store the positions of the sketch as it
solves at that moment (as shown) in its definition, and the solve after
the edit starts from them. The stored positions are not those shown
after a parameter changes outside the sketch (the Parameters dialog, an
expression of a dimension): the sketch shows its solve with the new
values, while its definition keeps the positions of the last edit. The
edit makes the solve another system (a trimmed circle becomes an arc,
whose radius is its ends' distance from the centre), and from the stored
positions that system could solve to another of the sketch's solutions.
Starting from the shown positions, a click on a circle's cap above a
chord whose ends are held on the circle removes the cap between the
chord's ends, the rest of the circle becomes an arc ending at them, and
the chord and everything else stay where they were shown; one undo
brings the circle back. `sketch.extend_to_meet` stores the positions once
the picks are taken (curves that never meet, or ends that already meet
there, are refused before it): the ends it moves go to the meeting point
as solved, and every other point starts where it is shown.

#### Sketch commands > Trim, Extend and Break > Trim and Extend keep a mirror's copy

Mirror ties a copied line, circle or arc to its original with a
`symmetric` of the two whole curves ([Mirror holds each point
once](#mirror-holds-each-point-once)). `sketch.trim` and
`sketch.extend` change only the curve the command names; the copy stays
where it was:

- A line or an arc that a `symmetric` holds as a whole curve gets a
  **full side**, as Sketch Fillet's ([Sketch Chamfer and Fillet
  keep midpoints](#sketch-chamfer-and-fillet-keep-midpoints)):
  a new construction line or arc on the curve's old ends (and centre),
  which the `symmetric` moves to. The copy keeps every equation it had,
  so nothing new is redundant. A line trimmed at one end, or extended,
  keeps its old end on the line (a point-on-curve `coincident`, left out
  where the sketch holds it there already), so it runs along its full
  side; an arc shares its full side's centre and kept end and so its
  circle. A line or arc trimmed in the middle has one full side, from its
  first piece's start to its second piece's end: the line's pieces stay
  `collinear`, and an arc's pieces need no `equal`, both ends being on the
  full side's circle. An end that `sketch.extend` moves in place leaves a
  new point at the old place for the full side; an arc extended all the
  way round is `equal` to its full side. A `tangent` or `smooth` that
  held the curve's joint at an end it does not keep moves to the curve
  that keeps that end (the full side, or a split's second piece): left on
  the curve it would only repeat itself, the other curve's end being on
  the same circle or line anyway.

- A circle that `sketch.trim` makes an arc keeps what the `symmetric`
  held: the centres' `symmetric` (as Mirror's of points) and, where it held
  the radii, an `equal` with the other curve (a symmetry of an arc and a
  circle is not supported by the solve).

### Sketch commands > Extend to Meet in a sketch

- **Refused in words** (the message names no ids; its detail does for
  agents): one curve picked twice, a curve that is no line or arc, parallel
  lines, lines on one line, a line that misses an arc's circle, arcs
  whose circles do not reach each other or that share a centre, meeting
  points where a curve would shrink to nothing, and ends that already meet
  there. A projected curve or one a derived offset computes is refused as
  for `sketch.extend` (convert it first); a projected one (with the
  `reference` flag or listed by a linked projection) is named in the
  message by its order, `the first picked curve is projected …` or `the
  second …`, since an ordinary curve drawn over a projected one looks the
  same; an offset's or a pattern's curve is first freed, with
  `sketch.trim`'s notes ([Trim, Extend and Break](#trim-extend-and-break)).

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

## Separating a joint

Where the ends of two or more curves are one point (a `coincident`
between two curve ends merged them, a curve was drawn from another's end,
`sketch.extend`, `sketch.trim` or `sketch.break` joined them), the curves
share that point, and nothing but undo would part them.
`sketch.separate_point` parts them again:

```json
{"cmd": "sketch.separate_point", "sketch": "F1", "point": "p3"}
```

| Command | Fields | Effect |
|---|---|---|
| `sketch.separate_point` | `point` (the shared point, or a curve's end that point-to-point `coincident` constraints hold at other curves' ends); `curves` (optional: only these curves get ends of their own) | each curve ending at `point` but the first (in the sketch's order) gets a new end point at the same place, and the point-to-point `coincident` constraints that hold other curves' ends at `point` are removed; with `curves`, only those curves are freed (the others keep the point; naming every curve there frees all but the first) and only the constraints that hold their ends go; result: `made` (the new points), `separated`, `notes`; one undo step (`Separate Joint in Sketch1`) and a work step `separate_point` |

- **What goes where.** A constraint or a dimension on the point goes with
  the end of the first curve of the joint it names (in the joint's
  order): a `tangent` of the second curve with another curve at the point
  goes to the second curve's new end. One that names no curve of the
  joint (a distance to another point, a point on another curve) stays on
  the point, the first curve's end. A `tangent` of two curves of the
  joint stays at the first one's end.

- **The answer.** `separated`: `point`, `freed` (`{curve, point}` for
  each curve that got an end of its own), `released` (the `coincident`
  constraints removed), `moved` and `stayed` (the constraints and
  dimensions on the point that went with a freed curve's end or stayed).
  `notes` say the same in words for the status line ("the joint was
  separated: a curve got an end of its own where the curves met", "a
  constraint or dimension went with the end of the curve it names").

- **Refused** in words for a point where nothing is joined (no other
  curve ends there and no `coincident` holds another curve's end there:
  "nothing is joined at this point"), for a curve in `curves` that does
  not end there, and for a shared point of projected geometry, of an
  offset that follows its source, of a pattern or of a block instance.
  The sketch's axis lines keep the origin and are never freed.

- **Split at Point.** `sketch.break` with `mode` `point` at an end of the
  curve does the same where curves are joined there: `made` is the curve
  and `separated` the answer above. At a free end it is refused: "the
  curve already ends there and nothing is joined there".

- **The joints.** The `sketch` query lists `joints`: each point where the
  ends of two or more curves meet that `sketch.separate_point` separates,
  `{point, curves}` with the curves in the sketch's order (not the points
  of projected geometry, offsets, patterns or blocks, and not the axes'
  origin alone). Sketch mode draws the Coincident symbol at each; its
  selection item is `joint:<point>`, and Delete (the key or the context
  menu) sends `sketch.separate_point`. Separate ends that a `coincident`
  holds show that constraint's own symbol, whose Delete removes it.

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

## Editing curves in a 3D sketch

`sketch3d.trim`, `sketch3d.extend`, `sketch3d.break` and `sketch3d.offset`
edit the lines, arcs, circles, ellipses, elliptical arcs and splines of a 3D
sketch as `sketch.trim`, `sketch.extend`, `sketch.break` and `sketch.offset`
edit a planar one's. Each is one undo step. A refusal says why in words and
changes nothing. Coordinates are the sketch's own, in millimetres.
