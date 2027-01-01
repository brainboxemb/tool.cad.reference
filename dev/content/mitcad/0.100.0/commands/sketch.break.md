{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.break",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.break.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.break.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.break.json)

## Native command JSON Schema

Break (crossings) or Split at Point (point): splits a curve into pieces that all stay, sharing their ends; a line's pieces collinear, an arc's equal; constraints and dimensions go to the piece they belong to. Result: made (the pieces, the curve first), notes. Its reference: model\_reference \{"command": "sketch.break"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array \| string ` | Yes | The pick \[x, y\]; with mode point also an existing point id (p\<n\>) that becomes the shared end |  |
| ` cmd ` | ` "sketch.break" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | The curve (c\<n\>) |  |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` mode ` | ` string ` | No | crossings (default): at the crossings around the pick; point: at the curve point nearest the pick | enum: ` ["crossings", "point"] ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      5,
      0
    ],
    "cmd": "sketch.break",
    "curve": "c3",
    "sketch": "F1"
  },
  {
    "at": [
      2,
      0
    ],
    "cmd": "sketch.break",
    "curve": "c3",
    "mode": "point",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Break (crossings) or Split at Point (point): splits a curve into pieces that all stay, sharing their ends; a line's pieces collinear, an arc's equal; constraints and dimensions go to the piece they belong to. Result: made (the pieces, the curve first), notes. Its reference: model_reference {\"command\": \"sketch.break\"}.",
  "examples": [
    {
      "at": [
        5,
        0
      ],
      "cmd": "sketch.break",
      "curve": "c3",
      "sketch": "F1"
    },
    {
      "at": [
        2,
        0
      ],
      "cmd": "sketch.break",
      "curve": "c3",
      "mode": "point",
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
      "description": "The pick [x, y]; with mode point also an existing point id (p<n>) that becomes the shared end",
      "type": [
        "array",
        "string"
      ]
    },
    "cmd": {
      "const": "sketch.break"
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
    "mode": {
      "description": "crossings (default): at the crossings around the pick; point: at the curve point nearest the pick",
      "enum": [
        "crossings",
        "point"
      ],
      "type": "string"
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
  "title": "sketch.break",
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
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay, sharing one point at each split: `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them; `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end; constraints and dimensions of the curve go to the piece they belong to; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`); the pieces, the hand-over and the refusals: see [Break and Split at Point](#break-and-split-at-point) |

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

### Sketch-wide behaviour > The work steps of a sketch

- **Recording.** Every `sketch.*` command whose edit makes items records
  them as one step: its `id` (`s<n>`, one more than the largest in the
  sketch), its `kind` (the command's name without `sketch.`:
  `rectangle`, `add_line`, `project`, `fillet`, `add_constraint`,
  `add_dimension`, `add_text`, `paste`, `import_svg`, `explode_text`, …;
  `intersect` for a `sketch.project` with `section`, `split` for a
  `sketch.break` with `mode` `point`) and the ids of the items, texts
  (`t<n>`) among them. The command's answer names it: `"step": "s3"`. A
  command that makes nothing (a drag, a new value) records none.

### Sketch-wide behaviour > Reported sketch, sheet and pattern edits

- `cli.sketch_trim_points_reported` (`cloud-1325/`): `sketch.trim` at two
  clicks over the top of a circle that has two lone points on it leaves
  the circle as the bottom arc between the two points; `sketch.break`
  splits it into the two arcs between them.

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

The sketch's degrees of freedom grow by no more than the same trim or
extension frees without the mirror. Where that one takes freedom away (a
line's cut-off end goes with its two), the mirrored one keeps the freedom
the sketch had: the copy's end is still there, and the full side's old
end, which holds it, slides along its line or circle. `sketch.break`
hands a `symmetric` of the whole curve over differently: it goes (below).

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

### Kinds of sketch constraints > Constraints on Fit Point Spline handles

- `sketch.trim` and `sketch.break` (Break and Split at Point) make a fit
  point spline a spline by control points, which has no tangent handles:
  every constraint and dimension that names a handle or a tip of it goes,
  also at an end that stays, listed in `removed` and counted in `notes` in
  words. The pieces keep the shape the spline had, and so does another
  spline whose handle was held to one of its handles.

## Editing curves in a 3D sketch

`sketch3d.trim`, `sketch3d.extend`, `sketch3d.break` and `sketch3d.offset`
edit the lines, arcs, circles, ellipses, elliptical arcs and splines of a 3D
sketch as `sketch.trim`, `sketch.extend`, `sketch.break` and `sketch.offset`
edit a planar one's. Each is one undo step. A refusal says why in words and
changes nothing. Coordinates are the sketch's own, in millimetres.
