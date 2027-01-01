{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.convert_projected",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.convert_projected.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.convert_projected.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.convert_projected.json)

## Native command JSON Schema

Makes projected curves and points ordinary free sketch geometry, and an airfoil one of whose curves is given (whole, without its values); of profiles, the projected curves of their boundaries and the face's edges that bound them. Its reference: model\_reference \{"command": "sketch.convert\_projected"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.convert_projected" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` entities ` | ` array ` of (` string `) | No | The curves and points (c\<n\>, p\<n\>) |  |
| ` profiles ` | ` array ` of (` string `) | No | Region keys of the sketch's profiles (r\{...\}) |  |


### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` profiles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.convert_projected",
    "entities": [
      "c4"
    ],
    "sketch": "F2"
  },
  {
    "cmd": "sketch.convert_projected",
    "profiles": [
      "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"
    ],
    "sketch": "F2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes projected curves and points ordinary free sketch geometry, and an airfoil one of whose curves is given (whole, without its values); of profiles, the projected curves of their boundaries and the face's edges that bound them. Its reference: model_reference {\"command\": \"sketch.convert_projected\"}.",
  "examples": [
    {
      "cmd": "sketch.convert_projected",
      "entities": [
        "c4"
      ],
      "sketch": "F2"
    },
    {
      "cmd": "sketch.convert_projected",
      "profiles": [
        "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"
      ],
      "sketch": "F2"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.convert_projected"
    },
    "entities": {
      "description": "The curves and points (c<n>, p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "profiles": {
      "description": "Region keys of the sketch's profiles (r{...})",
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
    "sketch"
  ],
  "title": "sketch.convert_projected",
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
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)) | Convert to Unlinked Sketch Geometry: the projected ones become ordinary free sketch geometry; a curve an offset made frees all of that offset's curves from its source; a spline that follows its original pieces drops its record; an [airfoil](#airfoils-in-a-sketch) drops its values; as other edits, and `converted` (the entities converted, an offset's curves and a record's splines too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`), `curve_fits` (the records dropped), `airfoils` (the airfoils made ordinary) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |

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

#### Sketch commands > Trim, Extend and Break > Break and Split at Point

- **Refused** in words for a split at a free end of the curve, where nothing
  crosses it and no point lies on it (`crossings`), for a closed curve
  with fewer than two cuts or that `point` would open at one point, and
  for a projected curve (`sketch.convert_projected` first); an offset's
  or a pattern's curve is first freed with `sketch.trim`'s notes (above).

#### Sketch commands > Sketch offsets > Offset's Constrain to Source and Geometry Type

- `constrained` (default `true`, Constrain to Source): `false` makes the
  same curves as the linked offset would (every `direction`, `corners`,
  exact and derived chains) and turns them into plain sketch geometry in
  the same step and undo step (`SketchEdit::unlink_new_offsets` in
  `core/sketch/src/offset.rs`): no `offsets` record, none of its
  dimensions or parallels, no helper line across an arc with its points,
  and no `tangent` at round corners (where `sketch.convert_projected` adds
  one). The curves of each chain keep the points they share; a result arc
  or circle about its source's centre, a round corner's arc included, gets
  a centre point of its own. The result's `made` lists the curves; its
  `constraints`, `dimensions`, `parameters` and `removed` list nothing of
  the offset, and the distance's parameter is gone. The curves do not
  follow the source; a drag or a dimension edits them as any curve. With
  `keep_construction` the curves keep the flags it gave them.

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

### Sketch commands > Linked and edited Convert to Curve

**Unlink.** `sketch.convert_projected` (Convert to Unlinked Sketch
Geometry) takes a spline that follows its pieces: its record goes, all
its splines become ordinary splines with their ids, current control
points (the stale ones of an out-of-date record) and shared end points;
the result lists them in `converted` and the records in `curve_fits`.

### Sketch commands > Convert to Unlinked Sketch Geometry

`sketch.convert_projected` (`sketch/convert.rs`) turns the projected
curves and points among `entities` (with the `reference` flag, or listed
by a linked projection without it) into ordinary sketch geometry: not
`reference`, not `fixed`, out of their linked projection's `entities`:

- a curve takes its points with it, except a point a projected curve that
  stays also uses: that point stays projected (fixed, still following), the
  converted curve joined to it, and it is listed in `kept`;

- a projected point given (a projected vertex) converts the same way when
  no projected curve that stays uses it;

- a projection with nothing left goes; the others follow their sources for
  what is left. One without `by_geometry` (an import's, or of a file
  written before it was kept) follows only a source whose curves come
  back as it listed them, so with some of its entities converted it keeps
  its geometry from then on, which `warnings` says;

- constraints and dimensions stay (the sketch may get degrees of freedom);
  region keys do not change (a key naming a face edge a converted curve
  lies on finds its region by that curve, see
  [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face));
  a stale curve converted is not stale any more;

- a curve an offset made frees that offset: all of its curves become
  plain sketch geometry, not tied to the source nor made again from
  it (see `offsets` in the sketch definition, "Freed from the source");
  they are listed in `converted`, the offset in `offsets`, and a note
  says `the offset is no longer linked to its source`;

- a spline that follows its original pieces drops its record (see
  [Linked and edited Convert to
  Curve](#linked-and-edited-convert-to-curve), "Unlink");

- other entities that are not projected are left as they are
  (`warnings`); the command is refused when none of `entities` is
  projected, an offset's curve or a linked conversion's spline, or when
  nothing would convert (only points projected curves that stay use).

The application names the action Convert to Unlinked Sketch Geometry,
which says that the link to the source goes; the command id is
`sketch.convert_projected`. The undo step (`Convert to Unlinked Sketch
Geometry in Sketch1`) and the refusals that point to the action use that
name: a trim, an extension, a fillet or a chamfer of a projected curve
is refused with `c4 is projected and keeps the shape of its source; use
Convert to Unlinked Sketch Geometry first`, Convert to Curve with a
projected piece with `a piece of the path is projected and keeps the
shape of its source: use Convert to Unlinked Sketch Geometry first`, and
Create Block with projected or intersected geometry with `projected or
intersected geometry cannot go into a block: use Convert to Unlinked
Sketch Geometry first`.

### Sketch commands > Sketch blocks

- **Edit Block** (`edit_sketch_block`) opens the block: in place
  (`sketch` and `instance`), its geometry free, the block's constraints
  and dimensions in the sketch (a turned instance has the block's
  horizontals and verticals parallel and perpendicular to its direction
  line; its horizontal and vertical alignments and distances are left
  out, said in a warning), or, without them, in a sketch made for the
  edit ("Block Slot", on XY, the base point at the origin). Everything
  drawn while it is open joins the block (its numbers are never below the
  open instance's `since`, also after the sketch's newest curve or text was
  deleted meanwhile); `finish_sketch_block` takes the
  open geometry, with the constraints and dimensions between it, as the
  block (instances of other blocks among it nest), and every instance
  follows (a text among it is refused: "a text cannot go into a block:
  delete it, or finish the block without it"; so is an airfoil drawn while
  the block is open: "an airfoil cannot go into a block: delete it, or make
  it ordinary geometry first (Convert to Unlinked Sketch Geometry)", which
  is `sketch.convert_projected` with one of its curves; the block stays
  open, and an airfoil that the sketch had before stays the sketch's);
  `cancel` leaves the block as it was. A sketch made for the edit goes when
  it ends. One block is open at a time.

## Airfoils in a sketch

- **It is one object**: a trim, a fillet, a move, Fix, Construction, a mirror,
  a pattern or a [sketch block](#sketch-blocks) of its geometry is refused in
  words (an offset, a projection and a copy are not); deleting one of its
  curves, or its own id (`k<n>`), deletes it whole;
  `sketch.convert_projected` with one of its curves makes it ordinary
  geometry and answers its id in `airfoils`.

### Projections > The face's outline in a sketch on a face

A sketch on a planar face of a body can start with the face's outline, and
a profile can be converted whole:

- `sketch.convert_projected` with `profiles` converts the projected curves
  on the boundaries (outer and inner loops) of those regions, with their
  projected points, as `entities` of those curves would; with `entities`
  too, the union. A face edge that bounds such a region (a face-bounded
  region of a sketch without the outline, `face_bounded` in `profiles`) is
  projected first, linked, and converted in the same step. One undo step
  `Convert to Unlinked Sketch Geometry in Sketch2`, the result as with
  `entities`. Refused for a key the sketch has no region for and for a
  region bounded only by ordinary sketch geometry.
