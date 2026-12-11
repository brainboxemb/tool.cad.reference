{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.move",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.move.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.move.json)

## Native command JSON Schema

Moves, rotates or copies geometry once; the constraints are kept. Result: made (the copies). Its reference: model\_reference \{"command": "sketch.move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.move" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` by ` | ` array ` of (` number `) | No | An offset \[dx, dy\] in mm (numbers: a move is read once and cannot follow parameters) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` copy ` | ` boolean ` | No | Copies instead of moving | default: ` false ` |
| ` entities ` | ` array ` of (` string `) | No | The points and curves (p\<n\>, c\<n\>); entities, texts or both |  |
| ` from ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: from: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |
| ` hold ` | ` array ` of (` object `) | No | Constraints added after the move where it was dropped; a moved entity stands for its copy |  |
| ` rotate ` | ` object ` | No | A rotation \{"center": a point input of numbers or an existing point (left out: the entities' middle), "angle": radians\} |  |
| ` texts ` | ` array ` of (` string `) | No | The texts and QR codes (t\<n\>) moved or copied with them; one in a frame moves its frame, one on a path is refused |  |
| ` to ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: to: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |


### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` from `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` hold `

- ` Array item ` — ` object `: A constraint as in the sketch definition, without id; model\_reference \{"feature": "sketch"\} gives each type's fields
    - ` type ` — ` string ` (required in this object): enum: ` ["coincident", "horizontal", "vertical", "horizontal_points", "vertical_points", "parallel", "perpendicular", "collinear", "tangent", "smooth", "equal", "concentric", "midpoint", "symmetric", "equal_spacing", "handle_horizontal", "handle_vertical", "handle_parallel", "handle_perpendicular", "handle_equal"] `

### Structure: ` rotate `

- ` angle ` — ` number ` (required in this object): Radians
- ` center ` — ` string ` \| ` array ` of (` number `): The pivot: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters)
    - ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
    - ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `

### Structure: ` texts `

- ` Array item ` — ` string `

### Structure: ` to `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "by": [
      10,
      0
    ],
    "cmd": "sketch.move",
    "entities": [
      "c3",
      "c4"
    ],
    "sketch": "F1"
  },
  {
    "cmd": "sketch.move",
    "copy": true,
    "entities": [
      "c3"
    ],
    "rotate": {
      "angle": 0.5
    },
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves, rotates or copies geometry once; the constraints are kept. Result: made (the copies). Its reference: model_reference {\"command\": \"sketch.move\"}.",
  "examples": [
    {
      "by": [
        10,
        0
      ],
      "cmd": "sketch.move",
      "entities": [
        "c3",
        "c4"
      ],
      "sketch": "F1"
    },
    {
      "cmd": "sketch.move",
      "copy": true,
      "entities": [
        "c3"
      ],
      "rotate": {
        "angle": 0.5
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "by": {
      "description": "An offset [dx, dy] in mm (numbers: a move is read once and cannot follow parameters)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "sketch.move"
    },
    "copy": {
      "default": false,
      "description": "Copies instead of moving",
      "type": "boolean"
    },
    "entities": {
      "description": "The points and curves (p<n>, c<n>); entities, texts or both",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "from": {
      "description": "Point to Point: from: an existing point \"p<n>\", or [x, y] in mm (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "hold": {
      "description": "Constraints added after the move where it was dropped; a moved entity stands for its copy",
      "items": {
        "description": "A constraint as in the sketch definition, without id; model_reference {\"feature\": \"sketch\"} gives each type's fields",
        "properties": {
          "type": {
            "enum": [
              "coincident",
              "horizontal",
              "vertical",
              "horizontal_points",
              "vertical_points",
              "parallel",
              "perpendicular",
              "collinear",
              "tangent",
              "smooth",
              "equal",
              "concentric",
              "midpoint",
              "symmetric",
              "equal_spacing",
              "handle_horizontal",
              "handle_vertical",
              "handle_parallel",
              "handle_perpendicular",
              "handle_equal"
            ],
            "type": "string"
          }
        },
        "required": [
          "type"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "rotate": {
      "description": "A rotation {\"center\": a point input of numbers or an existing point (left out: the entities' middle), \"angle\": radians}",
      "properties": {
        "angle": {
          "description": "Radians",
          "type": "number"
        },
        "center": {
          "description": "The pivot: an existing point \"p<n>\", or [x, y] in mm (numbers: it is read once and cannot follow parameters)",
          "oneOf": [
            {
              "pattern": "^p[0-9]+$",
              "type": "string"
            },
            {
              "items": {
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            }
          ]
        }
      },
      "required": [
        "angle"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "texts": {
      "description": "The texts and QR codes (t<n>) moved or copied with them; one in a frame moves its frame, one on a path is refused",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "to": {
      "description": "Point to Point: to: an existing point \"p<n>\", or [x, y] in mm (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    }
  },
  "required": [
    "cmd",
    "sketch"
  ],
  "title": "sketch.move",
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
| `sketch.move` | `entities` and/or `texts` (texts moved or copied with them, mitcad#1911; see [Moving and copying texts](#moving-and-copying-texts)), and `by` [dx, dy], or `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move; mitcad#1563), or `rotate` {`center` (point input; left out: the entities' middle, mitcad#1563), `angle`}; `copy`; `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy, mitcad#1645; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words (mitcad#1912) | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) |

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

### Sketch commands > Placed dimension values follow translated geometry

A dimension's placed value (`text`, set by `sketch.add_dimension` or
`sketch.set_dimension_text`) moves with its geometry in every
`sketch.drag` and `sketch.move` (mitcad#2580, GitHub mitcad/Mitcad#739):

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

- A rotation (`sketch.move` with `rotate`, mitcad#2586) turns placed
  values too: when the geometry a dimension measures turns and moves as
  one rigid motion (its points keep their places among themselves within
  1e-5 mm), the value goes with that motion, about the same centre by the
  same angle, so it keeps its place beside the geometry, also a value
  dragged by hand. As with an offset, the motion is the one the solve
  made. A dimension of a single point (a circle's diameter or radius)
  turns its value by the rotation when its point is among the moved ones
  and went where the rotation puts it, also when the circle turns about
  its own centre; held elsewhere, the value moves by the point's offset.
  A dimension to geometry that stays, or whose geometry changes shape,
  keeps its value where it is, as for an offset. `copy` leaves the
  original geometry and its values as they are; the copies get no
  dimensions.

- Other drags and moves only translate placed values: a drag that
  happens to turn a line about one of its ends leaves its value in
  place.

- A linear diameter to a point (a circle's centre; mitcad#2999, GitHub
  mitcad/Mitcad#1002) follows the span it draws its arrows on instead
  of its points: the point and its mirror image across the axis. When
  that span moves by one offset (or, in a rotation, as one rigid
  motion), the value goes with it, also when the axis and the point
  moved by different offsets: a circle slid along its centre line, a
  centre line pulled aslant while the dimension holds the circle's
  centre at its distance. A centre line slid along itself leaves the
  span, and so the value, in place. A linear diameter to a parallel
  line goes by its points as above.

### Sketch commands > Rotating sketch geometry

`sketch.move` turns its entities with `rotate` and moves them Point to
Point with `from` and `to` (mitcad#1563, GitHub mitcad/Mitcad#212):

```json
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1", "c2", "c3", "c4"], "from": "p5", "to": "p10"}
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1"], "rotate": {"angle": 1.5707963267948966}}
```

(`angle` is a number in radians.)

### Sketch commands > Holding moved geometry where it was dropped

`sketch.move` takes `hold` (mitcad#1645, GitHub mitcad/Mitcad#245):
constraints, as `sketch.add_constraint` takes them, that hold the moved
geometry where the user dropped it on a point or a curve (the
application's Move/Copy: its Target Point, its handle). They are added
after the move, in its undo step:

```json
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c4"], "from": "p3", "to": "p7", "copy": true,
 "hold": [{"type": "coincident", "point": "p3", "entity": "p7"}]}
```

- With `copy`, a moved entity a hold names stands for its copy: above,
  the copy's centre is held on `p7`, the original stays free.

- Two curve ends held together stay two points (unlike
  `sketch.add_constraint`, which makes them one, "Points that become
  one"), so the copy's `made` ids stay what they are.

- A hold the sketch refuses (it conflicts with the others, or they imply
  it) is left out and the sketch is as it was without it; the move is
  kept, and the result's `warnings` say so (`not held where it was
  dropped: …`, the constraint for agents in the detail).

- Code: `SketchEdit::hold_moved` (`core/sketch/src/modify.rs`). Tests:
  `core/model-tests/sketch-edit/src/sketch_move_hold_1645_tests.rs`.

### Sketch commands > Moving and copying texts

`sketch.move` takes `texts` (mitcad#1911, GitHub mitcad/Mitcad#369): the
sketch's texts (QR codes too) moved or copied with the `entities`, by any
of its moves (`by`, `from` and `to`, `rotate`); either list may be empty,
not both:

```json
{"cmd": "sketch.move", "sketch": "F1", "texts": ["t3"], "by": [10, 0]}
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1"], "texts": ["t3"], "rotate": {"angle": 1.5707963267948966}, "copy": true}
```

- A text without a frame or a path moves its anchor (`at`) where the
  move takes it; a rotation also turns its `angle` (kept in (-π, π]).

- A text in a frame follows its frame's rectangle: its corner points,
  the fourth corner where a line from the x corner and one from the y
  corner meet, and the lines between those corners move with the
  entities (a rotation turns their horizontal and vertical constraints,
  as in [Rotating sketch geometry](#rotating-sketch-geometry)); the
  text's `at` and `angle` become its frame's corner and direction.

- A text on a path follows its curve and is refused, `a text on a path
  follows its curve: move the curve instead` (the text and the curve
  for agents in the detail): move the curve.

- Without `center`, `rotate` turns about the middle of the entities, the
  frames' rectangles and the anchors of the other texts.

- With `copy`, each text is copied (a text in a frame with a copy of its
  rectangle), and the copy follows the text parameter the text follows
  where that is a parameter or an expression of parameters; `made` lists
  the copied entities and then the copied texts (`t<n>`).

- Code: `core/sketch/src/text_move.rs`. Tests:
  `core/model-tests/sketch-text/src/sketch_move_text_1911_tests.rs`.

## Equal spacing in sketches

- A copy (`sketch.move` with `copy`) of all the anchors copies the
  constraint among the copies (a turned copy drops a horizontal or
  vertical one).

## Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- `sketch.set_active` sets the flag: `{"cmd": "sketch.set_active",
  "sketch": "F1", "items": ["k7", "k9"], "active": true}`; `active` false
  with an optional `reason`. Activating is refused, the sketch left as it
  was, when the sketch then does not solve (`cannot be activated: the
  Vertical on a line can't hold with the activated constraints`, then
  `[conflicts: k3]` on its last line; see [Conflicting
  constraints](commands.md#conflicting-constraints)) or when an
  activated one is implied by the others (over-constraining, as
  `sketch.add_constraint` refuses it). One undo step, `Activate in Sketch1`
  or `Deactivate in Sketch1`. An equal spacing takes its spacing
  dimension with it either way, and activating the spacing dimension
  activates its equal spacing, since it applies only with it; deactivating
  the dimension alone leaves the equal spacing (mitcad#723). A copy
  (`sketch.move` with `copy`) of an inactive constraint is inactive too.

## Point coordinates as expressions in 3D sketches

**Planar position fields.** A field that is only read once cannot follow
parameters, and a text in it is refused in words: `sketch.move`'s `by`
(`"by" of a move is read once, so it cannot follow parameters: give
numbers`), `from`, `to` and `rotate`'s `center` (`… give numbers or an
existing point`), and `sketch.scale`'s `center`. A circular pattern's
`center` (`sketch.circular_pattern`, `sketch.edit_pattern`) is a point of
the sketch: written with an expression, the new centre point is held by
signed `horizontal_distance` and `vertical_distance` dimensions from the
origin in both coordinates (a number coordinate as a length of its own,
`"0 mm"`) instead of being fixed, so that the pattern follows the
parameters:

```json
{"cmd": "sketch.circular_pattern", "sketch": "F1", "entities": ["c1"], "center": ["w/2", 0], "count": 6}
```
