{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.remove",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.remove.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.remove.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.remove.json)

## Native command JSON Schema

Removes points, curves, texts, constraints, dimensions, patterns and offsets, with what depends on them. Its reference: model\_reference \{"command": "sketch.remove"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.remove" ` | Yes |  |  |
| ` items ` | ` array ` of (` string `) | Yes | p\<n\>, c\<n\>, t\<n\>, k\<n\> |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` items `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.remove",
    "items": [
      "c4",
      "k6"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes points, curves, texts, constraints, dimensions, patterns and offsets, with what depends on them. Its reference: model_reference {\"command\": \"sketch.remove\"}.",
  "examples": [
    {
      "cmd": "sketch.remove",
      "items": [
        "c4",
        "k6"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.remove"
    },
    "items": {
      "description": "p<n>, c<n>, t<n>, k<n>",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "items"
  ],
  "title": "sketch.remove",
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
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses; constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused, its source goes with the offset (mitcad#361); an offset (`k8`) removed leaves its curves as plain sketch geometry, no longer tied to its source (mitcad#1755, see `offsets` in the sketch definition); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, mitcad#2007, see `patterns` in the sketch definition); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes (mitcad#3182, see [Deleting a projected point a curve uses](#deleting-a-projected-point-a-curve-uses)) |

### Feature definitions > sketch

- `patterns`: copy groups, `{"id": "k5", "type": "circular", "center":
  "p3", "count": 6, "angle": "d4", "entities": ["c2", "p7"], "copies":
  [{"index": [1, 0], "entities": {"c2": "c9", "p7": "p10"}}, …]}` or
  `{"type": "rectangular", "direction": [1, 0], "count": [3, 2], "symmetric":
  [true, false],
  "spacing": ["d5", "d6"], …}`, with `"direction2": [0.5, 0.866]` when its
  second direction is not a quarter turn counter-clockwise from the first
  (mitcad#1969; left out otherwise, and in older files). Each solve binds every copy to its
  original with the pattern's transform (solver constraints `Translated`,
  `Rotated`, `TurnedDirection`, `EqualSize`; not stored as constraints),
  so the copies follow the originals and add no degrees of freedom. Each
  copy is bound through its neighbour instance one step toward the
  originals (mitcad#677), so the solve's cost grows about linearly with
  the copies. Slots
  `patterns[k5].angle`, `.spacing1`, `.spacing2`. A new count regenerates
  the copies, keeping those that stay. A `symmetric` direction (an odd
  count) has the originals at its middle instance: the copies' indices
  count from the end against the direction, and the originals are the
  instance `[count / 2, 0]`. Copies cannot be patterned again or moved on
  their own.
  - **Circular patterns: Symmetric and radial rows** (mitcad#2693, GitHub
    mitcad/Mitcad#766). A circular record may carry `"symmetric": true`
    (an odd `count`: the originals are the instance `[count / 2, 0]`, the
    others turned to both sides, the first and last `angle / 2` from the
    originals for a partial angle; a full turn stays an evenly spaced
    ring) and `"radial_count": 3, "radial_spacing": "d7"` (rows outward:
    the instance `[k, j]` is the k-th turn moved `j` radial spacings
    outward along the line from `center` through the middle of the
    originals' points, turned with it; slot `patterns[k5].radial_spacing`,
    positive). Each key is left out at its default (false, 1, none), so
    older designs read and save as before and keep their placement; an
    older MitCad refuses a design that has one, as an unknown field (no new
    file version). The angle stays signed (negative: clockwise), so a
    flipped direction is a negative angle and an expression-driven angle
    keeps working. An outer row's copy is bound by solver constraints
    `MovedOut` (its first point that no curve keeps at a distance: turned
    and moved outward along the line through the middle of the source's
    points, which follows the originals and the centre) and
    `TurnedVector` (its other points next to that one as the source's
    are), with `TurnedDirection` and `EqualSize` as above, so the copies
    keep the originals' shape and size at every radius and add no
    degrees of freedom. Radial rows need the originals' middle away from
    the centre (refused otherwise: `radial rows need the patterned objects
    away from the center`).
  - **Copies deleted, patterns freed** (mitcad#2007, GitHub
    mitcad/Mitcad#432). `sketch.remove` of a copy (a curve or a point of
    one instance, while its original stays) leaves that instance out:
    its index goes into the record's `skipped` (`"skipped": [[2, 0]]`,
    sorted; left out when none, and in older files; no new file version,
    and an older MitCad refuses a design with one, as an unknown field),
    the pattern makes it
    no more, and the copies of that instance not deleted stay where they
    are as plain sketch geometry. The pattern stays editable:
    `sketch.edit_pattern` keeps each skip while its index is still an
    instance (a smaller count drops the skips past it; a larger one again
    makes that instance anew). Deleting the last copy, every instance
    left out while an original stays (one `sketch.remove` or several),
    removes the pattern as Free Pattern does, in the same command and undo
    step (mitcad#2058, GitHub mitcad/Mitcad#471): the originals stay as
    plain sketch geometry, the edit releases the pattern's spacing or
    angle parameters that nothing else uses, and the `notes` say `the
    pattern was removed with its last copy` (the agents' text: `pattern k5
    was removed with its last copy`). Every sketch edit does this
    (`SketchEdit::sync_patterns`), so a design saved with such a record
    (0.66.0) loses it, with the same note, on the next edit of that
    sketch; opening it changes nothing. Deleting an original still takes
    all its copies. `sketch.trim`, `sketch.extend`, `sketch.fillet` and
    `sketch.chamfer` on a pattern's curve (an original or a copy) first
    free that pattern, as `sketch.remove` of the pattern (`k5`) does, in
    the same undo step (`SketchEdit::free_patterns_of`): the record goes,
    and since the solve bound the copies to their originals without stored
    constraints, every curve keeps its id, shape, shared points and the
    user's constraints; nothing makes the copies again afterwards. The
    command's `notes` say `the pattern's copies are now plain sketch
    geometry` (one for each pattern freed; the agents' text names it,
    `pattern k5's copies are now plain sketch geometry`). Before, a deleted
    or trimmed copy was made again after the edit (a trim left a stray
    piece beside it). Tests:
    `core/model-tests/sketch-patterns/src/sketch_pattern_free_2007_tests.rs`,
    `core/model-tests/sketch-patterns/src/sketch_pattern_last_copy_2058_tests.rs`,
    `core/model-tests/files-designs/src/sketch_pattern_last_copy_reported_2058_tests.rs`
    (a reported design, from `MITCAD_MITCAD_REPORTED`),
    `tools/ui-sketch-pattern-free-test.sh`,
    `app.ui-windows-sketch-pattern-free` and
    `app.ui-macos-sketch-pattern-free`.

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

### Sketch commands > Remove Point on a spline

`sketch.remove_spline_point` (mitcad#2326, `sketch/spline_points.rs`),
the pair of `sketch.insert_spline_point`: `sketch`, `curve` (a `spline`
or a `fitted_spline`), `point` (one of the points it lists). One undo
step, `Remove Spline Point in <sketch>`; the result's `removed` lists the
point and the constraints and dimensions that went with it. The spline
keeps its id. `sketch.remove` of the point does not change: it deletes
every curve that uses the point, the spline too.

## Deleting a projected point a curve uses

`sketch.remove` of a projected point (reference geometry, or a point a
linked projection lists; mitcad#3182, GitHub mitcad/Mitcad#1103) that a
curve of the sketch's own (not projected) uses (its end, its centre or another of its points) does
not take that curve: the point stays as an ordinary point of the curve,
no longer reference geometry, no longer fixed and out of its projection (a
projection with nothing left goes), where it is. Only the projection goes,
with the projected curves that use the point (a projected edge whose end
it is) and the points only those used. The curve stays when it is not
removed itself and none of its other points is (other such projected
points aside); removing the curve too takes the projected point as
before. Constraints and dimensions on the point stay.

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

## A line's or an arc's midpoint as a constraint's point

GitHub mitcad/Mitcad#1049. A constraint's point may be the midpoint of a
line or an arc, written `c<n>:mid` (`"c4:mid"`), without a point entity
there:

- **Where.** Coincident's `point` and `entity`, Horizontal and Vertical of
  two points (`horizontal_points`, `vertical_points`: `a`, `b`) and
  Symmetry's `a` and `b` (as a point: the other one a point or a midpoint
  too). Nothing else takes it: not Midpoint, Equal Spacing (whose `c4`
  anchor stays a line's midpoint or a circle's or arc's centre), Tangent's
  `at`, dimensions, `sketch.set_fixed`, `sketch.remove` or a selection; a
  plain entity id never reads as one.

## Projection Link of projected geometry, and what a projection reused

- A removal (`sketch.remove` and the edits that drop entities) that
  leaves a linked projection with no curve, only points the curves of
  other linked projections of the same kind use (a projection whose line
  was deleted while a later projection's line ends on its corner, as the
  application's Project takes a pick back), hands those points to the
  projection whose curve uses them, which follows them with that curve,
  and the emptied projection goes. A point no other projection's curve
  uses keeps its projection, as before.

## Equal spacing in sketches

`sketch.add_dimension` with `{"type": "spacing", "constraint": "k4"}` adds
the common spacing to an existing equal spacing (measured: its first
interval), `sketch.set_dimension` changes it and `sketch.remove` removes it,
as for any dimension.

## Copy and paste of sketch geometry

Copy, Cut and Paste of sketch geometry (mitcad#788): a query copies
selected points, curves and texts of a sketch as a fragment, and
`sketch.paste` adds a fragment to a sketch, of this design or of another
(the fragment is plain JSON). Cut is a copy and then `sketch.remove` of
the same items.

## Sketch blocks

- **Placing it:** its points and curves (its base point and direction
  line among them) are picked for constraints and dimensions with the
  sketch's own geometry: a coincident of its base point with a corner, a
  distance, an angle of its direction line. A constraint or dimension
  between its own points and curves is refused in words (it keeps its
  block's shape: explode it first, or edit the block); horizontal and
  vertical constraints and distances, which turn or place it, are not its
  own. Trim, Extend, Fillet and Chamfer of its curves are refused the
  same way. Deleting any of its entities deletes the whole instance.
  `sketch.remove` with its id (`k9`) deletes it too. Its curves bound
  profiles and regions as any curves do.
