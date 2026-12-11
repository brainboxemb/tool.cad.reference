{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.edit_offset",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.edit_offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.edit_offset.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.edit_offset.json)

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
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are) | the distance changes, `flip` moves it to the other side, other `corners` make it again with them (mitcad#1774); the curves keep their ids; when other curves vanish at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one (mitcad#1234) |

### Feature definitions > sketch

- `offsets`: `{"id": "k8", "curves": ["c1", "c4"], "distance": "d6",
  "left": false, "results": ["c10", "c11"], "corners": [{"join": 0,
  "arc": "c12"}], "derived": true}`: the source chain, the distance (slot
  `offsets[k8].distance`, not negative; `left` is the side) and the curves
  made.
  - A chain of lines and arcs, or a circle, is offset exactly by
    constraints: the results are ordinary curves, and dragging one drags
    the source along (the distance dimension drives).
    The construction lines across the gap of its arcs and circles are
    listed as `helpers` (mitcad#358) and go with the results when
    `sketch.edit_offset` flips the side and makes them again. Each solve
    starts its results where the offset of the source is (mitcad#641), so
    that a source moved before the solve (a linked projection that
    followed its face farther than the distance) keeps them on their side,
    and the sketch's own geometry that hangs on a moved point of the
    results (through the curves' shared ends, nothing of it fixed or a
    reference, every such point it reaches moved alike) starts moved with
    it, so that it keeps its side too (mitcad#3554: a rectangle standing on
    the offset's corner, its height a point distance);
    a shared corner starts where the two offset curves cross, an arc's
    free ends at the source's angles, and each helper across an arc's gap
    where the solve holds it (mitcad#890, mitcad#1171: across the arc's
    middle, a circle's level with its centre).
  - **Free ends stay where they are dragged** (mitcad#2277, GitHub
    mitcad/Mitcad#570): a free end of a result is one no corner of the
    offset (two results' shared point, a round corner's arc), no active
    constraint or driving dimension (`offset::held_points`) and no fixing
    holds: an open chain's first and last result ends. The solve counts
    them free (an arc offset alone has 2 degrees of freedom). The seed put
    them back on the source's ends before every solve, so a drag
    (`sketch.drag`, or a move of the result) seemed to do nothing: the
    drag's own solve moved the end, and the next solve (the sketch query
    that shows it, the evaluation after the edit) put it back. Now a drag
    of such an end stores how far it lies from where the offset of its
    source's end is, in the record's `shifts`: `[{"point": "p10", "by":
    0.1745}]`, an arc's end by an angle in radians (counter-clockwise)
    from its source end's angle, a line's end by millimetres along the
    source line's direction (`offset::OffsetShift`,
    `offset::record_shifts`, called by `SketchEdit::drag_goals`). The
    seed places the result with its source as before and then applies
    the shift, so an end nobody dragged (none listed) follows its source's
    end exactly as before, also when the source's span changes with a
    parameter or a projection moves it farther than the distance
    (mitcad#641), and a dragged end keeps its shift. The seed sees the
    source as stored before the solve; when the solve itself moves the
    source (a parameter changed its span), nothing in the solve ties a
    free end to it, so after a solve (not a drag) each free end that no
    curve of the user's joins is placed again from the solved source, by
    its shift, and the sketch is solved once more from there when one lay
    off by more than 1e-7 mm (`offset::place_free_ends`,
    `SketchDef::solve_from`). A drag back onto the
    source's end removes it; an offset made again
    (`SketchEdit::settle_offsets`, `sketch.edit_offset`) keeps the shifts
    of its ends. An end a constraint or dimension names is left to them
    and its shift is not used. A new offset has none. Tests:
    `core/sketch/src/offset_free_ends_2277_tests.rs`,
    `core/model-tests/files-designs/src/sketch_offset_free_ends_reported_2277_tests.rs`
    (the reporter's designs, from `MITCAD_MITCAD_REPORTED`).
  - Where the source curves touch at a corner by their definition (fixed
    curves, a linked projection's, that touch at their shared point;
    curves tangent by a constraint; results of an offset whose corner is
    held so), the solve also holds the results' shared corner where the
    result line touches the result arc, or where the two result arcs
    touch (mitcad#890, `offset::tangent_corners`). The corner was fixed
    only to the second order before: it slid along the line by the square
    root of the solve's rounding (2e-5 mm), the arc ended past the
    touching point and the profile turned there by about 1e-6 rad, so
    that a grid design's offset outlines lost the edges its chamfers name
    and a sweep along them cut its chute into rings after a width change.
    The sketch's `dof` and `fully_constrained` count such a corner as
    fixed. Free curves that only happen to touch are not held. A sketch
    that cannot be solved says what contradicts as it would without the
    corners held: the held tangencies restate what the offsets' own
    constraints imply, and counted in the failed solve's explanation they
    named every constraint of the offsets.
  - **An independent set** (mitcad#1171, `offset::independent`): with its
    corners held, an offset's stored constraints held each tangent corner
    three times (the line at its distance, the arc's radius by its
    helper's length, the tangency), so half of its dimensions were listed
    in `redundant`, and each helper slid along its arc (a degree of
    freedom per arc). The solve now leaves out what the held corners
    imply: the distance dimension of a result line that touches a result
    arc at a held corner (that arc's circle places it), also its parallel
    when it touches one at both ends, and the helper length of a result
    arc that touches the previous result arc at a held corner (along the
    chain from an arc whose own length holds its radius; a closed chain
    of arcs alone keeps its first arc's length only, and its arcs and
    held corners, which close the loop by themselves, are the offset's
    own and not listed). Each helper's end on an arc
    source is held at the arc's middle, on a circle level with the centre
    (a helper something else constrains too is left as it is). An exact
    offset of a tangent chain, and an offset of that offset, then has
    nothing in `redundant` and adds no degrees of freedom. Nothing is
    stored: the definition keeps all of the offset's constraints and
    dimensions (the dimensions show the distance as before), an older
    design solves the same way when it is opened, and where a source
    corner no longer touches by its definition the line keeps its own
    constraints. Tests: `core/sketch/src/offset_tests.rs`,
    `core/model-tests/sketch-offset/src/sketch_offset_tangent_corners_890_tests.rs`,
    `redundant_constraints_are_grouped_by_their_origin`
    (`core/model-api/src/sketch.rs`).
  - `round` (mitcad#1774, `"round": true`; left out: false) is Corners:
    Round of an offset made by constraints: at each corner where two of
    its curves meet at an angle (two lines, a line and an arc or two arcs,
    mitcad#1786) and the chain turns away from the offset, an arc in `corners`
    about the source's corner point (that point is its centre) joins the
    two results, tangent to both; see [Rounded corners of
    offsets](#rounded-corners-of-offsets-and-partly-implied-constraints).
  - A chain with an ellipse, an elliptical arc or a spline is `derived`:
    its curves are computed from the solved source after every solve
    (lines and arcs exactly, an ellipse or spline as a C1 cubic B-spline
    within 1e-4 mm of the exact offset), with round arcs at outer corners
    and trimmed inner corners. `sketch.drag` or `sketch.move` of them
    moves the whole source chain by the same motion. With `"sharp": true`
    (mitcad#3977, mitcad#4014; the `.f3d` import's offsets of chains with
    a spline or an elliptical arc) its
    outer corners are sharp: the offsets on either side run on to where
    they cross, a line's along itself, an arc's round its circle and a
    spline's or an ellipse's straight along its end tangent (the result
    spline takes that straight run as a piece of its own), and `corners`
    is empty.
  - **Points held on a derived offset** (mitcad#2278, GitHub
    mitcad/Mitcad#569): of the constraints and dimensions, only a
    `coincident` of a point of the sketch (not one the offset computes)
    with what a derived offset computes refers to it, and it holds the
    point on the exact offset of the source curve, `S(t) + d n(t)` (`n`
    the source's unit normal on the offset's side, `d` the distance,
    read for every solve as a known value), solved with the source in
    the same solve, never on the fitted spline:
    - on a result curve, `t` free within what is kept of that source
      curve (the part the point is on: what is cut where the offset meets
      a neighbour's, and stretches that fold over or vanish, are left
      out; `t` stays in that part as the source moves);
    - at a result's end where nothing follows it (the outer end of an
      open chain or of an open outline, after what is cut and dropped), at
      a round corner arc's end, or where two results join smoothly: `t` at
      that end of the source curve (the result's own point moves there
      after the solve, so a line ending there closes a profile with the
      offset);
    - on a round corner arc: at the distance from the source's corner
      point, between the two curves' offset directions there (within the
      arc);
    - at a result arc's or a corner arc's centre: at the source arc's
      centre or the source's corner point.
    This applies to the line and arc pieces of a mixed chain too. A
    `coincident` at a trimmed inner corner (where two results cross and
    are cut, which moves along both as the source changes) is refused in
    words, as are an inner control point of a result spline, a computed
    point on a curve of the sketch, and every other constraint and
    dimension on them but a `tangent` of a circle or an arc (mitcad#3847,
    see [Circles tangent to derived offsets](#circles-tangent-to-derived-offsets-mitcad3847))
    and a `perpendicular` of a line of the sketch with one of their curves
    ([Perpendicular to a spline](#perpendicular-to-a-spline-mitcad3902))
    ("… is computed from an offset of a spline or an ellipse: it takes
    only a Coincident of a point of the sketch (on its curve or at its
    end), a Tangent of a circle or an arc to its curve and a Perpendicular
    of a line of the sketch; constrain its source for the rest"). A drawing
    tool given one of their points (`sketch.add_line`'s `start`, a
    rectangle's corner, and every other point input) makes a new point
    there held to it by such a `coincident`, instead of sharing the
    computed point. Every solve starts a held point where its hold puts it
    with the sources as they are (unless it is fixed or a fixed curve's),
    so that a new `coincident` moves the point onto the offset and leaves
    the source where it is: a source pulled toward a point far from its
    offset could change the offset's shape until it no longer fitted (an
    ellipse stretched until its offset folded over). A drag of the held
    point moves it along the offset; a
    drag of the offset's own curves still moves the source. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_points_2278_tests.rs`,
    `core/sketch/src/offset_hold_2278_tests.rs`,
    `core/solver/tests/planar/offset_points.rs`,
    `tools/ui-sketch-offset-points-test.sh`.
    A chain is closed by a shared point only, not by ends that lie at the
    same place (mitcad#360), when it is made and at every later solve; a
    curve of it is not removed alone (mitcad#361): removing the offset
    leaves its curves as plain geometry (below).
  - The distance changes only in `sketch.edit_offset`. The source's
    constraints apply (a fixed source holds its offset). A copy
    (`sketch.move` with `copy`) is an ordinary curve that no longer
    follows the source. Each corner's kind is fixed when the offset is
    made: an edit that would change it is refused (as .f3d offsets fail
    likewise), but for the curves that vanish (below).
  - **Freed from the source** (mitcad#1755, GitHub mitcad/Mitcad#314):
    `sketch.trim`, `sketch.extend`, `sketch.fillet` and `sketch.chamfer`
    on a curve an offset made (a result or a corner arc, of either kind),
    `sketch.convert_projected` with one of them, and `sketch.remove` of the
    offset (`k8`) first turn all of that offset's curves into plain sketch
    geometry, in the same undo step (`SketchEdit::free_offset`): the
    record goes, with what tied the curves to the source (each line's
    `parallel` and `line_distance`, the helper lines with their points,
    constraints and length dimensions); a result arc or circle about its
    source's centre gets a centre point of its own at the same place (an
    offset of these curves goes round the new one too); the curves keep
    their ids, shapes, shared points and the user's constraints, and a
    tangent corner the solve held (`offset::tangent_corners`, above) becomes a
    `tangent` constraint between them. The source is not changed. Nothing
    makes the curves again afterwards: a trimmed curve stays cut when the
    source changes, the distance's parameter is set elsewhere or the
    design is recomputed. The command's `notes` say `the offset is no
    longer linked to its source` (one for each offset freed; the agents'
    text names it, `offset k8 is no longer linked to its source`).
    Before, Trim on an exact offset's arc was cut at its helper line too,
    a trimmed result could be made again whole from the record when the
    curves that vanish changed, a derived offset's curve was refused, and
    deleting the offset left its curves tied to the source.
    Tests: `core/model-tests/sketch-offset/src/sketch_offset_free_1755_tests.rs`,
    `tools/ui-sketch-offset-trim-test.sh` and
    `app.ui-windows-sketch-offset-trim`.
  - **What vanishes is left out** (mitcad#1234, both kinds,
    `offset::trim`): an arc whose offset radius is not above zero (1e-7
    of the chain's size), a curve of another kind whose offset folds over
    (the distance passes its radius of curvature), and then, again until
    none is left, a curve whose offset turns inside out because its
    neighbors' offsets cross beyond it (a loop on the source's side).
    The offsets of the curves on either side are cut or run on (lines
    along themselves, arcs round their circles) to where they cross, so
    the overlap on the source's side is trimmed away and the outer
    outline is kept: a hexagon with 2 mm corner arcs offset 2 mm or more
    inward is a sharp hexagon. The record lists those source curves in
    `dropped` (`"dropped": ["c4", "c7"]`, left out when empty); `results`
    are those of the others in chain order, and the corners of a derived
    offset count their `join` between the results. An offset made by
    constraints joins the two results across a curve that vanished at a
    shared point (a coincidence) where their offset curves cross, which
    the results' own constraints place, so it stays fully constrained
    when its source is. An open chain keeps its free ends. It fails,
    naming the curve, where the curves on either side do not meet
    (`c2 vanishes at this distance, and the offsets of c1 and c3 on either
    side do not meet`: a slot offset inward past its arcs' radius, whose
    sides are parallel), where every curve (of a closed chain, all but
    one) vanishes, and where the point they meet at lies nearer than the
    distance to a curve that folds over (only part of it would vanish:
    `the offset is larger than c2's radius of curvature on that side`).
    The command's result has `notes` (not `warnings`): `corner arcs c4
    and c7 vanish at this distance`, which the panel's preview shows as
    information.
  - **Curves that fold over in places** (mitcad#1938, derived offsets,
    `offset::split_folds`): a spline, ellipse or elliptical arc whose
    radius of curvature on the offset's side is smaller than the distance
    only in places (a tight bend of a short imported piece, an ellipse's
    ends) is cut there: the stretches whose offset folds over vanish, and
    the parts on either side meet where their offsets cross, or vanish in
    turn when their offsets lie in the overlap, as whole curves do. What is
    left of the curve is still its one result, a spline with a corner (a
    triple knot) where its parts meet; a single closed curve so cut is
    trimmed as a closed chain of its parts (an ellipse offset inward past
    the radius at its ends is a lens). The offset fails only when nothing
    is left, or where the parts of one curve fall into different outlines
    (`the offset of a curve whose radius of curvature is smaller than the
    distance falls apart where it folds over`), or a fold ends an open
    chain, where nothing trims it.
  - **What vanishes changes**: when an edit leaves other curves vanishing
    at the distance (`sketch.edit_offset` with a distance, or any edit
    that moves or resizes the source), the offset is made again with the
    curves it needs (`SketchEdit::settle_offsets`; an offset made by
    constraints at once from the source's stored places on a distance
    edit, so that it never solves in a shape that no longer fits). The
    result of a source curve that has one before and after keeps its id,
    so constraints, dimensions and profile regions that name it keep
    working; a curve that comes back gets a new id. The user's
    constraints and dimensions on the results move onto the points made
    again in the same place of their curves; one on a result that
    vanishes is removed (`removed`) with a warning, `k12 is removed: it
    was on c30, which vanishes at this distance`. This replaces "an
    offset fails when its topology would change" for this case.
  - **Outside the sketch**: when a parameter set elsewhere (the
    parameters table, an expression) or a linked projection that follows
    its source at a recompute changes what vanishes, the sketch's
    evaluation makes the offsets again the same way
    (`offset::retrim_for_evaluation`, from the evaluation's solve, or a
    solve of the sources without the offsets' curves when the stale
    offsets do not solve): kept results keep their ids, so the profile
    regions and the features made from them follow. The evaluation's
    output carries that definition with the stored one it was made from
    (`SketchOutput::retrimmed`); the `sketch` query shows it and the next
    edit of the sketch starts from it and stores it. The notes become the
    feature's information (`infos`) and the warnings its warnings. While
    the stored definition is the one it was made from, an evaluation
    makes it again the same way, with the same ids.
  - **Loops away from the joins**: where two neighbors' offsets do not
    meet, and after the joins are trimmed, a curve whose offset lies
    wholly nearer the source than the distance (sampled inside its range:
    the overlap on the source's side) is left out too, and the curves on
    either side meet instead; for example the walls of a neck narrower
    than twice the distance, whose offsets pass each other, so that the
    sides on either side of the neck meet at a sharp corner. When nothing
    would be left (a slot's two sides) the offset fails as above.
    Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_vanishing_1234_tests.rs`,
    `tools/ui-sketch-offset-vanishing-test.sh` and
    `app.ui-windows-sketch-offset-vanishing`.
  - **Lines on one line** (mitcad#1244, both kinds): two lines whose
    offsets lie on one line, running the same way, across what vanished
    (a narrow notch in a straight side that the offset closes) are one
    result, that of the first along the chain: the later line is listed in
    `dropped` and in `merged` with the line it runs on along
    (`"merged": [{"curve": "c13", "into": "c1"}]`, left out when empty),
    and the result runs on to where the curve after the later line meets
    it (at an open chain's end, to the later line's end). The result is
    held by the first line's constraints, so the sketch stays fully
    constrained. The note says `c13's offset runs on along c1's at this
    distance`.
  - **Several outlines** (mitcad#1244, closed chains, both kinds): across
    a waist narrower than twice the distance between two wider parts, the
    offsets of the curves on either side of the waist do not meet; where
    each meets the offset of a curve on the other side of the waist
    instead (on one line, or crossing no nearer any curve than the
    distance), the outline falls into two there, and so on for each such
    waist. The one record keeps all of them: `results` stay in the
    source's chain order (with the ids of their source curves as above),
    and `outlines` lists the results of each closed outline in order
    (`"outlines": [["c20", "c21", "c24", "c25"], ["c22", "c23", "c26",
    "c27"]]`, left out for one outline or an open chain, whose results
    follow each other in `results`' order). Each outline is joined at
    shared points like a single one, so each is fully constrained when its
    source is; a derived offset's corner arcs count their `join` by the
    result before them in `results`. The note says `the offset falls into
    2 outlines at this distance`. A dog-bone offset inward past its waist
    is two outlines, each wall on either side of the waist running on
    along the one across it. Where no such pairing is found the offset
    fails as before, or, made by constraints where no arc collapses, is
    made as before with its curves crossing. An open chain falls into parts
    since mitcad#1246 (below).
  - **Offsets of offsets** (mitcad#1244): when an offset made by
    constraints is made again (its distance edited, its source changed,
    or at an evaluation), the offsets of its results, and theirs, are made
    again after it from its new results, with their ids, distances and
    sides and the user's constraints as above: an offset of all of its
    results takes all of the new ones (those that come back too), an
    offset of some keeps those that are kept (a result whose source now
    runs on along another's becomes that one's) and notes the others
    (`offset k9 is made again without c31, which vanishes at this
    distance`); one whose curves all vanish is removed with a warning.
    An offset of an offset whose middle arc vanishes is no longer refused
    by the definition check.
  - The record's `merged` and `outlines` are new in mitcad#1244 and left
    out when empty: designs saved before read and solve as before, and a
    design with them is saved and read back the same
    (`a_dog_bone_offset_inward_past_its_waist_falls_into_two_outlines`).
    Tests: `core/model-tests/sketch-offset/src/sketch_offset_outlines_1244_tests.rs`.
  - **Open parts, arcs on one circle, crossing walls, parts too small**
    (mitcad#1246, both kinds, `offset::trim`):
    - An open chain falls into parts as a closed one does (a waist whose
      sides meet across it), and where the offsets on either side of what
      vanished do not meet at all and no such pairing is found, it ends on
      both sides, each part keeping its own end there, when those ends lie
      no nearer any curve than the distance (else it fails as before). The
      record lists every part in `outlines` and the last result of each
      open one in `ends` (`"ends": ["c24", "c29"]`, left out when empty);
      an outline whose last result is not in `ends` closes on its first.
      An open dog-bone (a dog-bone outline without one wall of its waist)
      offset inward past its waist is two open parts. As for any open
      chain, each part's two free ends slide along their curves (two
      degrees of freedom per part); the rest is held as above.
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
      past the crossing lies nearer the source than the distance (the walls
      of a tapered waist, whose offsets cross on the source's side; an
      outline that merely crosses itself is left as it is), the
      outline is split there as across a waist: the first runs into the
      crossing and on along the second, and the curve before the second
      goes on to the one after the first; the loop between is then
      trimmed as above. A dog-bone whose waist is a trapezoid, offset
      inward past its narrow end, is two outlines with no crossing curves.
    - An outline left with one curve that cannot close, or what is left of
      a part between two neighbours whose offsets do not meet, which cannot
      close on its own while the curves on either side of it meet (a lobe
      narrower than twice the distance beyond a waist that vanished), is
      left out when anything else is left; it is listed in `dropped`, and
      the note says `the offset leaves out c5, a part too small for this
      distance`.
    - The record's `ends` is new and left out when empty: designs saved
      before read and solve as before.
    Tests: `core/model-tests/sketch-offset/src/sketch_offset_open_parts_1246_tests.rs`.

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

## An outward offset of the automatic face outline bounds a band

The outside is told by the loop's direction: the offset runs to the right
of the chain's direction (a positive distance), which is the outside when
the loop runs counter-clockwise (its signed area, from points along its
solved curves, is positive). Only the loop the offset was made of is
chosen: the outline's other curves (the circles of bosses on the face,
another loop) stay automatic, and a shape the user draws across them stays
one profile. Not chosen: an offset inward, an offset of part of the loop,
a chain with a curve the user drew or projected, and an offset made again
by an edit (`sketch.edit_offset`). Designs saved before keep their
offsets without the choice, so their profiles and the bodies made from
them stay as they were; Profile Boundary turns the choice off or on by
hand.

## Sketch offsets to both sides: Two Sides and Symmetric

`sketch.edit_offset` of an offset with a pair edits both
(`SketchEdit::edit_offset_sides`): `distance` is the picked offset's,
`distance2` the other side's (Two Sides; refused for Symmetric), each left
as it is when left out. A Symmetric pair's distance is set through either
side and is both sides'. `direction` (`"two_sides"` or `"symmetric"`)
changes the pair: Symmetric gives the other side the picked side's
parameter, Two Sides gives it a parameter of its own (`distance2`, or the
value it has). `flip` turns both sides round (each is made again on its
other side), `corners` applies to both (`set_offset_corners`). The edit's
`made` lists the picked side's curves, then the other side's. An offset
without a pair refuses `distance2` without `direction` (`the offset runs to
one side only`); `direction` turns an offset to one side into a pair and a
pair into One Side (mitcad#3374, below). A record made again
(`remake_offset`, `build_again`) keeps its `pair` and `symmetric`. When
one side is removed or freed from its source (`sketch.remove` of it, Trim,
Convert to Unlinked Sketch Geometry), the edit's finish unlinks the other
(`SketchEdit::unpair_gone`): it is an offset to one side. Designs written
before have no `pair` and open as they were.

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

- A pair with `"one_side"`: the picked offset is kept and edited by
  `distance` and `flip` as an offset to one side; the other side goes with
  the curves it made and the points only they use, as deleting those
  curves does (an offset of them goes, its curves stay). The kept record
  has no `pair` and no `symmetric`; a Symmetric pair's parameter stays the
  kept side's. `distance2` is refused with it (`distance2 is the other
  side's distance of two_sides only`).

- An offset to one side with `"one_side"` is edited as without
  `direction`.

## One sketch dimension label per offset distance

`sketch.set_dimension` of a distance dimension sets the offset's distance
as `sketch.edit_offset` with `distance` does (the offset, every one of its
distance dimensions and a Symmetric pair's other side follow; a negative
number is refused as Edit Offset refuses it). The app draws one label per
`offset` in sketch mode and with Show Dimensions
([app/COMMANDS.md](../../../app/COMMANDS.md#one-sketch-dimension-label-per-offset-distance-mitcad3468)).

## Offset across a Coincident at a projected end

- `sketch.offset` (explicit curves in either order), Chain Selection in
  the application (`chainOf`, which reads the same map), the offset's
  solve after a change of the source and `sketch.edit_offset` all use
  that map, so the drawn line and the projected curve offset as one
  chain and their copies meet at the corner. One undo removes the offset.

## Circles tangent to derived offsets

GitHub mitcad/Mitcad#1339. A `tangent` (`sketch.add_constraint`, `a` and
`b`, no `at`) between a circle or an arc of the sketch and a curve a
derived offset computes (an offset of a chain with a spline or an
ellipse, the line and arc pieces of a mixed chain too) holds the circle
tangent to the exact offset of the source curve, not to the fitted
spline, and keeps the result linked to Sketch Offset:

- The circle stays tangent as the source changes, as the distance changes
  (`sketch.edit_offset`), through undo and redo and in the saved design
  (the constraint is the ordinary `tangent`, `{"type": "tangent", "a":
  "c7", "b": "c9"}`).

## Offset's Maintain Source Construction Mode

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
  vanish or come back, mitcad#1234): a result there before and after (the
  same id) and a corner arc between the same results keep their flag, also
  one `sketch.set_construction` changed; a result that comes back or is
  new takes its sources' flag then. A source's flag changed later does not
  change its results.

## Offset's Constrain to Source and Geometry Type

- The flag stays through a linked offset made again
  (`build_again` in `core/sketch/src/offset.rs`: a source change of an
  exact chain, `sketch.edit_offset`'s distance, `corners`, `flip` and
  `direction`): a curve made again with its id keeps the flag it had, a
  new one (a corner arc) gets it when every curve of the offset had it
  (and otherwise what `keep_construction` gives it, when on).
  The other side that `sketch.edit_offset` adds to an offset to one side
  (mitcad#3374) is construction geometry when every curve of the first is,
  and then leaves the outline's profiles as they were. This also keeps
  the flag of results set with `sketch.set_construction` after the offset
  was made. The record itself has no field of its own for it: the
  entities' flags are saved as before.
