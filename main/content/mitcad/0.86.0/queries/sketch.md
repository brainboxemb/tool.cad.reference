{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sketch.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sketch.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `sketch` | `uid` | see [Sketch commands](#sketch-commands) |

Tutorial pages read the design

| `query` | Fields | Answer |
|---|---|---|
| `sketch` | `name` (optional: a sketch's name or uid; the open sketch when left out) | `uid`, `name`, `open`, `plane` (as the sketch's definition has it), `origin` and `normal` (its frame in the design, null when it did not evaluate), `solved`, `error`, `dof`, `fully_constrained` (true when it solved with no degree of freedom left), `dimensions` (`id`, `type`, `value` in mm or radians, `driven`, `parameter`, `active` false for an inactive one), `curves` (the curves that make profiles, counted by type), `construction_curves`, `profiles` (each region's `area`, `centroid`, `perimeter`) |

### Feature definitions > sketch

- `projections`: linked projections, `{"source": "<edge, face or
  vertex>", "body": "F2.b0", "entities": ["p7", "p8", "c9", …]}`; the entities
  follow the source when the model changes (`sketch.project`). The stored
  positions are those of the last edit of the sketch; the evaluation moves
  them (a large move in steps), the `sketch` query shows them moved and the
  next edit stores them. Geometry constrained to them keeps the side it
  has in the stored sketch, whatever the size of the move (mitcad#1047):
  the solve takes every orientation choice where the stored positions
  have the geometry (the side of a `point_line_distance`, `line_distance`
  or `tangent_distance`, of an offset's distances and of a tangency, an
  angle's quadrant) and starts from the moved projection, so that a point
  0.5 mm from a projected edge that moved 0.5 mm toward it follows the
  edge instead of ending up on its other side. The
  entities are listed as `sketch.project` makes them, each curve after
  its points (a line's start and end in the source's direction, an arc's
  centre, start and end); a circle keeps its `start_angle` (an import's
  seam) when it follows. Each entity follows the source's current curve
  of its kind most like it (its points and sizes; in the order the kernel
  lists them when that is as good), so a projection may hold only some of
  its source's curves (mitcad#232); an entity that finds none keeps its
  last geometry and the sketch has a warning (as does a projection whose
  source is gone). An entity the same as another of its projection follows
  the same curve. `"section": true` marks section curves: where the
  sketch's plane cuts the source face, or the points where it crosses
  the source edge or another sketch's curve (mitcad#736, mitcad#998;
  [Section curves in sketches](commands-2.md#section-curves-in-sketches)).
  `"outline": true` marks a face's outline: its entities follow the face
  as the sketch's normal sees it, its silhouettes included (mitcad#1265;
  [Projecting a curved face](#projecting-a-curved-face)).
  `"chain": ["E{…}", …]` (an
  import's, mitcad#389): the edges the source edge continues into, in
  order; the entities are one curve, the projection of the edges joined
  end to end into one B-spline (exactly, a line raised to the splines'
  degree; a curve the model splits into pieces, such as a thread's helix
  of an edge per turn). A piece gone, or pieces that no longer meet
  within 1e-4 mm, lose the source. `"part": [a, b]` (an import's,
  mitcad#2921): the part of the source's curve (or of the chain's joined
  curve) the entities follow
  ([Projections of a part of an edge](#projections-of-a-part-of-an-edge-mitcad2921)).
  `"after": "F7"` (an import's,
  mitcad#998; with `body` and a face, edge or vertex as `source`): the
  source as the earlier feature F7 left the body (the shape the last
  feature up to and including F7 set), not as the features after it
  changed it before the sketch, as FreeCAD's external geometry names an
  element of a feature's own shape; a body no feature up to F7 set loses
  the source, and F7 must come before the sketch.
  `"automatic": true` marks the face's outline the sketch got when it was
  made (mitcad#2197); its `"boundaries": ["c12", …]` are the outline's
  curves chosen to bound profiles as own curves (mitcad#2551, [Profile
  Boundary](#profile-boundary-mitcad2551)).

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

### Feature definitions > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch (mitcad#199), the same in a preview and in the feature:

- A sketch whose plane is a planar body face also uses that face's named
  boundary edges in the arrangement (mitcad#1138). They are transient
  profile geometry, not sketch entities or projections. A line across the
  face splits it; an octagon inside a circular face adds the region between
  them. Construction curves do not split profiles, face holes stay holes,
  and closed sketch regions outside the face remain selectable.
  Such regions carry `"face_bounded": true` in `profiles` and the `sketch`
  query's `regions`. Their keys use `b{<edge>}` for a boundary curve, for
  example `r{b{E{F2:end(r{c2})|F2:side(c2)}}}`. A one-sided open edge
  constructed from a sketch profile instead uses
  `b{O{<source profile face>|<source segment>}}`, for example
  `b{O{F2:patch(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})|c1[c4,c2]}}`
  (mitcad#1142). This names the actual source profile segment in its
  creating face's namespace; a profile Patch accepts regions of one
  sketch only. It is not an edge index, a coordinate-derived identity or
  a fictitious pair of adjacent faces. Existing `b{E{...}}` names do not
  change. Intersection ends use the
  same curve names; face edges in a hole also participate in the region's
  key. These are ordinary profile references accepted by Extrude, Revolve
  and the other profile consumers, including previews and joins or cuts.
  Boundaries follow the supporting body on recompute. Redefining the
  sketch onto another plane, or offsetting it off its face, removes them;
  a feature using one then reports `has no profile`, rather than falling
  back to a remaining region sharing only a sketch curve. Source-profile
  boundary provenance follows explicit operation history and survives
  stored results and save/reopen. Ordinary face and edge selections keep
  their existing names; `O{...}` is a profile-boundary reference only.
  A boundary without a usable named edge or unambiguous source-profile
  provenance retains the sketch's own regions and reports a warning that
  face-bounded profiles are unavailable. History that merges distinct
  provenance references or splits one into ambiguous boundary pieces is
  diagnosed rather than numbered by geometry.
  A reference whose key has no boundary curve and is not one of these
  regions (a region of the sketch's own curves that the face's edges cut:
  a design saved before they bounded profiles, or a face that changed
  under the sketch) means the region the sketch's curves bound by
  themselves: it is found exactly, without a warning, not as the
  face-bounded piece most like it (mitcad#1182).

- The `profile` query (`sketch`, `region`) gives the region a reference
  means now: `sketch`, `region` (its current key: the same key, or the main
  region found when the sketch changed), `regions` (the current keys of
  every region it means, the main one first: more than one when a change
  split it), `exact` (the key is the region's own); null when no region
  shares a curve with it. `profile_shape` (the bridge) draws all of them.

#### Commands > Timeline and parameters > Feature names are not unique

A field that takes a feature by uid or name (a script's `feature` and
`sketch` expectations, `export_sketch`'s `sketch`, the `joint` of
`drive_joint` (also previewed), `add_motion_link`, `add_motion_study`,
`edit_motion_study`, `set_study_key` and `remove_study_key`, the
`profiles` query's `sketch`) reads it so:

- the uid of an existing feature is that feature;

- a name one feature has is that feature (a field of one kind then says
  when it is not of that kind: `Holder is not a joint`);

- a name several features have is refused with their uids and kinds,
  `Holder names several features: F1 (sketch), F2 (extrude); give the
  uid`, unless the field takes only one kind and exactly one of them is
  of that kind: a `sketch` field and one sketch named Holder find that
  sketch.

## Scripts

A spline in a query's answer (`degree`, `control`, `weights`, `knots`, as
the `sketch` and `plane_geometry` queries give a curve) is compared by
where it runs with `"runs"` in its expected geometry (mitcad#1669):
`{"geometry": {"runs": {"ends": [[52, 6], [68, 6]], "through": [[60, 10]],
"length": 18.5459}}}`: its two ends in either order, points it passes
through (the nearest point of the curve) and its length, each within the
`"runs"` object's own `"tolerance"` in millimetres (default 1e-6), not the
expectation's relative one. A spline the kernel approximates (where two
surfaces cross) has other control points, knots and parameters on another
platform along the same path, so an expectation names where it runs
instead of pinning those (`cli.plane_geometry_bodies`). Lines, circles,
arcs and vertices are compared by their values as before.

## Sketch commands

Ids are given out by two counters per sketch (mitcad#1269): points,
curves and texts share one numbering (`p3`, `c4` and `t5` are three
different entities, and `"p4"` names nothing when 4 is the curve `c4`),
constraints, dimensions, patterns and offsets another (`k6`). Take the ids
from a command's result (`entities`, `made`, `constraints`, `dimensions`,
in the order they were made) or from the `sketch` query; never predict
the ids a command will make. In one `model_command` array, a later entry
takes an earlier entry's ids from its result by name, `{"ref":
"l1.end"}` ([References between the entries of a command
array](commands-2.md#references-between-the-entries-of-a-command-array-mitcad1897)). A
point id that names a curve is refused saying so. A sketch
definition (`add_feature`, `edit_feature`, a file) in which two of them
have the same number is refused naming both, `entity c1 has the id number
of p1: curves, points and texts share one numbering`; the first one keeps
the number (mitcad#1485).

Results of editing commands: `entities` (new points and curves),
`constraints`, `dimensions` (new ids), `parameters` (created), `texts`,
`removed` (when anything was removed), `made` (the main curves the tool
made, in order) and `status` (as the `sketch` query: `dof`,
`fully_constrained`, `redundant`, `conflicts`). A drawing command's
result also has `inputs` (mitcad#1897): each point input field with the
point at it as written (`{"start": "p3", "through": null, "end": "p4"}`;
`null` where the command makes no point of its own; a spline's `points`
as a list; a centre-mode arc's `end`, a direction, is the end point the
arc made on its side, mitcad#3713), and with expression coordinates `coordinates`, see [Point
coordinates as expressions](commands-2.md#point-coordinates-as-expressions-mitcad1897).

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, `{"face": …, "body": …}` or a curved face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on cylindrical and conical faces](#sketches-on-cylindrical-and-conical-faces)), `frame`, `name` (optional), `occurrence` and `context` (optional: a plane of another component, see [Geometry of other components](commands-2.md#geometry-of-other-components)), `upright` (default false; see [An upright sketch frame](#an-upright-sketch-frame)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) | result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected) |
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, mitcad#1897), `fixed` | |
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side; mitcad#1393) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint; `made`: the line |
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle, mitcad#1269); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](commands-2.md#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` (mitcad#1269) | tangent constraints for the tangent modes |
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc, mitcad#3713), `tangent` (`from`: an end point of a curve, `end`), `normal` (`from`: an end point of a line or a circular arc, `end`: the arc leaves `from` square to that curve, toward the side `toward` is on, a position [x, y], else the side `end` is on; mitcad#1393, mitcad#1608); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` (mitcad#1269) | `tangent` adds a tangent constraint; `normal` holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to |
| `sketch.polygon` | `center`, `vertex` (point inputs, mitcad#1269: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size; mitcad#303): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). Polygons stored earlier keep their constraints |
| `sketch.slot` | `mode`: `center_to_center` (`a`, `b`), `center_point` (`center`, `end`: an end's centre), `arc` (`center`, `start`, `end`: the direction of the far end, a position [x, y] only); `width`; the other points are point inputs: an existing point is that end arc's centre, the slot's middle (held at its centre line's middle) or the arc slot's centre (mitcad#1269); `construction` (bool, default false: the outline is construction geometry too, mitcad#3321) | two end arcs, two tangent sides, a construction centre line or arc with the arc centres at its ends, equal end arcs |
| `sketch.ellipse` | `center` (point input), `major` (end of the major axis; a point input, mitcad#1269), `minor_radius`, `start` and `end` (point inputs; an elliptical arc), `construction` | |
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional, mitcad#783), `tangents` (optional, mitcad#2627), `construction` | without `degree` a cubic through the points; with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)) |
| `sketch.conic` | `start`, `end`, `apex` (point inputs: the ends and the shoulder), `rho` (optional, 0.5: a number between 0 and 1, a parameter's name or an expression), `construction` | a conic whose end tangents meet at `apex`; `made` is the conic; refused in words for `rho` outside (0, 1), two of the points at one place and `apex` on the line through the ends; see [Conic curves in a sketch](#conic-curves-in-a-sketch-mitcad2236) (mitcad#2236) |
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; see [Conic curves in a sketch](#conic-curves-in-a-sketch-mitcad2236) |
| `sketch.add_text` | `text`, `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `height`, `angle`, `font`, `bold`, `italic`, `align`, `valign`, `spacing`, `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path`, `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`, mitcad#473: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](commands-2.md#text-parameters); `text` may then be left out) | the glyphs bound profiles |
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `font`, `bold`, `italic`, `align`, `valign`, `spacing`, `path`, `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one, [Text parameters](commands-2.md#text-parameters)) | a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given, mitcad#929), and another `font` leaves the file |
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` | a `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`; a constraint that older geometric constraints imply in part replaces them: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint that replaces one it makes redundant](#a-constraint-that-replaces-one-it-makes-redundant)); `auto` (default false): only when safe, nothing else changes (see [Constraints a drawing tool adds automatically](commands-2.md#constraints-a-drawing-tool-adds-automatically)); `check` (default false): nothing changes, the answer `{"check": true}` says it would be added, else it is refused as it would be (see [A constraint only checked](#a-constraint-only-checked)); `near` (`[x, y]`, optional): where the curves were picked, for a `perpendicular` of a line and a spline (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place-mitcad3946)) |
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (default: what it measures now), `driven`, `text` [x, y] | |
| `sketch.set_dimension` | `dimension` (`k3`), `value` | a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`, mitcad#1535; see [Values](#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name) |
| `sketch.set_driven` | `dimension`, `driven` (default true) | driving again keeps the measured value; driven, its own parameter becomes its reference parameter |
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | the point stays where it is: a driving value is negated where `b` lies on the negative side (see [Signed point dimensions](commands-2.md#signed-point-dimensions)) |
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place, driving or driven as it is; what uses its parameter keeps its value; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](#radius-and-diameter-switched-in-place-mitcad3213)) |
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] | where the value is shown; undo step `Move Dimension in Sketch1` |
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false) | inactive ones are kept but left out of the solve; activating is refused when the sketch then does not solve or is over-constrained; `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](commands-2.md#inactive-constraints-and-dimensions)) |
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`), `occurrence`, `context`, `offset`, `x`, `y`, `angle` (values; left out: kept, a plain zero: none), `flip`, `upright` | the sketch moved to another plane or face and placed there; a plane after the sketch is refused; undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](commands-2.md#redefine-sketch-plane)) |
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses; constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused, its source goes with the offset (mitcad#361); an offset (`k8`) removed leaves its curves as plain sketch geometry, no longer tied to its source (mitcad#1755, see `offsets` in the sketch definition); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, mitcad#2007, see `patterns` in the sketch definition); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes (mitcad#3182, see [Deleting a projected point a curve uses](#deleting-a-projected-point-a-curve-uses)) |
| `sketch.set_construction` | `curves`, `construction` (default true) | |
| `sketch.set_centerline` | `lines`, `centerline` (default true) | |
| `sketch.set_fixed` | `entities`, `fixed` (default true) | |
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy] or `radius`; or `entities` (points and curves) with `by` | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together (see [Dragging a selection](#dragging-a-selection)) |
| `sketch.move` | `entities` and/or `texts` (texts moved or copied with them, mitcad#1911; see [Moving and copying texts](#moving-and-copying-texts)), and `by` [dx, dy], or `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move; mitcad#1563), or `rotate` {`center` (point input; left out: the entities' middle, mitcad#1563), `angle`}; `copy`; `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy, mitcad#1645; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words (mitcad#1912) | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) |
| `sketch.trim` | `curve`, `at` [x, y] | removes the piece around `at` between its cuts: where other curves cross it and at every lone point and other curve's end lying on it (not another curve's centre, an ellipse's major point, a conic's shoulder or a spline's inner point; within a millionth of the sketch's size, at least 1 mm; never its own ends, centre or fit points, and no cut at an open curve's own end), the piece the app's Trim and Break preview (mitcad#3681); a curve with no cut, a closed one with fewer than two, is deleted; a cut at a point lying on the curve ends there in that point, whose point-on-curve constraint on the curve goes; a cut end on an existing point becomes that point, so that both curves of a crossing trimmed there share one end; a projected or computed point holds it with a point-to-point `coincident` instead, and elsewhere (a T) the end is a new point on the crossing curve (mitcad#1191, see [Points that become one](#points-that-become-one)); a joined end that meets a curve there tangentially gets a `tangent` to it, and a `tangent` that held the cut-off end to a curve no longer touching it then goes (mitcad#1220, same section); a curve trimmed in the middle falls into two, a line's pieces `collinear` and an arc's or an elliptical arc's `equal`, so that they stay on one line or curve (mitcad#1314); of a closed spline the rest becomes a spline by control points (mitcad#783); refused for a projected curve (linked or not: `sketch.convert_projected` first, mitcad#357, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`); on a curve an offset made (either kind) all of that offset's curves first become plain sketch geometry, no longer tied to the source nor made again from it, with the note `the offset is no longer linked to its source` (mitcad#1755, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`; see `offsets` in the sketch definition); on a pattern's curve (an original or a copy) that pattern is first freed into plain sketch geometry, with the note `the pattern's copies are now plain sketch geometry` (mitcad#2007, also for `sketch.extend`, `sketch.fillet` and `sketch.chamfer`; see `patterns` in the sketch definition); a trim or an extension that ends on a derived offset's curve ends in a plain point, since its curves take no constraints (mitcad#361) |
| `sketch.extend` | `curve`, `at` | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one (see [Points that become one](#points-that-become-one)) |
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays), `result` (which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result `joined` (the shared point), `results`, `result`; see [Extend to Meet](#extend-to-meet-in-a-sketch-mitcad2178) (mitcad#2178) |
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay (mitcad#2108): `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them: crossing curves and sketch points lying on the curve (mitcad#3681; a crossing end on an existing point becomes that point, elsewhere a new point held on the crossing curve; a cut at a point lying on the curve splits there in that point, whose point-on-curve constraint goes); `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end (a projected or computed point holds a new end with a point-to-point `coincident`); the pieces share one point at each split; a line's pieces are `collinear`, each with the one before; an arc's or an elliptical arc's pieces keep the centre (and an ellipse's major point) and so stay on one circle or ellipse without an `equal`; a spline's pieces become splines by control points, `tangent` where they meet when the sketch still solves with it; a circle or an ellipse breaks between the two cuts around `at` into two arcs (the curve keeps the rest, a new curve the piece around `at`), a closed spline into two splines; constraints and dimensions of the curve go to the piece they belong to: one on an end point keeps naming it (on the piece that has it), a point-on-curve goes to the piece the point lies on, a `tangent` or `smooth` to the piece at its point or the piece that touches the other curve, the rest stay on the first piece, which the others follow (a radius, a horizontal, a parallel); a `midpoint` on the curve goes (no piece has the old middle), and so do a line's `equal`, a `symmetric` of the curve and an arc length, each counted in `notes` in words; a line's `length` becomes a driven `distance` between its old ends, with a note; refused in words for a split at an end of the curve, where nothing crosses it and no point lies on it (`crossings`), for a closed curve with fewer than two cuts or that `point` would open at one point, and for a projected curve (`sketch.convert_projected` first); an offset's or a pattern's curve is first freed with `sketch.trim`'s notes; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`) |
| `sketch.insert_spline_point` | `curve` (a spline), `at` [x, y] | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) (mitcad#836) |
| `sketch.remove_spline_point` | `curve` (a spline), `point` (one of its fit or control points) | the point leaves the spline, which stays: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point go with it (unlike `sketch.remove`, which deletes the spline with its point); refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) (mitcad#2326) |
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs (mitcad#3233) or conics, ending together when either leg is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; lines and arcs keep the old corner as a point on their underlying curve ([Fillets at corners of arcs](commands-2.md#fillets-at-corners-of-arcs)), and a length dimension of either line becomes a distance to it; a conic is trimmed to its exact piece with Coincident and Tangent at the join (mitcad#2255); several corners: one arc each, one radius dimension and the others Equal to the first ([Rounded rectangles and fillets of several corners](commands-2.md#rounded-rectangles-and-fillets-of-several-corners)) |
| `sketch.chamfer` | `a`, `b`, `distance`, and `distance2` or `angle` (values) | a line and its distance (and distance or angle) dimensions from the kept corner |
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value), `corners` (`"sharp"`, default, or `"round"`: see [Rounded corners of offsets](#rounded-corners-of-offsets-and-partly-implied-constraints)), `constrained` (default `true`; `false`: the same curves as plain sketch geometry) and `construction` (default `false`): see [Offset's Constrain to Source and Geometry Type](#offsets-constrain-to-source-and-geometry-type-mitcad3860) | to the right of the chain direction (a closed curve: positive is out); one parameter for the distance; an `offsets` record (derived with ellipses and splines); result `constraints` [the offset's id] and `warnings`; a curve the same as another counts once, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets); curves that vanish at the distance are left out and their neighbors trimmed to meet, named in the record's `dropped` and the result's `notes` (mitcad#1234, see `offsets` in the sketch definition); lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`, mitcad#1244); `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry (mitcad#1755) |
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are) | the distance changes, `flip` moves it to the other side, other `corners` make it again with them (mitcad#1774); the curves keep their ids; when other curves vanish at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one (mitcad#1234) |
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [The sketch's axes and origin as entities](commands-2.md#the-sketchs-axes-and-origin-as-entities); mitcad#876) | copies with symmetric constraints (an ellipse copy also keeps an equal minor radius); points on the axis are shared; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own, which would be redundant (mitcad#876); lines, circles and arcs that share points hold each point once (see [Mirror holds each point once](#mirror-holds-each-point-once-mitcad3491)) |
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters, mitcad#1912), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all; mitcad#2693), `radial_count` (default 1: rows outward along each turned direction, the first row included, at most 1000 instances in all) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points; mitcad#2693) | a `patterns` record; result `constraints` [the pattern's id] |
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but parallel, refused then; left out: a quarter turn counter-clockwise from the first, mitcad#1969), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction, mitcad#447; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (mitcad#3525: see "Guided copies and size increments of sketch rectangular patterns") | as above |
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one; mitcad#2693), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away; mitcad#3525) | the copies follow |
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](#projecting-a-curved-face), mitcad#1265) or a vertex of the bodies before the sketch (left out only for a section of a whole `body`, mitcad#736), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch's curves and points](commands-2.md#projecting-another-sketchs-curves-and-points), mitcad#904), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](#construction-planes-axes-and-points-as-sketch-references-mitcad3238)), `body` (optional; none for a sketch's geometry or a datum), `linked` (default false), `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](commands-2.md#geometry-of-other-components)), `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](commands-2.md#section-curves-in-sketches)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points (mitcad#389), as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record, since 0.4.1); a projection without it (files of earlier versions, imports) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears; mitcad#1303), and otherwise keeps its geometry and warns (mitcad#249); one that cannot follow is repaired by [Project Again](#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](#projected-outlines-and-their-offsets) |
| `sketch.import_dxf` | `path` (.dxf), `unit` (of a drawing that names none: `mm` default, `cm`, `m`, `in`, `ft`), `at` (the sketch point the drawing's origin goes to, default [0, 0]), `layers` (only the entities on these layers; all when left out; a layer with nothing on it is refused) | as other edits, and `curves`, `points` (shared points made), `text_count`, `warnings`; undo step `Insert DXF into Sketch1`; see [DXF](#dxf-into-sketches) |
| `sketch.import_svg` | `path` (.svg), `scale`, `at`, `stroke_outline` (mitcad#473) | see [SVG](#svg-into-sketches) |
| `sketch.add_code` | `text` (the content), `at` (the lower left corner, default [0, 0]), `module` (mm, default 1), `angle`, `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) (mitcad#473) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module of no size is refused |
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module`, `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](#clean-up-projections) |
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](#clean-up-stale-projections) |
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional, mitcad#1784: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](#project-again) (mitcad#1303) |
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch, mitcad#2051: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](#the-faces-outline-in-a-sketch-on-a-face)) | the projected ones become ordinary free sketch geometry, and a curve an offset made frees all of that offset's curves from its source (mitcad#1755); as other edits, and `converted` (the entities converted, an offset's curves too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained lines and splines (degree 2 or 3) where it is laid out, the pieces of each contour sharing their end points; later features' names of its pieces rewritten to them; result `made` (the new curves), `rewritten`, `warnings`; undo step `Explode Text in Sketch1`; see [Explode Text](commands-2.md#texts-in-a-sketchs-dxf-and-explode-text-mitcad2163) |

The `sketch` query (`{"query": "sketch", "uid": "F1"}`) returns:

- `uid`, `name`, `plane`, `frame` (`origin`, `x_axis`, `y_axis`, `normal`
  in the coordinates of the sketch's component, moved into the design by
  an occurrence's `world` placement, mitcad#958; or null when the sketch
  did not evaluate),
  `solved`, `error`;

- `warnings`: the sketch evaluation's (as the timeline's), such as linked
  projections that could not follow their sources; then the solve's
  redundant constraints (mitcad#1171), one warning per offset, pattern
  and the sketch's own for each kind it has (dimensions, constraints,
  fixed entities; mitcad#3077), counted, without ids (mitcad#1612): `An offset: 2
  dimensions follow from the others`, `A pattern: 1 constraint follows
  from the others`, `Redundant: 1 dimension follows from the others`,
  `Redundant: 1 fixed entity follows from the others` (an offset's own are its lines' distances and
  parallels, its helpers' lengths and point-on-curve constraints, and its
  held corners; a pattern's its bindings);

- `warning_entities` (mitcad#264): one list of entity ids per warning, in
  the order of `warnings`, of what the warning is about, so that a client
  need not read the text: a linked projection's warning lists all of its
  entities when it is `kept` or `lost`, else its `stale` curves when it has
  any, else its `unfollowed` entities; the warning about collapsed curves
  (mitcad#365: a line of no length, a circle or arc of no radius, which make
  no region) lists those curves, also as `degenerate` beside `dof` and
  `redundant`; a warning about redundant constraints lists the entities
  they name (an offset's or a pattern's own bindings: its results or
  entities; a fixed entity itself); a warning about anything else (a
  font replaced) has an empty list. The `warnings` entries stay strings
  (the `timeline` and `feature` queries' are the same strings), so their
  readers are unchanged;

- `feature_warnings` and `warnings_acknowledged` (mitcad#3956): how many
  of `warnings`, from the first, are the sketch feature's own, and whether
  the user acknowledged them; see
  [A sketch's own warnings in the sketch query](#a-sketchs-own-warnings-in-the-sketch-query-mitcad3956);

- `entities`: the definition's (linked projections, and what is
  constrained to them, where the last evaluation put them: their sources'
  current geometry), with solved `at` for points, `geometry`
  for curves (line `start`, `end`; circle `center`, `radius`; arc also
  `start_angle`, `end_angle`, `start`, `end`; ellipse `major_radius`,
  `minor_radius`, `rotation`; splines `degree`, `control`, `weights`,
  `knots`) and `fully_constrained`; entities a derived offset computes
  have `"derived": true`;

- `offset_point_aliases` (mitcad#2717): a map from projected endpoint ids
  to representative ids where linked curves share a source sketch point
  or a body vertex. Offset uses these joins while each projection keeps
  its own endpoints. Curve ends an active point-to-point `coincident`
  holds while they keep a point each are joined there too (mitcad#3832,
  see [Offset across a Coincident at a projected end](#offset-across-a-coincident-at-a-projected-end-mitcad3832));

- `constraints`, `dimensions` (with parameter names, `measured`, and for
  a driving one its parameter's `expression` and `comment`), `projections` (each also, after an evaluation where it did
  not follow all the way: `unfollowed`, its entities that found nothing
  like them in the source; `unmatched`, how many of the source's curves and
  points none of its entities follows; `lost`: the source is gone; `kept`:
  its curves no longer match the source's, so it kept its last geometry:
  following by geometry would tear an arc from the curves it shares points
  with, or one without `by_geometry` found them changed, mitcad#249;
  `stale`: its curves that match none of the source's current curves,
  all of them for a lost source, mitcad#252; `successor`: the edge on the
  same curve it followed in its source's place, `candidates`: for a lost
  source, the edges on a curve of its kind that could have taken its place,
  none of them alone, and `candidate_curves`, each one's kind and size for
  a list a person reads (mitcad#1794); see [A source edge merged or split](#a-source-edge-merged-or-split),
  mitcad#1784);

- `texts`, also `family` (the font used), `fallback` (the bundled font
  instead of the one asked for), `stored_outlines` (true when the
  outlines are the text's stored `glyphs`, its font missing, or its own
  outlines, `glyphs.own`, mitcad#3875; `family` is
  then the text's font and `fallback` false), `lines` (the lines it was
  laid out in: its `\n` breaks and, with `wrap`, the breaks that fit it to
  its frame's width, mitcad#2029; not for a QR code) and `outline`: `[{"id":
  "t9.g0.c0", "curves": [geometry, …]}]`; a text's stored `glyphs` are
  left out, `has_glyphs` true in their place;

- `patterns` and `offsets`, also `values` and `value`: `parameter`,
  `value`, `expression`;

- `regions`: `key`, `area`, `centroid`, `loops` (segment keys, outer loop
  first), `perimeter` (mm, the length of all its loops, holes included:
  lines, circles and arcs exactly, ellipses to a few parts in a million;
  left out when a loop has a spline; mitcad#1741, the selection card's);
  a glyph's region also `text` and `letter` (false for a counter);

- `outline_set` (the keys of the regions in the sketch's outline set, a
  plate less its holes; empty when its closed curves cross) and
  `curves_cross` (true when two of its closed curves cross through each
  other), mitcad#2194, see [The outline set](#the-outline-set-mitcad2194);

- `dof`, `fully_constrained` (entity ids), `redundant` (constraint ids
  implied by the others, all of them; the `warnings` group them, and
  fixes that follow only from other fixes are not listed, mitcad#1171),
  `partly_redundant` (only when not empty: those of them that still take
  degrees of freedom away, with how many, `{"k9": 1}`; information, not
  warnings, see [Rounded corners of offsets and partly implied
  constraints](#rounded-corners-of-offsets-and-partly-implied-constraints),
  mitcad#1992) and `conflicts` (sets of ids that contradict each other; `error` says
  it in words, see [Conflicting constraints](#conflicting-constraints));

- `unmet_inactive` (only when not empty): the inactive constraints and
  dimensions the geometry does not meet ([Inactive constraints and
  dimensions](commands-2.md#inactive-constraints-and-dimensions));

- `order`: the ids of the points, curves, constraints and dimensions in
  the order they were made (see [The order of a sketch's
  items](commands-2.md#the-order-of-a-sketchs-items), mitcad#1492);

- `steps`: the work steps that made them, in that order (see [The work
  steps of a sketch](commands-2.md#the-work-steps-of-a-sketch), mitcad#1750):
  `{"id": "s2", "kind": "rectangle", "items": ["c1", "p5", …]}` (a trim's
  or an extension's also `changed`, the curves it changed), an item no
  step holds as `{"items": ["p7"]}`.

### Sketch commands > Clean Up Stale Projections

`sketch.clean_up_stale_projections` (mitcad#252, `sketch/stale.rs`) tidies
a sketch whose linked projections stopped following their sources (the
source changed shape since: an imported projection, a face edited
upstream). It works on the curves the last evaluation found stale (the
`sketch` query's `stale` of each projection), so the sketch must have
evaluated:

- a stale curve goes when it matters to nothing: it bounds no region a
  later feature uses (the profiles later features sweep, as they find
  them, and the regions their definitions name) and names no segment of
  one (a curve at a segment's end), no pattern, offset or text uses it, no
  constraint or dimension ties it, or a point that goes with it, to
  geometry that stays, and no curve of the user's ends on it; the others
  stay, listed in `kept` with why;

- a stale line that stays because it bounds a used region, and runs past
  the region, is trimmed to where the region's last segment on it ends
  (the user's line that closes the profile, the new outline's corner);
  only an end that nothing else holds moves (an old corner that only other
  stale lines share gets a point of its own), only when the points
  constrained onto the line stay on what is left and no dimension measures
  it, and only when every used region keeps its name and area;

- a projection that would still not follow (kept, lost, or with stale or
  unfollowed entities left) is unlinked: its entities stay as fixed
  references and the sketch stops warning; one whose entities all go goes
  with them. A projection is never linked again by geometry
  (`by_geometry`): following by geometry moves its entities to the
  nearest curves of the source, which can change the profiles and faces
  later features and other sketches see;

- a region whose name changes and that a later feature uses is a warning;
  the whole is one undo step, and it is refused when there is nothing to
  clean up.

### Sketch commands > A source edge merged or split

A model change can make one edge of several that lay on one curve (a
disc's rim that the corners of a prism touching it split into arcs, the
corners moved off it) or split one edge into several (a new face across
it). A linked projection of such an edge (mitcad#1784,
`core/sketch/src/successor.rs`, `core/model/src/features/projection_successors.rs`)
follows the edges on the same carrier of its curve's kind, a circle or arc
about one centre (its radius may change, as for a resize) or a line on one
line:

- an arc of what is now one whole circle becomes that circle
  (mitcad#1794) when its ends are used by nothing (no constraint,
  dimension, curve, pattern or text) and nothing on the arc needs an arc
  (an arc length, a pattern, an offset or a text on it; Coincident,
  Tangent, Equal, Concentric, Symmetric, radius, diameter and the
  distances to a circle hold a circle as they hold it); its id and centre
  stay, and the sketch as it evaluated (what the `sketch` query shows and
  edits start from) has the circle without the arc's ends, so the next
  edit keeps it as a circle; with an end used, or something on it that
  needs an arc, it keeps its span on the circle. In a 3D sketch's kept
  projections (below) an arc always keeps its span: a 3D sketch's curves
  take only their points' places and radii from what they follow;

### Sketch commands > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline,
and a profile can be converted whole (mitcad#2051):

- The `sketch` query's `regions` carry `"projected": true` for a region
  whose boundary has projected curves; with `face_bounded` it tells the
  application where Convert to Unlinked Sketch Geometry applies.

### Sketch commands > Rounded corners of offsets and partly implied constraints

- **A constraint redundant only in part is information** (mitcad#1992,
  GitHub mitcad/Mitcad#420). The solver reports the newest constraint of
  a dependent set as redundant, also when only some of its equations
  follow from the others: a Symmetry of a construction arc's ends about
  the y axis, the arc's centre on the origin, is two equations (the ends'
  middle on the axis, the ends level), and with the ends equally far from
  the centre one follows from the other, while the Symmetry still takes a
  degree of freedom away. The `sketch` query tries each of the sketch's
  own redundant constraints and dimensions (at most eight; none of an
  offset or a pattern) without it, from the solved positions
  (`SketchDef::freedom_taken`): one whose leaving out raises the degrees of
  freedom stays in `redundant`, is listed in `partly_redundant` (`{"k9":
  1}`: the degrees of freedom it takes away; only when there is one), is
  no warning, and is information about it in `notices` (its `target` the
  constraint's id): "the Symmetry partly repeats the others; it still
  removes one degree of freedom" (several: "… removes 2 degrees of
  freedom"; `conflict::partly`; one whole message for each kind of
  constraint and dimension, mitcad#3159). One the others
  imply in full takes nothing away and stays a warning ("Redundant: … follows
  from …"). Tests: `core/model-tests/sketch-constraints/src/sketch_partly_redundant_1992_tests.rs`
  and, with `MITCAD_MITCAD_REPORTED`, the reporter's design in
  `core/model-tests/files-designs/src/sketch_partly_redundant_reported_1992_tests.rs`.

- **A line distance between lines that are not parallel**: `line_distance`
  holds (and measures) the distance of the middle of the second line from
  the first, which is the lines' distance only where they are parallel.
  The solved sketch lists such dimensions in `not_parallel` (the `sketch`
  query, and an edit's `status`, only when there is one; the ends of the
  second line lie at distances from the first that differ by more than
  1e-5 mm), and warns "a distance between lines that are not parallel: it
  holds the middle of one line, not the lines' distance (the Dimension
  tool gives an angle for such lines)" (several: "2 distances between
  lines that are not parallel: …"), a warning of the sketch's evaluation
  and a notice of the query, whose `warning_entities` are their lines.
  The application draws them as in conflict. The equation of
  `line_distance` stays as it is.

### Sketch commands > Conflicting constraints

- A sketch that does not solve (its `error`, the timeline's): every
  constraint and dimension of the conflict, "conflicting constraints: the
  Equal between two lines, the 2.00 mm distance and 3 more can't all
  hold with projected geometry". The ids are the `sketch` query's
  `conflicts`.

### Sketch commands > Insert Point on a spline

`sketch.insert_spline_point` (mitcad#836, `sketch/spline_points.rs`):
`sketch`, `curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place
on or near the curve). One undo step, `Insert Spline Point in <sketch>`;
result `made`: the new point.

### Sketch commands > Remove Point on a spline

`sketch.remove_spline_point` (mitcad#2326, `sketch/spline_points.rs`),
the pair of `sketch.insert_spline_point`: `sketch`, `curve` (a `spline`
or a `fitted_spline`), `point` (one of the points it lists). One undo
step, `Remove Spline Point in <sketch>`; the result's `removed` lists the
point and the constraints and dimensions that went with it. The spline
keeps its id. `sketch.remove` of the point does not change: it deletes
every curve that uses the point, the spline too.

### Sketch commands > Tangent handles of fit point splines

- The `sketch` query adds `handles` to each solved fit point spline, one
  per fit point in its order: `point`, `at`, `tangent` (the solved
  `dC/ds`, own or automatic), `own`, `before` and `after` (the tips:
  the point minus or plus a third of the neighbouring stretch's chord
  times the tangent, its Bezier control point; an open spline's start
  has no `before`, its end no `after`) and `drag`: `free`, `length`
  (a tangent constraint holds the direction) or `held` (a smooth
  constraint holds the end).

`sketch.set_spline_tangent`: `sketch`, `curve` (a `fitted_spline`),
`point` (one of its fit points) and one of `tangent` [dx, dy] (its own
tangent), `to` [x, y] with `side` (`after`, the default, or `before`:
that tip dragged to the place; the tangent is three times the tip's
offset over that side's chord, negated before the point) or `automatic`:
true (automatic again). One undo step, `Change Spline Tangent in
<sketch>`; the application's handle drag sends one per step and merges
them into one. The point stays. Where a tangent constraint holds the
end, only the length along its direction counts (a tip dragged back over
the point is refused). Refused, with the reason in words: another
curve, a projected spline or one a derived offset computes, a point
that is no fit point of it, a side without a tip, a tangent of no
length, and an end a smooth constraint holds.

### Sketch commands > Scaling a sketch

`sketch.scale` (mitcad#860, `sketch/scale.rs`): `sketch`, `factor` (a
number greater than zero), `center` (a point id or [x, y] of numbers: a
scale is made once, and a coordinate written as an expression is refused
in words, mitcad#1912; the sketch origin when left out). It scales the
whole sketch about `center`, one undo step `Scale <sketch>`:

```json
{"cmd": "sketch.scale", "sketch": "F1", "factor": 2.5}
```

- Every point of the sketch's own geometry moves away from or towards
  `center` by the factor; circles' radii and ellipses' minor radii, the
  texts' places, heights and line spacings (a QR code's module size) and
  the places of the dimensions' values scale with it. The sketch's origin
  point and axes stay where they are.

- The values of its driving length dimensions (every kind but `angle`),
  of its offsets' distances and of its rectangular patterns' spacings are
  multiplied by the factor, so that the sketch keeps its shape and its
  constraints. Angles stay.

- Refused for a sketch with projected, intersected or linked geometry
  (it follows its source), and when one of those length values is
  another parameter or an expression of one (change that instead).

### Sketch commands > Sketches on cylindrical and conical faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch:

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch (the `emboss` section).
  The `profiles` query's regions and the sketch's own geometry are in
  these flat coordinates.

Always answered: `surface` (as in the `sketch` query; on a plane
`{"kind": "plane", "frame": …}`).

### Import and export > Construction geometry in a sketch's DXF

The Export dialog's **Include construction geometry** (off unless chosen,
remembered as `export/dxfConstruction`), the CLI's `export-sketch
--construction` and MCP `model_export`'s `construction` (with `sketch`)
set it; the sketch's context-menu Export DXF opens the Export dialog on
that sketch (mitcad#1963), with the same check.

### Import and export > Points in a sketch's DXF

`entities` counts the points written. Insert DXF (`sketch.import_dxf`)
reads the POINT entities back as sketch points, so a sketch's points come
back in another sketch. The Export dialog's **Include points** (on unless
unchecked, remembered as `export/dxfPoints`), the CLI's `export-sketch
--no-points` and MCP `model_export`'s `points` (with `sketch`) set it.

### Import and export > Point files into sketches

| Command / query | Fields | Result |
|---|---|---|
| `sketch.import_points` | `sketch`; `path` (a `.csv`, `.txt` or `.dat` file) or `text` (its text: nothing is read); `as` (`spline`, the default, or `points`); `scale` (the file's numbers in the design's length unit, times this; default 1); `at` (where the file's origin goes, mm, default [0, 0]; an airfoil's leading edge); `closed` (default: when the first and last points coincide; refused for an airfoil); `tolerance` (mm; default the larger of 0.01 mm and half the file's last decimal place times `scale`, or times the chord for an airfoil); `airfoil` (default: when the file is one; false reads an airfoil file as plain points); for an airfoil `chord` (mm, default 100, in place of `scale`), `angle` (the angle of attack, radians, default 0: positive raises the leading edge), `pivot` (the share of the chord that `at` places and `angle` turns about: 0 the leading edge, the default; 0.25 the quarter chord), `flip` (mirrored across the chord, default false), `close_trailing_edge` (default true) | as other edits, and `curves` and `points` (how many were made), `spline`, `closing_line` and `leading_edge` (their ids or null), `fit` (`through`, `least_squares` or null for points), `control_points` (a fitted spline's), `fit_points` (a spline's through the points), `closed`, `airfoil`, `airfoil_name` (an airfoil file's name line, or null), `tolerance` and `deviation` (mm: the largest distance of a file point from the spline), `warnings`; one undo step named after the file, `Insert naca2412.dat` (`Insert Points` for a text) |
| `points_info` query | `path` | `points` (in the file's order, an airfoil's counts line left out), `name` (the first line when it is not a point), `airfoil`, `layout` (`selig`, `lednicer` or null), `profile_points` (the airfoil's points in the Selig order), `not_airfoil` (why it is none), `x` and `y` ([min, max] of the file's numbers), `closed` (first and last point coincide), `decimals` (the most a number is written with), `warnings` |

### Import and export > FreeCAD import (.FCStd)

What the document gets:

- Sketches: a `sketch` feature per `Sketcher::SketchObject`, named after
  its label, in the component of its Body or part, with FreeCAD's
  visibility. Plane: an origin plane it is attached to, a datum plane the
  history made (`"F4"`), a planar face of a body it is attached to
  (`{"face": "F1:import(5)", "body": "F1.b0"}`), else the parallel origin
  plane, else a hidden fixed construction plane; `frame` keeps the stored
  placement. The root point is a fixed point at the origin, the H and V
  axes fixed construction lines when used.
  - Geometry: points, lines, circles, arcs, ellipses and elliptical
    arcs, B-splines (poles as control points; periodic and unclamped
    ones clamped exactly), Bézier curves; arcs of hyperbolas and
    parabolas as exact rational quadratic splines; construction and
    blocked (`fixed`) flags. Internal geometry: a B-spline's control
    point circles are its control points, its end knots its ends; an
    ellipse's axis lines stay construction lines held on it (`midpoint`
    at its centre, the major one ending at its major point, the minor one
    `perpendicular` with an end on the ellipse); foci, interior knots and
    the parts of hyperbolas and parabolas are left out.
  - Constraints: horizontal, vertical (lines, two points), parallel,
    perpendicular (a line and a circle or arc: its centre on the line),
    tangent (two lines: `collinear`), equal, point on object
    (`coincident`; on an axis `horizontal_points`/`vertical_points` with
    the root point), symmetric (about a point: `midpoint` of a
    construction line between the points), block (`fixed`).
  - Dimensions (driven for FreeCAD's reference ones): distance (`length`,
    `arc_length`, `distance`, `point_line_distance`, `line_distance`),
    DistanceX/Y (`horizontal_distance`/`vertical_distance` in the order
    that makes FreeCAD's signed value positive), angle (`angle` in 0..π,
    one line against the H axis, an arc's sweep below 180° between
    construction lines from its centre), radius, diameter.
  - External geometry on a body the import made in the sketch's
    component is a linked projection by its MitCad name; other elements
    are fixed reference geometry; non-defining external geometry is
    construction geometry.

| FreeCAD | MitCad | Readings tried |
|---|---|---|
| Pad, Pocket | `extrude` join / cut (the Body's first solid: `new_body`; participants the Body's bodies) on the profile sketch's material regions; Length → `distance`, ThroughAll → `through_all`, UpToFirst / UpToLast → `to_object` body (`through` for the last), UpToFace → `to_object` face or plane, UpToShape (1.0) → `to_object` of its one face or plane, of a whole object's body, or without shapes of the Body's body; `Offset` → `offset`; Midplane / SideType Symmetric → `symmetric` (`full_length`), TwoLengths / SideType Two sides → `two_sides` (1.1's `Type2`); TaperAngle(2) → `taper`; a custom direction (`UseCustomVector`, `ReferenceAxis`: FreeCAD's `Direction`) along the normal; off the normal (mitcad#539) → `extrude` with that `direction` (the lengths along it: FreeCAD's over the cosine with `AlongSketchNormal`; one length, two or symmetric; TaperAngle(2) → `taper`, grown in the profile's plane as FreeCAD grows it) | the regions inside an even number of wires (1.1), else the outer ones with their holes (1.0); the pocket against the normal (`Reversed` turns it), else the other way; the taper's and the offset's signs |
| Revolution, Groove | `revolve` join / cut; the axis: a sketch's H or V axis (its axis line), `Axis<n>` (its n-th construction line), `Edge<n>` (that line), an origin axis, a datum line, a straight edge; 360° → `full`, Midplane → `symmetric` (half each way), TwoAngles → `two_sides`, UpToFace, UpToShape (one face, a plane, a body) and UpToFirst → `to_object`, UpToLast → `to_object` of the Body's body `through` it (mitcad#539; FreeCAD has computed none), a groove's ThroughAll → `full` | the angle's sign; up to an object also about FreeCAD's axis (`Base`, `Axis`) either way; a groove of another type also by its angle (FreeCAD 1.0's grooves read only Angle, Midplane and Reversed) |
| Fillet | `fillet`, constant radius, on the edges and faces (an edge FreeCAD merged: MitCad's pieces along it, by the two faces each lies between where every edge between them is a piece, mitcad#793); `UseAllEdges` → a set of `all_edges` (every edge of the body when the fillet is computed, so edges a sketch edit adds are rounded too) | |
| Chamfer | `chamfer` `equal_distance`, `two_distances` (Size, Size2), `distance_angle` (Size, Angle); edges as for Fillet (`UseAllEdges` → `all_edges`) | `flip` both ways |
| Hole | `hole` at the profile sketch's circles' and arcs' centres (`sketch_points`), Diameter, depth (DrillForDepth taken off) or through all, flat or angled point, counterbore, countersink, counterdrill, Tapered → `taper` (90° less TaperedAngle; FreeCAD's drill point is as high as the straight hole's: the tip angle from the wall's end that gives it); a cosmetic ISO metric, Unified (UNC, UNF, UNEF: `1/4-20 UNC`), Whitworth (BSW, BSF: `1/4-20 BSW`; BSP: `G 1/4`), NPT (`1/4-18 NPT`) or tyre valve (ISOTyre, `5V1`) thread over the hole's depth → a cosmetic `thread` on the walls (the size from the version's list for the thread type, `ThreadSize[ISOMetricProfile]` in `data/enums.json`; the hole keeps FreeCAD's diameter), other threads left out (`partial`); a modelled ISO metric or Unified thread → first as FreeCAD cuts it: per hole a fixed `construction_plane` through the axis, a `sketch` of the groove's section (60° flanks, the root P/8 wide at the major diameter plus the class's clearance; 1.1's quadrilateral, the older hexagon) and a `helix` cutting it from a pitch above the top as deep as FreeCAD's thread runs (through all: two pitches past the body), then the `hole`; then a modelled `thread` (MitCad's basic profile cut from FreeCAD's bore); both stay 1.3e-6 to 2e-6 (the groove) off FreeCAD's thread, so these fall back; NPT ones and those FreeCAD did not model fall back at once, Whitworth ones (MitCad's 55° profile with flat crests and roots, mitcad#3606) and tyre valve ones (FreeCAD rounds their crests) after the thread is tried | `flip` both ways |
| Mirrored, LinearPattern, PolarPattern | `mirror`, `rectangular_pattern` (1.1's second direction too), `circular_pattern` of the originals' MitCad features (`identical`), or of the body (TransformMode whole shape: `combine`, the copies joined to it; of a Body of several solids also `combine_any`, each copy joined to every body it touches, mitcad#1006); planes and axes as above (a sketch's V axis as a mirror plane: the plane through it along the normal); extent or spacing | the distance's or angle's sign |
| MultiTransform | of the originals' features: one transformation as that feature; two LinearPatterns → one `rectangular_pattern` of two directions; two Mirrored → both `mirror`s, a `construction_axis` where their planes meet (`two_planes`) and a `circular_pattern` of 2 about it (the half turn); otherwise (any sequence of Mirrored, LinearPattern and PolarPattern) each transformation a `mirror` or pattern of the one before (patterns of patterns). A Scaled transformation (mitcad#539): first (or alone) → a `scale_pattern` of the originals (Occurrences, Factor), the transformations after it patterns of it; after others → the `scale` (Factor) of the pattern or mirror before it, with `scale_groups` (Occurrences) unless it has as many elements: FreeCAD scales the copies before it in that many runs, each about its own centre; more runs than that one's elements (mitcad#542) → the same scale counted over all the copies before it (`scale_copies`) on that one and on the patterns before it (after two LinearPatterns also one `rectangular_pattern` of two directions with `scale`); several Scaled transformations → their scales on the patterns before each (`scales` where one scales already), the factors multiplying. FreeCAD 1.0 and 1.1 leave out every copy but the original whose factor is 1 once a Scaled transformation follows others (0.21 keeps them; mitcad#542, measured): those readings, first for 1.0 and 1.1, give each pattern the `skipped_copies` of its own such copies (the patterns after it still copy them). Of the whole body (TransformMode whole shape, 1.0 and 1.1; mitcad#539, mitcad#547) → the first transformation a `mirror` or pattern of the body, each next one of the one before (a pattern of patterns of the body: the body as it was at every product of the elements, FreeCAD's product of the transformations), all with `combine`; Scaled ones there as above (`scale_pattern` of the body first; scales, runs and `skipped_copies` of the body's copies), with `scale_center` the Body's origin (FreeCAD's centre in body mode, carried with each copy). Its transformations are no features of their own | the signs of the directions |
| Scaled (alone, not in a MultiTransform) | `scale_pattern` of the originals' features (Occurrences, Factor) | |
| Boolean | `combine` join / cut / intersect of the Body's body with the other Bodies' bodies | |
| Draft | `draft` of the faces about the neutral plane (a pull direction taken as its normal) | `flip`, the angle's sign |
| Thickness | `shell` (Skin; Pipe and RectoVerso as Skin, which FreeCAD's solids give) | inside or outside, rounded |
| AdditiveLoft, SubtractiveLoft | `loft` of the profile and section sketches' regions or planar faces of bodies (`face` sections, mitcad#543), Ruled, Closed | |
| AdditivePipe, SubtractivePipe | `sweep` along the spine sketch's edges, Standard → `perpendicular`, Fixed → `parallel`, Frenet → `frame` `frenet`, Auxiliary → `frame` `auxiliary` along the auxiliary spine sketch's edges (`curvilinear` from AuxilleryCurvelinear, 1.1: AuxiliaryCurvilinear; the spine AuxillerySpine, 1.1: AuxiliarySpine), Binormal → `frame` `constant_binormal`, FreeCAD's `Binormal` turned by the pipe's Placement (mitcad#539); with sections (Transformation Multisection) → `loft` of the profile and the sections with the spine as its `centerline` and the mode's `frame` (mitcad#543), the Fixed mode a `loft` with `orientation` `parallel` (mitcad#547); a profile that is a planar face of a body → the sweep's `profile_face`, a section that is one → a `face` section (mitcad#543) | Frenet also as Standard |
| AdditiveHelix, SubtractiveHelix | `helix` of the profile's regions about the reference axis: the pitch and the turns as the Mode gives them (Height / Pitch, Height / Turns), LeftHanded → `left_handed`, Reversed → `flip`; a cone's angle → `growth` `Pitch * tan(Angle)`, height-turns-growth's Growth → `growth`, both with `"construction": "freecad"` (`"freecad_0_21"` in files FreeCAD 0.21 or older saved, mitcad#2818); a subtraction outside the profile (Outside) → `intersect` | the hand and the direction both ways |
| Additive / Subtractive Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | `box`, `cylinder`, `sphere`, `torus` on a fixed plane at the placement; a cone and parts of a turn (Cylinder's and Cone's Angle, Sphere's latitudes and Angle3, Torus's section sector and Angle3): a section in a fixed plane through the axis turned about it (a construction plane, a sketch and a `revolve`); a prism: its polygon `extrude`d from a sketch on a fixed plane; skewed (FirstAngle, SecondAngle; a cylinder too) → `sweep` along the skew, `parallel`; a wedge: a ruled `loft` from its rectangle at Ymin to the one at Ymax (or a point); an ellipsoid: a `sphere` of Radius2 at the origin (a part of one: its section in the XZ plane turned about the z axis, Angle1 to Angle2 and Angle3 round), `scale` non-uniform (Radius3 / Radius2, Radius1 / Radius2), `move` to the placement and `combine` with the Body's body | |
| Plane, Line, Point (datums) | `construction_plane` (`offset` from an origin plane or a planar face when attached flat with only a normal offset; attached flat to an origin plane and turned a quarter or not at all, `offset` from the origin plane parallel to it by the offset's coordinate along its normal; turned about a line in its support's plane through its origin (its x or y axis or between) by a bound angle, `angle` from the support about that line; else `fixed`), `construction_axis`, `construction_point` (`fixed` at the placement); coordinate systems are skipped | |
| Part Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | the primitives as above, new bodies | |
| Part Extrusion of a sketch | `extrude` new body: LengthFwd (else, when LengthRev is zero too, the direction's length), LengthRev → `two_sides` (alone: one side against the direction), Symmetric, Reversed, TaperAngle(Rev); along the normal or a custom direction along it; a custom direction or an edge's (DirMode Custom, Edge: `Dir`) off the normal → `extrude` with that `direction` (mitcad#541: the lengths along it, the tapers too); into faces (Solid off, mitcad#539) → a surface `extrude` (`surface`, `curves`: the sketch's curves that are not construction), off the normal along the `direction`, tapered a surface `extrude` of the regions | the direction, the taper's sign |
| Part Extrusion of another object's faces (mitcad#539, mitcad#541) | per face of the base's bodies (all of them; where another object uses the base too, the copy of its first body and its others) an `extrude` new body with `profile_face`, the lengths and TaperAngle(Rev) as above, along the face's normal, or off it along `Dir` with `direction` (a curved face only so, untapered; Solid on or off: a solid, as FreeCAD makes it), then a base feature without bodies that removes the faces' bodies | the direction, the taper's sign |
| Part Extrusion of an object's edges (mitcad#541) | an object without faces that only Part extrusions use (a Part Circle, RegularPolygon, Polygon or Line, a Draft wire; any type the import has no translation of) is `included`; each extrusion makes a `construction_plane` (`fixed`: the object's placement where its edges lie in it, else the plane through its straight edge and `Dir`) and a `sketch` of the edges as fixed geometry on it, extruded as a sketch is (Solid on: its material regions, any number of loops, mitcad#547; off: a surface extrusion of its curves); edges in no one plane (Solid off, mitcad#547) → per plane they lie in a fixed plane, a sketch and a surface `extrude` of its curves along `Dir` (`direction`); a helix (a Part Helix from its Pitch, Height, Radius, LocalCoord, or one helix edge; Solid off, mitcad#547) → a fixed plane, a sketch of a line from the helix's start along `Dir` and a surface `sweep` of it along a fixed `helix` path, `parallel`; a conical Part Helix, a helix among other edges, a spline in no plane (Solid off, mitcad#548) → the walls of the planar edges as above and per curve in no plane such a sweep along its own fixed `helix` or `fixed_curves` path (the stored curve; a conical Part Helix its stored curves); `partial` (the object's own sizes are not carried over); what FreeCAD fails itself (a curved face, a helix or non-planar edges along the base's normal, tapered, or with Solid on) falls back with that reason | as for a sketch |
| Part Face of sketches (mitcad#539) | `patch` of each sketch's regions inside an even number of wires (FaceMakerClass Bullseye, Cheese, Extrusion; Simple, mitcad#547, where no wire lies in another; of nested wires, mitcad#548, a face filling each wire: a region without holes patched, one with holes patched, its outer opening patched (`boundary`) and the region's patch removed) | |
| Part Revolution of a sketch | `revolve` new body about a fixed axis (Base, Axis); 360° → `full`, Symmetric | the angle's sign |
| Part Sweep of sketches along a sketch (mitcad#543) | new body: one section → `sweep` along the spine's edges, several → `loft` with the spine as its `centerline`; Frenet → `frame` `frenet`; Solid off → `surface` | Frenet also at right angles to the spine |
| Part Sweep along or of other objects (mitcad#547) | a cylindrical Part Helix spine → a fixed `helix` path (Pitch, Height, Radius, LocalCoord, the placement); edges of an object with a body → the body's `edges`; edges of an object without one → one straight edge a fixed line, else a `construction_plane` (`fixed`) and a `sketch` of the edges as fixed geometry, the path its curves; a section of an object's closed planar edges → such a sketch's region, of one vertex → a fixed `point` section; the objects of edges or a vertex only Part extrusions and sweeps use are `included`; `partial` | as for sketches |
| Part Sweep, the remaining inputs (mitcad#548) | a conical Part Helix spine (Angle) → its stored curves as a `fixed_curves` path; edges in no plane of an object without a body → a `fixed_curves` path; one section of an open planar wire → a surface `sweep` of its fixed sketch's `curves`, of a wire in no plane → a surface `sweep` of `fixed_curves` (FreeCAD makes no caps of either); spines and sections of PartDesign features' results → their Body's body's `edges` and faces (the Body replayed for them); the spine and sections make no copy of a body and use none up; several sections of open wires or wires in no plane, and a section of several wires, fall back with that reason | as for sketches |
| Pad, Pocket, Revolution, Groove of several faces (`AllowMultiFace`, mitcad#543) | one `extrude` or `revolve` per face (`profile_face`), the first with the feature's operation, the others joined to it (named " (face 2)", …), as many as there are (mitcad#547) | as for one face |
| Part Cut, Fuse, MultiFuse, Common, MultiCommon | `combine` (the first operand the target) | |
| Part Fillet, Chamfer | `fillet` / `chamfer` of the edge list: a fillet's edges of one radius a `constant` set, each edge of two radii a `variable` set of its own from the first radius at the vertex where FreeCAD's edge starts (`start_vertex`) to the second (mitcad#539); unequal chamfer sizes `two_distances` | `flip` both ways; a fillet edge without a start vertex here (closed) its radii either way |
| Part Mirroring | `mirror` of the source's body (plane Base, Normal or 1.0's MirrorPlane), then a base feature without bodies that removes the source's body | |
| others (binders, Draft objects, plain shapes, …) | a base feature of the stored shape (scripted objects and plain shapes: `fallback_group` `no_counterpart`) | |

## Extend to Meet in a sketch

| command | fields | result |
|---|---|---|
| `sketch.extend_to_meet` | `sketch`; `a`, `at_a` [x, y]; `b`, `at_b` [x, y]; `result` (a number, 0 by default) | the editing commands' fields, `joined` (the shared point), `results` (how many results there were), `result` (the one taken) |

## Selection sets

| Query | Fields | Result |
|---|---|---|
| `selection_sets` | | every set in the order added: `name`, `members`: each with `kind` (`body`, `component`, `feature`), its reference (`body` or `feature`), `occurrence` (the path, `""` in the root), `path_name` (`Arm:1/Pin:2`, when placed by an occurrence), `component` (the component it is in), `name` (its current name: the body's, the feature's, the occurrence's), `type` (a feature's type: `sketch`, `extrude`, `joint`, …), `exists` (its item is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body that is not at the marker) |

## The outline set

The `sketch` query gives `outline_set` (region keys) and `curves_cross`;
each row of the `profiles` query gives `outline` (true or false) for a
region the sketch's own curves bound in a sketch without crossing curves,
and `curves_cross: true` for every region of a sketch with them. A row
with `"outline": false` is what Show profiles draws without fill.

## Conic curves in a sketch

- **The `sketch` query** shows a conic with its fields, its spline form
  for a reader that wants one (`degree` 2, `control`: the point ids
  `[start, apex, end]`, `weights` `[1, w, 1]`), `rho_parameter` and
  `rho_expression` when it follows a parameter, and its solved `geometry`
  as a spline's (`degree`, `control` positions, `weights`, empty for a
  parabola, `knots` `[0, 0, 0, 1, 1, 1]`).

## Equation curves in a sketch

| command | fields | result |
|---|---|---|
| `sketch.equation_curve` | `sketch`; `mode` (`explicit`, the default, `parametric` or `polar`); the mode's formulas as texts: `y` (explicit, of `x`), `x` and `y` (parametric, of `t`), `r` (polar, of the angle `t`); `start`, `end` (the range: an expression, or a number as commands give values: an explicit curve's `x` in mm, a polar curve's angle in radians, a parametric curve's `t` plain); `tolerance` (mm, 0.01 when left out, from 0.000001 to 10); `construction` (false); `variable_unit` (`none`, the default, `length` or `angle`: [a variable with a unit](#equation-curve-variables-with-a-unit-mitcad2264)) | the editing commands' fields, `made` (the curve), `curve`, `points` (its points in order), `point_count`, `closed`, `deviation` (the largest distance of the spline from the formulas found, mm), `capped` (the points reached the most a curve takes with the deviation still above the tolerance) |
| `sketch.edit_equation_curve` | `sketch`, `curve`; any of `mode`, `x`, `y`, `r`, `start`, `end`, `tolerance`, `construction`, `variable_unit` (each left out stays as it is; the formulas a new mode does not use are dropped) | as `sketch.equation_curve`'s, without `made` |

- **The `sketch` query** lists them as `equations`, each record with
  `point_count` and `variable` (`x` or `t`).

### Equation curves in a sketch > Equation curve variables with a unit

- **The definition** names `"variable_unit": "length"` (or `"angle"`) in
  the record; a plain variable's record has none, as before. The `sketch`
  query's `equations` give every record's `variable_unit` (`none` too).

## Tutorial pages read the design

Every query may name the design, `"design": "<name>"`, which must be the
window's (its file's name, as the bridge's `state` gives it). Refused in
words: a command (`cmd`), another query, a field the query does not
take, another design, a sketch or feature the design does not have, and
`sketch` without `name` while no sketch is open.

## Construction sets

| Query | Fields | Result |
|---|---|---|
| `construction_sets` | | every set in the order added: `name`, `component`, `component_name`, `active`, `members` in the order they joined: each with `kind` (`feature`, `body`), its uid (`feature` or `body`), `name` (its current name), `type` (a feature's: `sketch`, `spatial_sketch`, `construction_plane`, …), `exists` (its item, or the feature that made the body, is in the design) and `active` (false for a feature suppressed or after the timeline marker, and a body not at the marker) |

## Curvature comb

An item is one of:

- a sketch curve, `{"sketch": "F1", "curve": "c3", "occurrence": "O1"}`:
  the curve as the sketch solves now (the evaluation's solve when it is
  of the definition and values there are now, else solved as the
  `sketch` query solves), placed in the design by the sketch's frame and
  its component's occurrence (left out: its only placement). With
  `in_sketch` it stays in the sketch's coordinates (z = 0). A sketch on a
  cylindrical or conical face has its combs in its flat coordinates only
  (`in_sketch`); placed, its item answers an error;

- `{"geometry": {...}}`: a sketch curve's geometry as the `sketch` query
  writes it (a line's `start` and `end`; `center` and `radius`, an arc's
  also `start_angle` and `end_angle`; an ellipse's `major_radius`,
  `minor_radius`, `rotation`; a spline's `degree`, `control`, `weights`,
  `knots`), combed in those coordinates: sketch mode sends the curves it
  has just read, so that a drag's steps are combed without solving the
  sketch again.

## Profile Boundary

The face's outline a sketch got when it was made (a projection with
`"automatic": true`, mitcad#2051) is an automatic boundary: it does not
split an area the sketch's own curves close ([Profile
selections](#profile-selections), mitcad#2197). With bosses standing on
the face, the outline holds their circles, and an inset of the outline
(drawn, or an offset of its lines) is then one profile with the bosses'
footprints inside it. Profile Boundary chooses curves of the outline that
bound profiles as the user's own curves do, while they stay curves of the
linked outline:

| Command | Fields | Result |
|---|---|---|
| `sketch.set_profile_boundary` | `sketch`; `curves` (curves of the sketch's automatic outline, `c12`); `boundary` (default true: they bound profiles; false: they are automatic boundaries again) | the editing commands' fields; one undo step `Profile Boundary in Sketch3`; a curve that is not of the automatic outline (a drawn curve, a projection the user made, which bounds profiles already) is refused in words (`only curves of the face's outline that the sketch got when it was made can be chosen to bound profiles`, the curve's id in the detail) and nothing changes |

- The choice is the projection's `boundaries` (`["c12", "c14"]`, sorted,
  left out when empty), saved with the design and shown in the `sketch`
  query's `projections`.

## Bead

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces (the bead's face) |
| `curves` | the sketch's lines, arcs and circles: the centre lines. Those meeting end to end make one bead; separate chains are separate beads of the feature |
| `profile` | `round` (default: a circular arc across, at most half as deep as it is wide), `u` (flanks normal to the face, a bottom of radius `width / 2`), `v`, `trapezoid` (flanks at `angle`, a flat crown) |
| `width` | across the bead on its face, between the lips' virtual sharps |
| `depth` | from the face to the crown's virtual sharp |
| `direction` | `out` (default): the face stands out, a rib on its side; `in`: the face is pressed in, the rib on the other side |
| `ends` | `round` (default: the section turned half a turn about the end) or `run_out` (a straight ramp from the face up to the crown) |
| `run_out` | a run-out's length along the centre line between its virtual sharps (default: the width) |
| `angle` | a trapezoid's flank angle to the face (default 60 degrees) |
| `radius` | the inside radius of the bead's bends (default: the rules' bend radius) |

## Trace Image

| Command / query | Fields | Result |
|---|---|---|
| `trace_image_reference` | `name` (the image reference), `sketch`; `mode` (`whole`, the default, `region`, `magnetic` or `corridor`) with its inputs; the settings below | the sketch edit's fields (`entities`, `constraints`, `status`, …), `curves` (the curves made, `c<n>`, path by path), `relations` (horizontal, vertical and tangent relations added), `lines`, `arcs`, `circles`, `splines`, `loops` (closed outlines), `deviation` (mm: the largest distance of a traced point from its curves), `tolerance`, `least_size`, `pixel_size` (mm, the image's pixel in the sketch), `detected` (what `auto` chose, or null), `level` (the ink's level used, 0 to 1), `left_out` (outlines and lines smaller than the least size), `warnings`, `notes` |
| `image_reference_trace` query | the same | `curves`: per traced path `{closed, curves}`, each curve `{type: line, start, end}`, `{type: arc, center, start, end, ccw}`, `{type: circle, center, radius}` or `{type: spline, control, knots, closed}` in the sketch's coordinates; `paths`: the traced paths before fitting, `{points, closed}`; and the counts and settings as the command's. Changes nothing (a tool's live preview) |

## Paste a sketch as a new sketch

| Command | Fields | Result |
|---|---|---|
| `paste_sketch` | `sketch` (the planar sketch's uid) | `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name) |

## Contour Roll

- `curves`: lines and arcs of `sketch` joined end to end, in the order
  the profile runs (the first runs away from the second). They are the
  sheet's surface on the rules' reference side, as a `sheet_contour`'s
  chain is; the material lies the rules' thickness to the right of the
  profile seen from the sketch's front (`side: "left"`: to its left). A
  corner between two lines is the virtual sharp of a bend of the rules'
  bend radius (`radius`: the bends' inside radius), the lines set back
  from it as a Contour Flange's are; arcs are taken as drawn and must run
  on tangent to the curves beside them (`the profile turns a corner
  beside an arc: …`). An arc whose inside radius would be 0 or less is
  refused (`an arc of the profile is tighter than the sheet's thickness:
  …`).

## Sketch conflict messages as whole messages

A sketch's conflict texts ([Conflicting
constraints](#conflicting-constraints), mitcad#1566) and its partly
redundant items ([Rounded corners of offsets and partly implied
constraints](#rounded-corners-of-offsets-and-partly-implied-constraints),
mitcad#1992) are failures' texts (`notice::FeatureError`): what a person
reads is one whole message for each case, with only counts as values, so
that the application translates it as one (`docs/translations.md`); the
sentences that name the constraints and dimensions in words stay the
text's detail, which agents, the log and `notice::FeatureError::agent_text`
read. The items themselves are painted, as before: the refusal's
`[conflicts: …]` line, the `sketch` query's `conflicts`, a notice's
`target`.

- **A partly redundant item** (`conflict::partly`, information in the
  `sketch` query's `notices`): one message for each kind of constraint
  and dimension and for one or several degrees of freedom (`the Symmetry
  partly repeats the others; it still removes one degree of freedom`,
  `the radius partly repeats the others; it still removes 2 degrees of
  freedom`); its `target` paints it, `partly_redundant` gives its id and
  count.

## Punch

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `sketch` | a sketch on the front or back surface of one of its flat faces |
| `points` | the sketch's points (`"p3"`) or the centres of its circles and arcs (`"c5"`), or coordinates in it (`[x, y]`): one form at each; all on the face holding the first |
| `form` | `louver`, `dimple`, `knockout`, `lance` or `flanged_hole` |
| `length`, `width` | a louver's or a lance's length (along the form, at `angle`) and width (across), on the face |
| `height` | how far a louver, a lance or a flanged hole's collar stands out of the face |
| `diameter` | a dimple's diameter on the face (its lips' virtual sharps), a knockout's disc, a flanged hole's hole (at the collar's top) |
| `depth` | how far a dimple stands out of the face (its top) |
| `draft` | a dimple's wall (default 30 degrees) or a flanged hole's collar (default 0) slanted from square to the face; a slanted collar is a countersunk form |
| `radius` | the inside radius of a dimple's bends (default: the rules' bend radius) |
| `tabs`, `tab_width`, `slot` | a knockout's tabs holding its disc (1 to 12, default 2), each tab's width on the disc's rim (default twice the thickness) and the slots' width (default the thickness) |
| `open_side` | a louver's open side, `left` (default) or `right` of its length seen from the side it stands out of |
| `direction` | `out` (default): the forms stand out of the sketch's face; `in`: out of the other surface (the face pressed in) |
| `angle` | the forms' length from the sketch's x axis (default 0) |
| `clearance` | how far every form keeps clear of the face's bends (default twice the thickness and the rules' bend radius) |
| `flat` | how the Flat Pattern draws the forms: `formed` (default: the outline on the face and the inner lines, a louver's or a lance's creases where its ends reach the top, a dimple's top, a knockout's slots, a flanged hole's hole and collar), `footprint` (the outer outline only) or `mark` (a cross at each point, along the form's axes) |

## Contour Flange on an edge

- `sketch` and `curves`: the cross-section, sketch lines joined end to end
  into one open chain, listed in any order. The sketch lies in a plane at
  right angles to the edge that crosses it, and the chain starts on the
  edge: on its corner line on the panel's front surface or on its back
  surface (within 0.001 mm). That surface is the one the chain stands for,
  carried on through the bends: each corner, the first one where the chain
  leaves the panel among them, is the virtual sharp of a bend of the rules'
  radius (or `radius`), and the material stays on the panel's side of the
  chain. A bend towards the panel's back has its front outside: on the
  front the chain is set back from its corners by the outer setback `(r+t)
  tan(a/2)`, on the back by the inner one `r tan(a/2)`, and the other way
  round for a bend towards the front. Line `k`'s wall is its length less
  the setbacks at its two ends; the first bend's tangent line lies its
  setback inside the panel, which is cut back to it, as Flange's position
  Inside (outer setback) or Outside (inner setback) cuts.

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

## Contour Roll joined to a sheet's edge

The `contour_roll_join` query answers which sheet body a roll with this
profile (`sketch`, `curves`) would join: `{"body": "F3.b0"}`, or
`{"body": null}` when the profile is not one line or lies along no free
straight edge of a valid sheet as above (a sheet of a contour roll or a
lofted flange is not offered). The Contour Roll panel asks it when the
profile is picked.

## Parameters by model location

A path is the list of its places from child to parent, each `{kind,
uid, name, occurrence, feature}`:

- `sketch`: the sketch whose dimension or value it is, or the sketch a
  feature uses (one path per sketch the feature uses);

## Lines and arcs that follow their snaps, and Hatch

**Hatch.** `"type": "hatch"` with a `view`, `at` (a sheet point inside
the area), `angle` (45 (default) or 135 degrees) and `spacing` (paper mm,
0.5 to 20; default 2.5, section hatching's plain one): the area of the
view around `at` that its visible edges (lines, arcs and circles as they
are, polylines as lines, B-splines as themselves) and its own lines and
arcs as drawn close, found with the sketches' region finder
(`mitcad_model::sketch::regions`): the area the point lies in, its holes
left out. The point is kept in the view's coordinates and the area found
again on every draw, so it follows the design. Drawn by
`hatching::draw` on the hatch pen in its group (`sketch`, `A<id>`), so it
is in the sheet and in every export and print as section hatching is
(DXF and DWG on the `HATCH` layer). Where no area closes around the
point it is `broken: true` with "no closed area lies around its point: …"
and listed beside the view. `edit_drawing_annotation` takes `angle`,
`spacing`, `at` and `move`; `delete_drawing_annotation` deletes it.
Refused: on the sheet ("a hatch is drawn in a view"), `points`, a pen, a
text or a height, a spacing out of range, `angle` or `spacing` on
anything else.

The `drawing` query lists a hatch in its file form with `view`, `label`
(`hatch`) and `box`, and each line's and arc's references in its file
form. Files: a line's `from_ref` and `to_ref`, an arc's `center_ref`,
`start_ref` and `end_ref`, each left out when none (a file of before
reads, draws and saves as it was; a file with references is not read by
an older MitCad, `deny_unknown_fields`); a hatch `{"type": "hatch", "id":
7, "at": [x, y], "angle": 45, "spacing": 2.5}` in a view's `sketch`; a
sheet's own `sketch` holds neither.

## Punch: forms of components and vertices as points

| Field | Meaning |
|---|---|
| `form` | also `component`: a form of the user's own |
| `tool` | with `component`, needed: the body pressed into the sheet, the form's outside, read in its own component's coordinates, standing on that component's XY plane (the face) and rising along its Z axis (out of the face, as `direction` says); its X axis is the form's length (`angle` turns it) |
| `cutter` | with `component`, optional: a body cut through the sheet as it is, in the same coordinates (a hole, a slot, a louver's opening) |
| `vertices` | vertices (`{"body", "vertex"}`) of bodies of the punch's component lying on the panel's front or back surface (within 0.00001 mm) and on its material: one form at each too, after the sketch's points |
| `sketch` | may be left out when the points are all `vertices`: the first vertex then decides the face and the surface the forms stand out of, and `angle` turns the forms from the face's own x axis (the axis a sketch made on the face gets) |

Code: `core/model/src/features/sheet_punch.rs` (`tool`, `cutter`,
`vertices`, the optional `sketch`), `core/model/src/sheet/punch.rs`
(`PunchShape::Component`, `SheetPunch::outline`),
`core/model/src/sheet/folded/punch.rs` (`place`, `component_tools`),
`app/commands/SheetCommands.cpp` (Punch: Form From Component, its options,
vertices as points), `app/MainWindowSheet.cpp` (`showFlatForms`),
`app/OcctViewer.cpp` (`setFlatForms`). Tests: `core.model`
(`sheet/punch_tests.rs`: a component's form's footprint, outline and mark),
`core.model.sheet` (`sheet_punch_form_tests.rs`: a library part with
options as a form at four points, kept, saved and reopened, following its
option, the Flat Pattern's three ways; a dimple at a vertex without a
sketch; the refusals), `cli.sheet_punch_form` (OCCT: a component's boss
and pin at four points, the volumes, the boss's height changed), the UI
test `tools/ui-sheet-punch-test.sh` (dimples picked at four points, the
plate shown flat with the forms formed, as footprints and as center marks,
the form changed to a component's).

## Selectable bodies and sketches

| Command | Fields | Result |
|---|---|---|
| `set_selectable` | `body` (`F2.b0`) or `sketch` (`F4`, a 2D or 3D sketch), exactly one; `occurrence` (the occurrence that places it, a path from the root, `O1/O4`; empty or left out for the root's); `selectable` | undo step `Make Body1 Unselectable` / `Make Body1 Selectable` unless nothing changes; nothing recomputed; neither or both of `body` and `sketch`, a body that is not there at the marker, a feature that is no sketch and an occurrence path that is not there are refused |

## Survey point clouds

**`extract_contours`** `{"name", "interval", "cell", "base"?, "tolerance"?,
"boundary"?}` (mm; `boundary` a polygon of `[x, y]` in the design's XY
plane, the whole cloud without it): every point the cloud keeps, taken
into the design at the marker (Z up), goes into a grid of `cell` (at most
8000000 cells: `an analysis cell of … mm makes about … cells over the
area, more than the 8000000 worked on: choose a larger cell`); a cell's
height is its points' mean, a cell without points with points in at least
half its eight neighbours takes their mean (three rounds). For each level
`base + k * interval` strictly between the lowest and highest heights (at
most 200), marching squares between the cells' middles give the contour,
thinned within `tolerance` (a quarter of the cell by default), as a sketch
on a horizontal plane at that elevation in the root component, named
`Contour <elevation> mm`, its lines the sketch's own. One undo step
`Extract Contours` for all; a refusal or a cancel takes everything back.
No level crossing the ground: `no contour elevation falls between the
ground's lowest and highest heights: choose a smaller interval`. The
answer: `sketches` (`sketch`, `elevation_mm`), `lines`, `segments`,
`low_mm`, `high_mm`, `points` (read in the grid), `cells`, `filled`.

## Selectable of a whole occurrence

`set_selectable` ([Selectable bodies and
sketches](#selectable-bodies-and-sketches-mitcad3244)) also takes an
occurrence alone, with neither `body` nor `sketch`: `{"cmd":
"set_selectable", "occurrence": "O1", "selectable": false}`, a component
row's **Selectable** (GitHub mitcad/Mitcad#1059). Undo step `Make Part:1
Unselectable` / `Make Part:1 Selectable` (the occurrence's name) unless
nothing changes; nothing recomputed; an empty path or one that is not
placed is refused.

## Assembly projections and Freeze Projection

- **`assembly_projections`** (query of the design): `assemblies`, one per
  assembly file: `assembly` (the recorded path), `file` (where it is
  followed to, null when it is not there), `problem` (why not, in words:
  moved or deleted, outside the project), `sketches`, and `requests`, what
  each projection needs: `sketch`, `index`, the record's places,
  `direction` (the sketch's normal in the design) and `design`.

- **`assembly_projection_sources`** (query of the assembly's document):
  `sources`, for each request in its order `sketch`, `index`, `curves` in
  the design's coordinates (`{"line": …}`, `{"conic": …}`, `{"point": …}`,
  as `Curve3` serializes), `transform`, or `problem` in words: the linked
  component or its placement gone, the design no longer linked there, the
  placement, body, face or edge gone, a circular reference; with
  `check_names` (a repair) also placements of other names.

- The `sketch` query lists a sketch's `assembly_projections`.

## Local section boundaries

`add_local_section` (and each entry of `local_sections`) also takes:

- `sketch_at: [x, y]`: a sheet point on a line or arc drawn in the view
  (`add_drawing_annotation` `type` `line` or `arc` with `view`), within 3
  mm of paper: the boundary is the closed loop of the view's drawn lines
  and arcs through the nearest one whose ends lie within 0.5 mm of paper
  of each other (drawn lines' ends meet only as near as they were
  clicked), made to meet exactly by moving a line's end to the other's
  (two arcs must meet within 0.00001 mm), or a whole circle alone. Its
  shape is `sketched`; the loop is kept in the local section (`sides`)
  and, since mitcad#3614, linked to the lines and arcs (`sketch`, see
  "Linked sketched local-section boundaries" below): later edits of the
  lines move it. The lines stay drawn as they are. No `boundary` with
  it.

## Linked sketched local-section boundaries

Follow-up of mitcad#3589 ("Local section boundaries"). A sketched
boundary picked with `sketch_at` is linked to the lines and arcs drawn in
the view that it runs along: the local section keeps their ids as
`sketch` (in the loop's order, the line clicked on first, run the way it
is drawn) beside its `sides`, in the `drawing` query and in files.

- **Given again:** `add_local_section` and each entry of
  `local_sections` take `sketch: [id, …]`, the ids of lines and arcs
  drawn in the view (as the query lists a linked one's `sketch`), in
  place of `sketch_at`: the closed loop of those, from the first, linked.
  So `local_sections` can give an existing sketched boundary again (with
  another depth, beside the others). Refused in words: an id that is no
  line or arc drawn in the view, one given twice, lines and arcs that do
  not close a boundary, branch or close before the last one, `sketch`
  with `sketch_at`, corners or another `shape`.

- Files saved before keep their sketched boundaries without `sketch`:
  copies, which edits of the lines do not move, as before.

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

## Duplicating drawing sheets and copying sheet items

`copy_drawing_items` gives the selected items as the design file keeps
them: whole views (with their annotations, the lines, arcs, texts and
hatches drawn in them and their local sections), annotations and drawn
items of views not copied (`view_items`, each with its view's id), text
notes (`notes`) and what is drawn on the sheet (`sketch`), with `anchor`,
the middle of their places (views' places, tables' corners, notes' and
drawn items' points). An id the sheet does not have, or nothing at all,
is refused.

## Convert to Curve

| Field | Type | Meaning |
|---|---|---|
| `sketch` | feature uid | The sketch. |
| `curves` | curve ids (`c11`, …) | The pieces, in any order: at least two lines (an open chain, or a simple closed loop of three or more), or exactly one line and one arc, elliptical arc, open spline, open fitted spline or conic joined at one end. |
| `tolerance` | mm, optional | How far the spline may be from the path, both ways (the path's samples to the spline and the spline's to the path, along every piece and at the joins). Left out: 5% of the median nonzero piece length (`to_curve::default_tolerance`). Zero or less: "the tolerance must be greater than zero". |

Code: `core/sketch/src/to_curve.rs` (`SketchEdit::curve_chain`,
`SketchEdit::convert_to_curve`, `default_tolerance`),
`core/model-api/src/sketch_convert_curve.rs` (the command and the
later-feature check). Tests: `core/sketch/src/to_curve_3633_tests.rs`
(an arc of seven lines in shuffled order, two lines, a line and an arc in
both pick orders, a line and a spline, a closed 12-gon, attached ends,
the fork, joint, disjoint, single-piece, circle, outside-constraint,
dimension, fixed and tolerance refusals);
`core/model-tests/sketch-curves/src/sketch_convert_curve_3633_tests.rs`
(undo and redo, a closed loop extruded, a later extrude's profile and an
outside constraint refused, an attached end kept);
`cli.sketch_convert_curve_reported`
(`tools/cli/sketch-convert-curve-reported-test.py`, the real kernel): the
reported case of MitCad Cloud report #1265, an open path of seven joined
lines rebuilt by `tools/cli/tests/convert_curve_reported_rebuilt.json`
and saved as `seven-line-path-rebuilt.mitcad` (its SHA-256 printed for the
private test files' journal), and, from `cloud-1265/` under
`MITCAD_MITCAD_REPORTED`, the reporter's own design (an open path of seven
joined lines of 32 to 46 mm, a default tolerance of about 1.77 mm), taken
out of the report's archive by content id, and each loose design there:
the path, found from the `sketch` query alone
and given in reverse order, becomes one spline on its two end points
within the default tolerance (measured again both ways by the test),
nothing else in the sketch changes, the spline stays after a save and an
open, and Undo and Redo take it back and again.

## Guided copies and size increments of sketch rectangular patterns

GitHub mitcad/Mitcad#1170: a row of copies that follows a curve, and
copies whose size changes by a step. A sketch `rectangular` pattern takes
two optional fields, in `sketch.rectangular_pattern` and in the stored
record (left out when unset; no new file version, and an older MitCad
refuses a design with one, as an unknown field):

- **`sketch.edit_pattern`** takes `guide` and `size_increment` of a
  rectangular pattern in the same form, `null` taking either away (left
  out: kept); a circular pattern refuses them. The `sketch` query lists
  both on the pattern, with the step among `values`.

## Positions of an assembly

- `set_projection_position` `{sketch, projection, position?}`: the
  Position a linked projection of another component's body sees its
  source in, picked again (the index in the `sketch` query's
  `projections`); `position` null or left out: the design as it is. One
  undo step; the projected curves follow.

## A sketch's curves in an IGES file

The kernel builds the body with `Kernel::free_curves` (one edge per
curve, `geometry::free_curves` from the sweep family's
`detail::model_edge`) and writes it with `write_file` as an IGES body
without placements. File › Export offers it with IGES and a design that
has sketches: Source Bodies (the default) or Sketch, the sketch, and the
file's Unit ([app/COMMANDS.md](../../../app/COMMANDS.md#a-sketchs-curves-in-an-iges-file-mitcad3540)).
`mitcad-cli export-sketch <design> <sketch> <out.igs>` and the MCP
server's export with `format` `iges` and `sketch` write it too.

## Printable Circle

- Fields: `sketch`; `center`, a point input (an existing point `"p3"` is
  the centre; `[x, y]` makes one, its coordinates may be expressions);
  `diameter` (a value: a number in mm, a parameter's name or an
  expression); `cap_angle` (a value: a number in radians, a text with a
  unit such as `"120 deg"`, a parameter's name or an expression; 90
  degrees when left out); `construction` (bool, default false: the
  outline is construction geometry; the axis is construction either way).

## Projection Link of projected geometry, and what a projection reused

- Deleting or converting an entity takes it out of its remembered record,
  which goes with its last entity, as with `projections`. Save Component
  and reparenting rewrite the records' links as the linked ones'; a copy
  of the sketch into another component remembers no sources. The `sketch`
  query lists `unlinked_projections` when there are any.

## A local section's depth picked on a view across it

`edit_drawing_view` also takes `edit_local_section: {"index": k, …}`: the
`k`-th local section changed in place, what is left out kept:

- `boundary` with `shape`, or `sketch_at`, or `sketch` (as
  `add_local_section` takes them): its boundary drawn again; its depth
  value and its depth's pick kept. `shape` alone: the same corners run
  another way (not to or from `sketched`).

## Offset's Maintain Source Construction Mode

- Stored with the offset: the `offsets` record of the sketch definition
  (and of the `sketch` query) has `"keep_construction": true`; an
  offset without it (every offset made before) leaves the key out and
  makes ordinary copies, as before.

## A sketch's own warnings in the sketch query

The `sketch` query tells which of its `warnings` the sketch feature has
itself and whether they are acknowledged, so that a client acknowledges
them where it shows them (the Sketch Palette while the sketch is edited,
GitHub mitcad/Mitcad#1358):

- `feature_warnings`: how many of `warnings` (and `warning_messages`,
  `warning_entities`), from the first, are the feature's own, the ones
  the `timeline` query's notices give it. The rest are the query's own
  (the solve's redundant constraints, one per offset, pattern or the
  sketch). 0 for a sketch without warnings and for one that fails.

- `warnings_acknowledged`: true while those are acknowledged, as the
  `timeline` query's `acknowledged` (false otherwise, also without
  warnings).

## The `.sc` import's offset outlines

Code: `core/import-solidcraft/src/sketch_offsets.rs`, `sketch.rs`
(`profiles`, the retry in `sketch`). Tests: `sketch_offsets_tests`
(`core/import-solidcraft/src/`), the design
`core/solidcraft/tests/designs/sketch-offset-band.solidcraft.json` (ctest
`solidcraft.designs`).

## Sketch Rectangular Pattern's Distance Type

`sketch.rectangular_pattern` and `sketch.edit_pattern` take, per
direction, what the direction's `spacing` value is (GitHub
mitcad/Mitcad#1360):

- **Counts follow.** The count is computed whenever the patterns are
  synced (every sketch edit) and stored in the pattern. An edit whose
  solve gives the originals another width syncs and solves again; an
  evaluation with parameter values set outside the sketch (the extent, a
  dimension of the originals) makes the definition again for that
  evaluation when the count or the width changed, as an offset is made
  again (the `sketch` query and the next edit read that definition). A
  deleted copy's instance stays in `skipped` while it is an instance.

- **Stored:** `distance_type` is written only when a direction is not
  `"spacing"`, `gap` only once made; older patterns read as before. The
  `sketch` query's patterns carry both, and `values` lists the gaps after
  the spacings and the step.

### Files and version history > Comparison of versions

| Field | Content |
|---|---|
| `identical`, `summary` | nothing differs; one line, `d3 20 mm -> 25 mm, +1 feature, 2 features modified` |
| `document` | field changes: `field`, `from`, `to` (null: not there), `text` |
| `parameters` | `kind` (`added`, `deleted`, `modified`), `name`, `renamed_from`, `owner`, `owner_name`, `from` and `to` (`expression`, `unit`, `value`, `text`, `comment`, `kind`, `owner`, `published`, `type`, `group` when the parameter is in one), `fields` (what differs; `form`: its form fields), `text` |
| `features` | in `to`'s order, deleted ones where they were: `kind` (also `moved`), `uid`, `name`, `type`, `from_index`, `to_index`, `moved`, `fields` (field changes), `values` (`slot`, `label`, `from_parameter`, `to_parameter`, `from`, `to` in mm or rad, `from_text`, `to_text`, `text`), `sketch` (`entities`, `constraints`, `dimensions`: `from`, `to` counts and `added`, `deleted`, `modified` ids; `moved`), `text` |
| `components`, `occurrences`, `bodies`, `groups`, `views`, `analyses`, `appearances`, `flat_patterns` | `kind`, `uid` (not for groups, views and analyses; the body's for Flat Patterns), `name`, `fields`, `text` |
| `geometry` | with the geometry: `bodies` (those that differ: `kind`, `uid`, `name`, `volume` and `area` as `from`, `to`, `change`, `relative`, `text`), `volume`, `area` (sums), `errors` |

## Geometry of other components

The `sketch` query shows `plane_link`. A combine's tools may be bodies of
another component the same way (tools in occurrences or `tool_links`,
[combine](commands.md#combine), mitcad#104, mitcad#544), an extrusion's and a
revolution's objects (`object_links`, [extrude](commands.md#extrude),
[revolve](commands.md#revolve), mitcad#762) and a sweep's path and guide
surfaces (`body_links`, [sweep](commands.md#sweep), mitcad#161), a pulley's or
gear's shaft (a seat's `link`, [Seats on shafts](#seats-on-shafts),
mitcad#578), and an Isoparametric Curve's face, its picked point moved
with it (`links`, [Isoparametric
Curve](commands.md#isoparametric-curve-mitcad2522), mitcad#2554). Tests: `core/model-tests/links/src/link_tests.rs`,
`core/model/src/links.rs`.

## Autoselect profile groups

Only the final item of the whole history can qualify: an evaluated,
unsuppressed sketch with closed regions, no feature using the sketch and
the timeline marker at the end. A consumer of any of its profiles,
curves or points makes the whole sketch used; suppressed consumers and
consumers beyond the marker count too. The query never searches older
sketches. Otherwise it returns `eligible: false`, null `sketch` and
`component`, and empty group lists. The application controls Solid-mode
visibility and maps the component to its displayed occurrence.

### Sheet-metal command UI and Flat Pattern DXF > DXF export

With `folds` (mitcad#2442), a pattern laid flat by triangulation also has
the lines its triangles fold along on `BEND_UP` and `BEND_DOWN`
([Approximate development by
triangulation](#approximate-development-by-triangulation-mitcad2442)).
All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.

## Design policy

| Query | Fields | Result |
|---|---|---|
| `policy` | `component` (default: the active one), `preset` and `policy` (optional: report as if set) | `component`, `name`, `active`, `policy` (the nine settings and `preset`: `hybrid`, `part`, `assembly` or null), `settings`: per setting in the order above `setting`, `allowed`, `count`, `items` (each `type`: `sketch`, `feature` or `occurrence`, `uid`, `name`, `component`, `component_name`, `others`: `uid`, `name` of the owners on the other side); `refusals`: for each blocked containment setting the reason a new object is refused; `presets` (mitcad#3547): `hybrid`, `part`, `assembly`, each `preset` and `conflicts`, the blocked settings of that preset the owner's present objects would break, each `setting` and `count` (empty: the preset fits the owner as it is) |
| `policies` | | every owner: `component`, `name`, `policy`, `violations` (count) |
| `sketch_supports` | `component` (default: the active one) | `component`; `denied`: owners whose faces and planes its next sketch (made at the marker; while the component has no sketch or modelling feature before the marker, its first, and the first-sketch settings apply) cannot be attached to, `component`, `name`, `reason`; `denied_paths`: the occurrence paths (`O1/O4`, `""` for the root) that show them, with the reason; `sketches`: the reason the component refuses sketches, or null |

## Body geometry in a sketch's plane

`{"query": "plane_geometry", "sketch": "F3"}` (mitcad#256,
`document/plane_geometry.rs`) lists the edges and vertices of the visible
bodies before the sketch that lie in its plane, in sketch coordinates:
what the sketch Dimension tool picks and the drawing tools snap to
(mitcad#258, mitcad#1967), each projected (`sketch.project`, linked) only when a
dimension or a point is made from it. The answer is an array:

- `kind`: `vertex` (`geometry.at`), or the sketch entity type the edge
  projects to, `line`, `circle`, `arc`, `ellipse`, `elliptical_arc` or
  `spline`, with `geometry` as the `sketch` query gives a curve's (a
  circle's or an arc's `center` is where a centre pick lies).

## Angle dimensions

- Without either field (sketches stored before, `sketch.chamfer`'s angle,
  commands that give neither), the dimension measures the angle between
  the directions when driven, and a driving one the angle between the
  directions or its supplement, whichever is closer to its value where the
  lines are when the sketch is solved, as before. One field alone counts
  as the other false. The `sketch` query and saved files give the fields
  only when the dimension has them.

## Projecting another sketch's curves and points

`sketch.project` takes a curve or a point of an earlier sketch as its
`source` (mitcad#904), in the form the [references to
geometry](commands.md#references-to-geometry) give sketch entities:

- Linked (`"linked": true`), each entity's projection is recorded in the
  sketch's `projections` with the entity as its `source`:
  `{"source": {"sketch": "F1", "curve": "c3"}, "entities": [...],
  "by_geometry": true}`. Entity ids stay with a sketch's entities across
  its edits, so the record follows the same curve when the source sketch
  is edited, solved again or its parameters change: at every evaluation
  its entities take the fresh geometry, each the fresh curve of its kind
  most like it. A source entity removed from its sketch makes the
  projection lost, as a body edge that is gone: its entities keep their
  last geometry, the `sketch` query marks the record `"lost": true`, and
  the sketch warns `the projection of F1/c3 does not follow it: it is
  gone, ...` (messages name the entity `F1/c3`). Unlinked, the entities
  are fixed copies with no record.

## Failed features in command results

- `edited`: the command added the feature or edited it: its definition,
  suppression or component changed, or it is the `uid` of
  `edit_feature`, `suppress_feature` or `reorder_feature` or the `sketch`
  of a sketch command (an edit of a dimension's value changes no
  definition);

## Errors

What an agent tells the user of an error in an MCP result, and what it
keeps (mitcad#1897). An error there has up to three parts, the same as a
feature's failure ([Errors: message, places and
detail](#errors-message-places-and-detail)):

| Field | What it is | Use |
|---|---|---|
| `error` | the short cause in the design's words: the feature's name and what is wrong, without topological names, region keys or coordinates (an MCP text still names an array's entry, `commands[2]`, and a failed feature's uid, `F57`) | summarize this to the user |
| `error_detail` | the same text with the exact names, ids and coordinates the short one leaves out, word for word as the model gave it; only where it differs from `error` | keep it whole for diagnosis and bug reports; do not shorten or paraphrase it |
| `places` | the faces, edges, vertices, sketch regions, points, occurrences and joints the error is about, each with its exact persistent reference (`name`, `body`, `sketch`, `at`, `path`, `feature`) | select or query that geometry with them (`model_query`, `ui_select`); a place is never replaced by a shorter label |

## Signed point dimensions

- Its value may be any finite number; a driven one measures the signed
  offset (its reference parameter and the `measured` field in the `sketch`
  query), as does a driving one added without a value.

- The `sketch` query and saved files give `"signed": true` only on a
  signed dimension, so files without signed dimensions are unchanged.

### Surface modelling > boundary_surface

A new surface body of one face `<feature>:boundary`. Each curve is a
chain of sketch curves (`sketch`, `curves`, `chain`), a chain of edges
([Chains of edges](#chains-of-edges)) or a `point`, one of them.

## The sketch's axes and origin as entities

Constraints and dimensions refer to the sketch's own x and y axes and its
origin through entities that stand for them (mitcad#500), made on demand
the first time something refers to them:

- **An axis** is a fixed construction line from the origin point (made
  first when there is none) to a fixed point 100 mm along the axis. The
  line and that far end carry `"axis": "x"` (or `"y"`) in the sketch
  definition and the `sketch` query; the origin point does not. Only the
  line's direction counts: constraints and dimensions take it as the
  infinite axis (`coincident` puts a point on it, `point_line_distance`
  is a point's distance from it, `angle` a line's angle to it, `symmetric`
  mirrors about it), and as construction geometry it bounds no profile.
  The app draws the axis across the view instead of the line and does not
  show its far end (`app/COMMANDS.md`, Sketch Dimension and the
  constraint tools).

- **Not redundant** (mitcad#877): a fixed line whose both end points are
  fixed (an axis line, a projected line) is held in the solve by its
  points' fixes alone, so the sketch's `redundant` does not list it; the
  line stays `"fixed": true` in the definition and the `sketch` query.
  So is every fixed curve made only of fixed points (mitcad#1171): an arc
  with its centre and ends, a spline with its control or fit points (as a
  projection makes them). A circle or an ellipse keeps its own fix (its
  radius), and a set of fixes that only repeat each other (a projected
  arc's three points, which its own equation ties; a projected circle's
  centre) is not listed either.

## Parameter limits

**Elsewhere.** The `document` query lists the parameters a limit changed in
`limited_parameters` (`name`, `limited`, `text`, `unclamped_text`,
`message`; left out when there are none). The `sketch` query's dimensions
have `limited` and `limit_message` when their parameter's value is
limited. The `evaluate` query with `"parameter": "Width"` evaluates the
expression as that parameter's new expression, in its unit, and adds
`limited`, `limited_value` (mm or rad) and `limited_text`; for a strict
parameter a result outside its limits rejects the query with the reason,
so a client can say at once that a typed value will be clamped or
refused.

## Text parameters

- **Sketch text.** A sketch text can follow a text parameter: the sketch
  definition's `text_values`, or `value` in `sketch.add_text` and
  `sketch.edit_text`: a text parameter's name (`"value": "Label"`), or a
  text expression (`"value": "'Box ' & GridX"`), which becomes the
  sketch's own text parameter of the text (the next free `d<n>`, comment
  `Sketch1 t9 text`, deleted with the sketch; a new expression changes
  it). `""` in `sketch.edit_text` stops the text following one; it keeps
  its string. A number parameter or a number expression there is refused.
  The text is laid out with the parameter's text, and so is an emboss or
  an extrusion of it: a change of the parameter (or of what its expression
  uses) lays the sketch out again and recomputes what uses it, and a
  change that leaves its text as it was recomputes nothing. The `sketch`
  query gives such a text its parameter's `text` and `value`:
  `{"parameter": "Label", "expression": "'6qt'", "own": false}` (`own`:
  the sketch's own parameter).

## Drawing defaults, sketches, patterns and turned views

**Lines, arcs and texts outside the model.** `add_drawing_annotation`
takes `"type": "line"` (`points`: its two ends), `"arc"` (`points`: its
centre, its start and its end, counter-clockwise from the start; an end
the way the start lies makes a whole circle) and `"text"` with a `view`
(`at`, `text`, `height`), each with `pen` (`thin` (default), `thick`,
`extra_thick` (0.7 mm, ISO 128's extra wide line, mitcad#1402), `hidden`,
`chain`; not a text's) and, instead of a view, a `sheet` (0):
points are sheet millimetres. On the sheet they are kept in sheet
millimetres (a text on the sheet is a text note); in a view in its
coordinates (model millimetres in the view's plane), so that they move,
scale and turn with the view; they pick nothing of the model and follow
nothing else. Their ids are the drawing's annotation ids:
`edit_drawing_annotation` takes `points` (as when added), `pen`, `text`,
`height`, `at` (a text's place) and `move` (a drag on the sheet), undo
steps `Add line 4 to Drawing1`, `Move arc 5 of Drawing1`, `Edit text 6
of Drawing1`; `delete_drawing_annotation` deletes them, and a view's
deletion takes its own along. The `drawing` query lists them among the
sheet's `annotations` in their file form (`type`, `id`, `from` and `to`;
`center`, `radius`, `start`, `end` in radians; `text`, `at`, `height`;
`pen`) with `view` (null on the sheet), `label` (a text's lines joined by
` / `, else `line` or `arc`) and `box`; a view lists their ids under
`sketch`. Group: `sketch` (`A<id>`). Files: a sheet's and a view's
`sketch`, left out when empty. Refused: other annotations' fields on
them, a line of no length, an arc of no size or turning backwards, a
text without its text or place, a pen for a text, `points` or `pen` for
other annotations, a text in a sheet's `sketch` in a file.

## Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- The `sketch` query: each constraint and dimension with its `active` and
  `inactive_reason` as in the definition; an inactive driving dimension's
  `measured` is its value. A spacing dimension the solve does not apply
  (its equal spacing inactive) has `"active": false` and the equal
  spacing's `inactive_reason` there, so that it is drawn as it acts
  (mitcad#723). `unmet_inactive` (only when not empty) lists
  the inactive ones the solved geometry does not meet (1e-4 mm): those
  whose activation would move it.

## Redefine Sketch Plane

- The `sketch` query's `frame` is the placed frame. Reorient Design turns
  the base frame and keeps the placement.

## Joins that touch only another component's body

The `sketch` query's `frame` is in the sketch's component's coordinates
(as the bodies of the component are); a client that draws a direction
from it in the design moves it by the `world` placement of the occurrence
it shows the sketch at (the `components` query).

## Notices

- `{"kind": "region", "sketch": "F1", "name": "r{…}"}`: a region of a
  sketch by its key (mitcad#1334; `sketch` left out where it is not
  known), which the application paints as the profile.

- **Sketches.** The `sketch` query's `notices`: a solve that did not
  converge or conflicting constraints (its `error`) an error, redundant
  constraints a warning per offset, pattern and the sketch's own
  (mitcad#1171: `An offset: 2 dimensions follow from the others`,
  `Redundant: 1 constraint follows from the others`; also in its
  `warnings`, with their entities in `warning_entities`, and the ids in
  `redundant`), a redundant constraint that still takes freedom away
  information about it (mitcad#1992, its `target` the constraint: `the
  Symmetry partly repeats the others; it still removes one degree of
  freedom`, mitcad#3159), unmet inactive constraints
  information (`Inactive constraints the geometry does not meet: k5`); the
  sketch's warnings as warnings.

## Tangent dimensions between circles

Driving ones move the geometry to the value (the solver's
`TangentCircleDistance` and `TangentPointDistance` constraints, equations
`CircleGap` and `CirclePointGap` in `core/solver/src/equations.rs`, with
their derivatives by forward differentiation); a driven one (`"driven":
true`) only measures, and the `sketch` query gives its `measured` value.

## The closed loop of a sketch curve

`{"query": "sketch_loop", "sketch": "F1", "curve": "c3"}` (mitcad#1541,
`sketch_loop.rs`, `mitcad_model::sketch::loops`) answers `{"curves":
["c3", "c6", "c8", "c10"]}`: the curves of the smallest closed loop the
curve bounds, each once, in the loop's order; what a double-click on the
curve selects in the app (app/COMMANDS.md, "Chain selection by a
double-click"). The curves of the picked one's kind (construction or
not; never both, the sketch's axes and texts left out) are arranged as
profile regions are (`core/sketch/src/regions.rs`): cut at their
crossings, dangling and bridging pieces dropped. Of the regions whose
outer loop runs along the curve, the one whose outer loop encloses the
least area (its holes counted in) gives the loop, so it passes points
where more than two curves meet: on a rectangle with a line leaving one
corner, a side gives the four sides. `curves` is empty when the curve
bounds no loop (that line, an open polyline), and for a point or an id
the sketch's curves lack. The geometry is the `sketch` query's: the last
evaluation's solve, else solved by the query, linked projections where
their sources are now; a sketch that does not solve is an error.

## 3D sketches: `spatial_sketch` and `sketch3d`

A 3D sketch holds points with three coordinates and lines, arcs, circles
and splines through them, in a frame that follows its support (an origin
plane, a construction plane or a planar face of the active component). It
is a feature type of its own, `spatial_sketch`, with its own commands
(`sketch3d.*`) and query (`sketch3d`): the planar `sketch.*` commands and
the `sketch` query keep their meaning and refuse a 3D sketch (`3DSketch1
(F2) is a 3D sketch: the sketch3d.* commands edit it`), and the `sketch3d`
commands and query refuse a planar one. A 3D sketch's closed loops in its
sketch plane bound profile regions as a planar sketch's do
([below](#profile-regions-of-3d-sketches-mitcad1550)). The model side
is `core/sketch/src/spatial.rs` (definition, solver adapter, output),
`spatial_edit.rs` (its edits) and `core/model/src/document/spatial_sketches.rs`;
`docs/architecture.md`, "3D sketches", says how they fit together.

### 3D sketches: `spatial_sketch` and `sketch3d` > Fillet of 3D sketches

`sketch3d.fillet` rounds the corner between two lines of a 3D sketch that
share an end with a tangent arc of a radius, the bend of a tube route:

| Command | Fields | Result |
|---|---|---|
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a planar sketch into a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert` | `sketch` (a planar sketch) | the same feature as a 3D sketch with its ids kept: `kept`, `in_plane`, `coincident`, `fixes`, `on_sketch_plane`, `attachments`, `references`, `dropped`, `rewritten` and `status` (below); refused as a whole, naming the features in the way |

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a 3D sketch back into 2D

| Command | Fields | Result |
|---|---|---|
| `sketch3d.convert_to_2d` | `sketch` (a 3D sketch) | the same feature as a planar sketch with its ids kept: `kept` {`points`, `curves`, `texts`, `constraints`, `dimensions`}, `dropped`, `projected`, `notes`, `rewritten` [{`uid`, `name`}] and `dof`; refused naming what lies out of the plane or the features in the way |

## Copy and paste of 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.paste` | `sketch`; `fragment` (a `sketch_fragment` answer's, of a 3D or a planar sketch); `at` [x, y, z] (where the base point goes: where it was for a 3D sketch's copy, the origin for a planar one); `plane` (`xy`, `yz` or `zx`: a planar copy's plane through `at`, `xy` by default) | one undo step `Paste in 3DSketch2`; `made` (new points, curves and texts in the fragment's order), `kept`, `left_out`, `dropped` (linked references left out), `values`, `warnings` (in words), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

- **The fragment** has `curves` and no `entities` (a planar fragment always
  has `entities`): that tells the two apart. `sketch` is the sketch it was
  copied from; `base` the first selected item's first point (a line's or
  an arc's start, a circle's centre, a spline's first point, a text's
  anchor) in local coordinates.

## The order of a sketch's items

The `sketch` query's `order` (mitcad#1492) lists the ids of the
sketch's points, curves, constraints and dimensions (`p1`, `c3`, `k1`,
…) in the order they were made; sketch mode's list of the sketch's
work steps in the timeline's place follows it ([The work steps of a
sketch](#the-work-steps-of-a-sketch), mitcad#1750;
[app/COMMANDS.md](../../../app/COMMANDS.md), "The sketch's work steps in
the timeline's place"). Texts, patterns, offsets and
projections are not listed.

## The work steps of a sketch

- **Without steps.** A design saved before the steps were recorded, an
  import (`.f3d`, FreeCAD, `.ipt`, …), and a sketch added whole with
  `add_feature`, have none; an `.svg` or `.dxf` inserted with
  `sketch.import_svg` or `sketch.import_dxf` is one step. The `sketch`
  query lists each point, curve, constraint and dimension no step holds
  as a step of its own, without `id` and `kind` (a text no step holds is
  not listed). Nothing is migrated: such a sketch's later edits record
  their own steps beside its items.

The `sketch` query's `steps` lists them in the order they were made: each
recorded step where its first item comes in [the
order](#the-order-of-a-sketchs-items), after every recorded step made
before it (a step that made no point, curve, constraint or dimension, a
text's or a trim that only shortened a curve, comes before the next
recorded step, or last), each item no step holds where it comes. Each has
its `items` (made or changed) in that order, then its texts; a step that
changed curves also `changed`:

```json
"steps": [
  {"id": "s1", "kind": "project", "items": ["p1", "p2", "c3", "p4", "c5"]},
  {"id": "s2", "kind": "rectangle", "items": ["c6", "p10", "p11", "k1", "…"]},
  {"id": "s3", "kind": "trim", "items": ["c3"], "changed": ["c3"]},
  {"id": "s4", "kind": "add_text", "items": ["t20"]},
  {"items": ["p21"]}
]
```

## Show Dimensions of a sketch

| Command | Fields | Result |
|---|---|---|
| `set_sketch_dimensions_shown` | `sketch` (a planar sketch, `F3`), `shown` | undo step `Show Dimensions of Sketch1` / `Hide Dimensions of Sketch1` unless nothing changes; nothing recomputed; a feature that is not there, or one that is not a planar sketch (a 3D sketch, a plane), is refused |

## References between the entries of a command array

MCP's `model_command` runs an array of commands in order as one undo step
(`docs/mcp.md`, "Command arrays"). A later entry uses what an earlier one
made without predicting its ids:

- **Points at the inputs.** A drawing command's result has `inputs`, the
  point at each point input as written ([Sketch
  commands](commands.md#sketch-commands)); a first key the result lacks is looked up
  there, so `l1.end` is `l1.inputs.end`, and `outline.points.0` is a
  spline's first point. They are the ends as the caller wrote them,
  whatever the stored orientation: arcs are stored counter-clockwise, so
  a clockwise arc's definition (`start`, `end`) and the `sketch` query's
  `geometry` run from the `end` written to the `start` written, but
  `a1.start` is still the point at the `start` written and `a1.end` the
  point at the `end` written. A centre-mode arc's `end` is a direction
  (a position only), and its `inputs.end` is the end point the arc made
  on that side, so `a1.end` is the arc's end in every mode and either
  turning direction (mitcad#3713). An input where the command makes no
  point of its own (an arc's `through`) is `null`.

What is checked:

- **Right before its entry:** a path the result lacks (the error lists the
  keys it has and its `inputs`), `null`, and a value of the wrong kind:
  not a point (`"p<n>"` or `[x, y]`) in a drawing command's point input,
  not a text in a sketch command's `sketch`. The entry is refused, and as
  for any refused entry the entries before it are undone and nothing of
  the array stays (`applied` false, `entry`, `undone`). The command a
  reference makes is checked again as MCP checks every command, so a
  reference cannot make one that MCP refuses (a file read).

## Auto Constrain of a sketch

| Command | Fields | Notes |
|---|---|---|
| `sketch.auto_constrain` | `sketch`; `entities` (optional: the curves and points to constrain, `c3`, `p4`; the whole sketch when left out); `relations` (default true), `dimensions` (default true; not both false); `length_tolerance` (mm, default 0.01), `angle_tolerance` (degrees, greater than 0 and less than 45, default 0.5) | the editing commands' fields, and `added` (how many of each constraint and dimension type, `{"coincident": 4, "horizontal": 2, "length": 2}`), `relations` (constraints added plus ends joined), `joined` (curve ends that became one point), `dof` (the sketch's degrees of freedom afterwards) and `summary` (`"8 constraints, 4 dimensions; the sketch is fully constrained"`, or `"…; 4 degrees of freedom left"`) |

### Mesh tools for reverse engineering > Mesh sections into sketches

`mesh_section` (`core/model/src/document/mesh_sections.rs`) cuts a mesh
body by a sketch's plane and puts the section into the sketch as its own
lines, arcs and circles; with `count` it makes a series of parallel
sections, a sketch each:

- `sketch`: the first section goes into it (its plane, in its frame); or
  `plane` (as `sketch.create` names one: `xy`, a construction plane
  `"F4"`, `{"face": …, "body": …}`): a new sketch on it in the active
  component. One of the two.

## Blend Curve in a sketch

| command | fields | result |
|---|---|---|
| `sketch.blend_curve` | `sketch`; `curve1`, `at1` [x, y]; `curve2`, `at2` [x, y] (the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap); `continuity` (`tangent`, the default, or `curvature`) | the editing commands' fields, `made` (the spline) and `constraints` (a `tangent` or `smooth` at each end, after a `coincident` for an end held at a projected point) |

## Sketch blocks

- **Edit Block** opens the block: in place (`sketch` and `instance`), its
  geometry free, the block's constraints and dimensions in the sketch (a
  turned instance has the block's horizontals and verticals parallel and
  perpendicular to its direction line; its horizontal and vertical
  alignments and distances are left out, said in a warning), or, without
  them, in a sketch made for the edit ("Block Slot", on XY, the base point
  at the origin). Everything drawn while it is open joins the block;
  `finish_sketch_block` takes the open geometry, with the constraints and
  dimensions between it, as the block (instances of other blocks among it
  nest), and every instance follows; `cancel` leaves the block as it was.
  A sketch made for the edit goes when it ends. One block is open at a
  time.

| Command | Fields | Notes |
|---|---|---|
| `add_sketch_block` | `sketch`, `items` (points and curves), `name` (default `Block<n>`), `base` [x, y] (default the first item's first point), `angle` (radians, default 0) | Create Block: the selection becomes block `name` and an instance of it in place, keeping its ids and the sketch's constraints that place it (dropped when the sketch would not solve with them); undo step `Create Block Slot`; result as a sketch edit, with `block`, `name`, `sketch`, `instance` |
| `rename_sketch_block` | `block` (a name or a number), `name` | a name another block has is refused |
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |
| `sketch.insert_block` | `sketch`, `block`, `at` ([x, y] or a point, default the origin), `angle` (radians) | Insert Block: an instance, its base point at `at`; refused into the block being edited or a block that holds it; result with `instance` |
| `sketch.explode_block` | `sketch`, `instance` (`k9`) | Explode Block |
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |

| Query | Fields | Notes |
|---|---|---|
| `sketch_blocks` | | `blocks`: `id`, `name`, `instances` (in sketches and blocks), `holds` (the blocks it holds), `entities`, `outline` (its curves as polylines in its frame, for a preview), `bounds` [x0, y0, x1, y1]; `open`: `sketch`, `instance`, `block` while a block is being edited |

## Texts in a sketch's DXF and Explode Text

**Explode Text.** `sketch.explode_text` replaces a text by plain sketch
curves where it is laid out now:

| Command | Fields | Result |
|---|---|---|
| `sketch.explode_text` | `sketch`, `text` (`t5`; a text or a QR code) | the editing commands' fields (`entities`: the new points and curves; `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each later feature whose names of the text's pieces were rewritten), `warnings` |
