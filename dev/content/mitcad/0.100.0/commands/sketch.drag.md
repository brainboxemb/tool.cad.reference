{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.drag",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.drag.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.drag.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.drag.json)

## Native command JSON Schema

Pulls geometry as far as the constraints allow. Its reference: model\_reference \{"command": "sketch.drag"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.drag" ` | Yes |  |  |
| ` by ` | ` array ` of (` number `) | No | An offset \[dx, dy\]: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` entities ` | ` array ` of (` string `) | No | Instead of entity: a selection dragged together by by |  |
| ` entity ` | ` string ` | No | A point (with to) or a curve (with by, radius, or from and to) |  |
| ` from ` | ` array ` of (` number `) | No | The grabbed point of a curve, with to: an ellipse's rim changes the radii its held points leave free: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` radius ` | ` number ` | No | A circle's or arc's target radius, mm |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` to ` | ` array ` of (` number `) | No | A point's target, or where a curve's grabbed point (from) goes: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` from `

- ` Array item ` — ` number `

### Structure: ` to `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.drag",
    "entity": "p3",
    "sketch": "F1",
    "to": [
      12,
      4
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Pulls geometry as far as the constraints allow. Its reference: model_reference {\"command\": \"sketch.drag\"}.",
  "examples": [
    {
      "cmd": "sketch.drag",
      "entity": "p3",
      "sketch": "F1",
      "to": [
        12,
        4
      ]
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
    "by": {
      "description": "An offset [dx, dy]: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.drag"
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
    "entities": {
      "description": "Instead of entity: a selection dragged together by by",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "entity": {
      "description": "A point (with to) or a curve (with by, radius, or from and to)",
      "type": "string"
    },
    "from": {
      "description": "The grabbed point of a curve, with to: an ellipse's rim changes the radii its held points leave free: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "radius": {
      "description": "A circle's or arc's target radius, mm",
      "type": "number"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "to": {
      "description": "A point's target, or where a curve's grabbed point (from) goes: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "sketch.drag",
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
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy], `radius` (a circle's or an arc's target radius, mm), or `from` [x, y] (the grabbed point of it) and `to`; or `entities` (points and curves) with `by` only, not together with `entity` (an empty list is refused) | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together in one solve (see [Dragging a selection](#dragging-a-selection)); an ellipse's rim by `from` and `to` changes the radii its held points leave free (see [Dragging an ellipse's rim](#dragging-an-ellipses-rim)); one undo step `Drag in Sketch1` |

### Commands > Undo, revisions and the saved state

**Merging steps.** One user action is often several commands (a rectangle
snapped to the origin is `sketch.add_point`, `sketch.rectangle` and a
`coincident` constraint; a drag a `sketch.drag` per mouse move). The
caller reads `undo_depth` (`document` query) before the action, runs its
commands and merges them with `merge_undo`, or undoes back to that depth
to take the action back. The library files the merged steps wrote go
with the merged step. MCP's live server makes each `model_command` call
one undo step by itself. Features that several of the merged steps deleted
(the selected features deleted together, a command each) went together:
the own parameter of one that a step left as a user parameter only because
a feature deleted by a later step used it goes at the merge, and the state
gets a new revision then.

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

  **Derived offsets.**
  - A chain with an ellipse, an elliptical arc or a spline is `derived`:
    its curves are computed from the solved source after every solve
    (lines and arcs exactly, an ellipse or spline as a C1 cubic B-spline
    within 1e-4 mm of the exact offset), with round arcs at outer corners
    (whatever `round` says) and trimmed inner corners. `sketch.drag` or
    `sketch.move` of them moves the whole source chain by the same motion
    (of an offset of a derived offset, the first source chain).
    Their curves cannot be patterned (`… follows an offset and cannot be
    patterned`).
  - An offset of curves a derived offset computes, alone or in a chain
    with others, is `derived` too, whatever their kinds (see "Offsets of
    derived offsets" below).
  - With `"sharp": true` (the `.f3d` import's offsets of chains with a
    spline or an elliptical arc) its outer corners are sharp: the offsets
    on either side run on to where they cross, a line's along itself, an
    arc's round its circle and a spline's or an ellipse's straight along
    its end tangent (the result spline takes that straight run as a piece
    of its own), and `corners` is empty, but for an outer corner whose
    offsets do not cross however far they run on (a line's offset passing
    a small arc's offset circle): that one keeps its round arc in
    `corners` (the `.f3d` import's offsets of lines and arcs with both
    kinds of outer corner).
  - **Points held on a derived offset.** Of the constraints and dimensions, only a `coincident` of a
    point of the sketch (not one the offset computes) with what a derived
    offset computes refers to it, and it holds the point on the exact
    offset of the source curve, `S(t) + d n(t)` (`n` the source's unit
    normal on the offset's side, `d` the distance, read for every solve as
    a known value), solved with the source in the same solve, never on the
    fitted spline:
    - on a result curve, `t` free within what is kept of that source curve
      (the part the point is on: what is cut where the offset meets a
      neighbour's, and stretches that fold over or vanish, are left out;
      `t` stays in that part as the source moves);
    - at a result's end where nothing follows it (the outer end of an open
      chain or of an open outline, after what is cut and dropped), at a
      round corner arc's end, or where two results join smoothly: `t` at
      that end of the source curve (the result's own point moves there
      after the solve, so a line ending there closes a profile with the
      offset);
    - on a round corner arc: at the distance from the source's corner
      point, between the two curves' offset directions there (within the
      arc);
    - at a result arc's or a corner arc's centre: at the source arc's
      centre or the source's corner point;
    - at a trimmed inner corner (where two results cross and are cut,
      which moves along both as the source changes): on the exact offsets
      of both source curves there, each with a `t` of its own (a line's
      along its whole line, an arc's round its circle, a spline's or an
      ellipse's within its source, and at a sharp corner past a spline's
      end along the straight run on of its end tangent there), so the
      point stays where the two offsets cross and has no freedom of its
      own.

### Sketch commands > Dragging a selection

`sketch.drag` with `entities` (points and curves) and `by` [dx, dy]
drags them together, as sketch mode does when the press is on one of
several selected curves or points:

```json
{"cmd": "sketch.drag", "sketch": "F1", "entities": ["c1", "c4", "p3"], "by": [5, 3]}
```

- Every point of the entities (a curve's ends, centre and control
  points) is pulled by the offset from where it is, as far as the
  constraints allow; a point that several of them share, such as a
  selected end of a selected curve, is pulled once. All of it is one
  solve, as a single drag's, and one undo step `Drag in Sketch1`.

- Constraints and dimensions hold: those among the entities keep the set
  rigid, fixed geometry holds and geometry constrained to something
  outside the set pulls back as the solver decides, and geometry outside
  the set follows its constraints and shared points.

- A derived offset's curve or point pulls its source chain, as in a
  single drag.

- `entities` takes `by` only, and not together with `entity`; an empty
  list is refused.

### Sketch queries > The sketch query

The positions, curves and status come from the sketch's last evaluation
while it succeeded and was made from the definition and the parameter
values the document has (`Document::evaluated_solve`: the definition the
result cache keeps with the evaluation, and the values it read). A
sketch with projections, one that failed, is rolled back or suppressed,
or whose definition or values changed after its evaluation is solved by
the query, with the same result. The document also keeps the last
answers (`Document::known_sketch_answer`), each with the sketch's
definition, its evaluation, warnings and the parameters it was made
from: asked again while none of them changed, the query answers at once.
A drag's edit stores the drag's own solve instead of solving its result
again, so one `sketch.drag` solves twice: the drag and the recompute.

## Dragging an ellipse's rim

`sketch.drag` ([its entry](#sketch-commands))
takes a curve with `from` (the point of it that was
grabbed) and `to` (where the pointer is), so that an ellipse whose centre
and major point the constraints hold, with its minor radius as the degree
of freedom left, changes as its rim is dragged:

```json
{"cmd": "sketch.drag", "sketch": "F4", "entity": "c3", "from": [-6.05, 30], "to": [-6.05, 35]}
```

- Any curve: its points move by `to` - `from`, as with `by`.

- An ellipse or an elliptical arc dragged alone: after that pull, where
  its grabbed point stays short of `to` because its centre or major
  point is held, the same command solves again with its radii: the point
  at the grabbed ellipse parameter goes to `to` along each axis, the
  minor radius by its own goal, the major radius by the major point along
  its axis, the centre held where it is. A radius a driving dimension or
  the constraints hold stays; a grab near the end of one axis leaves the
  other axis's radius as it is. The radii may cross: the curve stays an
  ellipse. An elliptical arc's ends keep their ellipse parameters as far
  as the constraints allow, so its sweep stays; when the first pull left
  the ellipse itself in place, that pull is dropped so its free ends do
  not slide along it.

- No dimension or constraint is added; the drag is one undo step
  (`Drag in Sketch2`), as other drags.

## Open ends of profile curves

Example: a slot of two lines and two arcs whose upper line stops 0.1 mm
short of its arc, and two lines on their own, has six open ends: the
line's end, the arc's end, and the four ends of the two lines. Dragging
the line's end onto the arc's (`sketch.drag`) leaves four, and the slot's
region is there; `undo` gives six again.

### Kinds of sketch dimensions > Placed values follow translated geometry

A dimension's placed value (`text`, set by `sketch.add_dimension` or
`sketch.set_dimension_text`) moves with its geometry in every
`sketch.drag` and `sketch.move`:

- When every point of the geometry a dimension measures (a point
  itself, a curve's ends, centre and control points; an equal spacing's
  dimension, its constraint's) moves by the same offset, within 1e-5 mm,
  the value moves by that offset. It is the offset the solve made, not
  the one asked for: a move the constraints hold back carries the value
  as far as the geometry went, a blocked one leaves it in place.

- A dimension to geometry that stays (a fixed point, projected
  geometry, a point outside the moved set), or whose geometry changes
  shape (one end of a line dragged), keeps its value where it is; it
  goes on measuring and spanning its own references.

- A drag in many steps carries the value by each step's offset. The
  value is part of the sketch, so the same undo step takes back the
  geometry and the value, and a saved sketch keeps where it is.

- A rotation (`sketch.move` with `rotate`) turns placed values too: when
  the geometry a dimension measures turns and moves as one rigid motion
  (its points keep their places among themselves within 1e-5 mm), the
  value goes with that motion, about the same centre by the same angle,
  so it keeps its place beside the geometry, also a value dragged by
  hand. As with an offset, the motion is the one the solve made. A
  dimension of a single point (a circle's diameter or radius) turns its
  value by the rotation when its point is among the moved ones and went
  where the rotation puts it, also when the circle turns about its own
  centre; held elsewhere, the value moves by the point's offset. A
  dimension to geometry that stays, or whose geometry changes shape,
  keeps its value where it is, as for an offset. `copy` leaves the
  original geometry and its values as they are; the copies get no
  dimensions.

- Other drags and moves only translate placed values: a drag that
  happens to turn a line about one of its ends leaves its value in
  place.

- A linear diameter to a point (a circle's centre) follows the span it
  draws its arrows on instead of its points: the point and its mirror
  image across the axis. When that span moves by one offset (or, in a
  rotation, as one rigid motion), the value goes with it, also when the
  axis and the point moved by different offsets: a circle slid along its
  centre line, a centre line pulled aslant while the dimension holds the
  circle's centre at its distance. A centre line slid along itself leaves
  the span, and so the value, in place. A linear diameter to a parallel
  line goes by its points as above.
