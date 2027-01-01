{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.edit_offset",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.edit_offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.edit_offset.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.edit_offset.json)

## Native command JSON Schema

Changes an offset's distance, side or corners; of an offset to both sides, both sides; its direction turns an offset to one side into a pair and back. Its reference: model\_reference \{"command": "sketch.edit\_offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.edit_offset" ` | Yes |  |  |
| ` offset ` | ` string ` | Yes | The offset (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` corners ` | ` string ` | No | Its corners; left out: as they are | enum: ` ["sharp", "round"] ` |
| ` direction ` | ` string ` | No | one\_side: keeps this side and removes the other; two\_sides or symmetric: of an offset to one side, makes its other side (mitcad#3374); left out: as it is | enum: ` ["one_side", "two_sides", "symmetric"] ` |
| ` distance ` | ` number \| string ` | No | Its distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` distance2 ` | ` number \| string ` | No | The other side's distance (two\_sides); required to make an offset to one side two\_sides: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` flip ` | ` boolean ` | No | To the other side | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.edit_offset",
    "distance": 3,
    "offset": "k8",
    "sketch": "F1"
  },
  {
    "cmd": "sketch.edit_offset",
    "direction": "two_sides",
    "distance2": 5,
    "offset": "k8",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes an offset's distance, side or corners; of an offset to both sides, both sides; its direction turns an offset to one side into a pair and back. Its reference: model_reference {\"command\": \"sketch.edit_offset\"}.",
  "examples": [
    {
      "cmd": "sketch.edit_offset",
      "distance": 3,
      "offset": "k8",
      "sketch": "F1"
    },
    {
      "cmd": "sketch.edit_offset",
      "direction": "two_sides",
      "distance2": 5,
      "offset": "k8",
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.edit_offset"
    },
    "corners": {
      "description": "Its corners; left out: as they are",
      "enum": [
        "sharp",
        "round"
      ],
      "type": "string"
    },
    "direction": {
      "description": "one_side: keeps this side and removes the other; two_sides or symmetric: of an offset to one side, makes its other side (mitcad#3374); left out: as it is",
      "enum": [
        "one_side",
        "two_sides",
        "symmetric"
      ],
      "type": "string"
    },
    "distance": {
      "description": "Its distance: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "distance2": {
      "description": "The other side's distance (two_sides); required to make an offset to one side two_sides: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "flip": {
      "default": false,
      "description": "To the other side",
      "type": "boolean"
    },
    "offset": {
      "description": "The offset (k<n>)",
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
    "offset"
  ],
  "title": "sketch.edit_offset",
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
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value; a negative number is refused: flip the side instead), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are), `direction` (`"one_side"`, `"two_sides"` or `"symmetric"`; left out, as it is), `distance2` (the other side's distance, Two Sides) | the distance changes, `flip` moves the offset to the other side, other `corners` make it again with them; of an offset with a pair, both sides; `direction` turns an offset to one side into a pair and a pair into an offset to one side; the curves keep their ids; when curves vanish or come back at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one; result `made` (the picked side's curves, then the other side's); one undo step; see [Sketch offsets to both sides](#sketch-offsets-to-both-sides) and [Edit Offset between One Side and a pair](#edit-offset-between-one-side-and-a-pair) |

#### Feature definitions > sketch > Offsets of a sketch

  **Offsets made by constraints.**
  - A chain of lines and arcs, or a circle, is offset exactly by
    constraints: the results are ordinary curves, and dragging one drags
    the source along (the distance dimension drives). The construction
    lines across the gap of its arcs and circles are listed as `helpers`
    and go with the results when `sketch.edit_offset` flips the side and
    makes them again.
  - Each solve starts its results where the offset of the source is, so
    that a source moved before the solve (a linked projection that
    followed its face farther than the distance) keeps them on their side,
    and the sketch's own geometry that hangs on a moved point of the
    results (through the curves' shared ends, nothing of it fixed or a
    reference, every such point it reaches moved alike) starts moved with
    it, so that it keeps its side too (a rectangle standing on the
    offset's corner, its height a point distance). A shared corner starts
    where the two offset curves cross, an arc's free ends at the source's
    angles, and each helper across an arc's gap where the solve holds it
    (across the arc's middle, a circle's level with its centre). A helper
    whose end on the source is an end of the source arc itself (`sketch.trim`
    or `sketch.break` cut the source circle where the helper meets it, and
    the shared end replaced the helper's point-on-curve) is not moved to the
    middle: that end stays where the arc ends, the helper's other end goes
    out along the radius through it, and the solve holds it only by the
    arc's end. The trimmed arc keeps what the trim kept, the offset stays
    live.
  - **Free ends stay where they are dragged.** A free end of a result is
    one no corner of the offset (two results' shared point, a round
    corner's arc), no active constraint or driving dimension
    (`offset::held_points`) and no fixing holds: an open chain's first and
    last result ends. The solve counts them free (an arc offset alone has
    2 degrees of freedom). A drag of such an end (`sketch.drag`, or a move
    of the result) stores how far it lies from where the offset of its
    source's end is, in the record's `shifts`: `[{"point": "p10", "by":
    0.1745}]`, an arc's end by an angle in radians (counter-clockwise)
    from its source end's angle, a line's end by millimetres along the
    source line's direction (`offset::OffsetShift`,
    `offset::record_shifts`, called by `SketchEdit::drag_goals`). The seed
    places the result with its source and then applies the shift, so an
    end nobody dragged (none listed) follows its source's end exactly,
    also when the source's span changes with a parameter or a projection
    moves it farther than the distance, and a dragged end keeps its shift.
    The seed sees the source as stored before the solve; when the solve
    itself moves the source (a parameter changed its span), nothing in
    the solve ties a free end to it, so after a solve (not a drag) each
    free end that no curve of the user's joins is placed again from the
    solved source, by its shift, and the sketch is solved once more from
    there when one lay off by more than 1e-7 mm
    (`offset::place_free_ends`, `SketchDef::solve_from`). A drag back onto
    the source's end removes the shift; an offset made again
    (`SketchEdit::settle_offsets`, `sketch.edit_offset`) keeps the shifts
    of its ends. An end a constraint or dimension names is left to them
    and its shift is not used. A new offset has none. Tests:
    `core/sketch/src/offset_free_ends_2277_tests.rs`,
    `core/model-tests/files-designs/src/sketch_offset_free_ends_reported_2277_tests.rs`
    (the reporters' designs, from `MITCAD_MITCAD_REPORTED`).
  - **Tangent corners held.** Where the source curves touch at a corner by
    their definition (fixed curves, a linked projection's, that touch at
    their shared point; curves tangent by a constraint; results of an
    offset whose corner is held so), the solve also holds the results'
    shared corner exactly where the result line touches the result arc,
    or where the two result arcs touch (`offset::tangent_corners`), so the
    profile does not turn there. The sketch's `dof` and
    `fully_constrained` count such a corner as fixed. Free curves that
    only happen to touch are not held. A sketch that cannot be solved says
    what contradicts as it would without the corners held: the held
    tangencies restate what the offsets' own constraints imply, and are
    not counted in the failed solve's explanation.
  - **An independent set** (`offset::independent`): the solve leaves out
    what the held corners imply: the distance dimension of a result line
    that touches a result arc at a held corner (that arc's circle places
    it), also its parallel when it touches one at both ends, and the
    helper length of a result arc that touches the previous result arc at
    a held corner (along the chain from an arc whose own length holds its
    radius; a closed chain of arcs alone keeps its first arc's length
    only, and its arcs and held corners, which close the loop by
    themselves, are the offset's own and not listed). Each helper's end on
    an arc source is held at the arc's middle, on a circle level with the
    centre (a helper something else constrains too is left as it is). An
    exact offset of a tangent chain, and an offset of that offset, then
    has nothing in `redundant` and adds no degrees of freedom. Nothing is
    stored: the definition keeps all of the offset's constraints and
    dimensions (the dimensions show the distance), a design solves this
    way when it is opened, and where a source corner does not touch by its
    definition the line keeps its own constraints. Tests:
    `core/sketch/src/offset_tests.rs`,
    `core/model-tests/sketch-offset/src/sketch_offset_tangent_corners_890_tests.rs`,
    `redundant_constraints_are_grouped_by_their_origin`
    (`core/model-api/src/sketch.rs`).
  - `round` (`"round": true`; left out: false) is Corners: Round of an
    offset made by constraints: at each corner where two of its curves
    meet at an angle (two lines, a line and an arc or two arcs) and the
    chain turns away from the offset, an arc in `corners` about the
    source's corner point (that point is its centre) joins the two
    results, tangent to both; its radius is the distance, so it has no
    dimension of its own and follows Edit Offset. Corners the chain turns
    toward the offset at stay trimmed; tangent joins stay shared. False
    is Sharp: the results meet where they cross. See [Rounded corners of
    offsets](#rounded-corners-of-offsets).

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

#### Sketch commands > Sketch offsets > Sketch offsets to both sides

- `sketch.edit_offset` of an offset with a pair edits both
  (`SketchEdit::edit_offset_sides`): `distance` is the picked offset's,
  `distance2` the other side's (Two Sides; refused for Symmetric: "a
  symmetric offset has one distance for both sides; leave out the
  second"), each left as it is when left out. A Symmetric pair's distance
  is set through either side and is both sides'. `direction`
  (`"two_sides"` or `"symmetric"`) changes the pair: Symmetric gives the
  other side the picked side's parameter, Two Sides gives it a parameter
  of its own (`distance2`, or the value it has). `flip` turns both sides
  round (each is made again on its other side), `corners` applies to both
  (`set_offset_corners`). The edit's `made` lists the picked side's
  curves, then the other side's.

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

- A pair with `"one_side"`: the picked offset is kept and edited by
  `distance` and `flip` as an offset to one side; the other side goes with
  the curves it made and the points only they use, as deleting those
  curves does (an offset of them goes, its curves stay). The kept record
  has no `pair` and no `symmetric`; a Symmetric pair's parameter stays the
  kept side's. `distance2` is refused with it (`distance2 is the other
  side's distance of two_sides only`).

- An offset to one side with `"one_side"` is edited as without
  `direction`.

- Without a pair or a change of direction, `distance` sets the offset's
  own parameter (a number below zero is refused: "the offset distance is
  not negative; flip the side instead"), `flip` makes it again on the
  other side (its helper lines go with the results and are made again),
  and the curves keep their ids; when other curves vanish or come back at
  the new distance the offset is made again, kept curves keeping their ids
  and a curve that comes back getting a new one.

#### Sketch commands > Sketch offsets > Offset's Maintain Source Construction Mode

- Per source curve, after the chain is ordered and what vanishes is left
  out (the record's `curves`, `dropped` and `results`): a result is
  construction when its source curve is and every curve whose offset runs
  on along it (`merged`) is too; a corner arc (`corners`: Corners: Round,
  or a derived offset's round join) when the sources of both results it
  joins are. Exact and derived offsets alike; with `direction`
  `"two_sides"` or `"symmetric"` both records keep it, and
  `sketch.edit_offset` that adds the other side gives the new record the
  first one's.

- Made again (`sketch.edit_offset`, a source change that makes a result
  vanish or come back): a result there before and after (the same id) and
  a corner arc between the same results keep their flag, also one
  `sketch.set_construction` changed; a result that comes back or is new
  takes its sources' flag then. A source's flag changed later does not
  change its results.

#### Sketch commands > Sketch offsets > Offset's Constrain to Source and Geometry Type

- The flag stays through a linked offset made again (`build_again` in
  `core/sketch/src/offset.rs`: a source change of an exact chain,
  `sketch.edit_offset`'s distance, `corners`, `flip` and `direction`): a
  curve made again with its id keeps the flag it had, a new one (a corner
  arc) gets it when every curve of the offset had it (and otherwise what
  `keep_construction` gives it, when on). The other side that
  `sketch.edit_offset` adds to an offset to one side is construction
  geometry when every curve of the first is, and then leaves the
  outline's profiles as they were. This also keeps the flag of results
  set with `sketch.set_construction` after the offset was made. The
  record has no field of its own for it: the entities' flags are saved.

#### Sketch commands > Sketch offsets > An outward offset of the automatic face outline bounds a band

- Not chosen: an offset inward, an offset of part of the loop, a chain
  with a curve the user drew or projected, an offset made again by an
  edit (`sketch.edit_offset`), and an offset whose curves are all
  construction curves (`keep_construction`, `construction`). The other
  side that `sketch.edit_offset` adds to an offset is chosen as
  `sketch.offset` chooses it (`add_other_side`).

#### Sketch commands > Sketch offsets > One sketch dimension label per offset distance

An exact offset (of lines, arcs and circles) holds its distance with a
`line_distance` between each source line and its result and a `length` on
a construction helper across the gap at each arc or circle, all on the
offset's parameter. The definition keeps them all and the solve its
equations; the `sketch` query marks each of these distance dimensions
with `offset_label`:

- `sketch.set_dimension` of a distance dimension sets the offset's
  distance as `sketch.edit_offset` with `distance` does (the offset, every
  one of its distance dimensions and a Symmetric pair's other side follow;
  a negative number is refused as Edit Offset refuses it).

#### Sketch commands > Sketch offsets > Circles tangent to derived offsets

A `tangent` (`sketch.add_constraint`, `a` and `b`, no `at`) between a
circle or an arc of the sketch and a curve a derived offset computes (an
offset of a chain with a spline or an ellipse, the line and arc pieces of
a mixed chain too) holds the circle tangent to the exact offset of the
source curve, not to the fitted spline, and keeps the result linked to
Sketch Offset:

- The circle stays tangent as the source changes, as the distance changes
  (`sketch.edit_offset`), through undo and redo and in the saved design
  (the constraint is the ordinary `tangent`, `{"type": "tangent", "a":
  "c7", "b": "c9"}`).
