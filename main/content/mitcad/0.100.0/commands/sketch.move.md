{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.move.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.move.json)

## Native command JSON Schema

Moves, rotates or copies geometry once; the constraints are kept. Result: made (the copies). Its reference: model\_reference \{"command": "sketch.move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.move" ` | Yes |  |  |
| ` by ` | ` array ` of (` number `) | No | An offset \[dx, dy\] in mm (numbers: a move is read once and cannot follow parameters) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` copy ` | ` boolean ` | No | Copies instead of moving | default: ` false ` |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` entities ` | ` array ` of (` string `) | No | The points and curves (p\<n\>, c\<n\>); entities, texts or both |  |
| ` from ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: from: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |
| ` hold ` | ` array ` of (` object `) | No | Constraints added after the move where it was dropped; a moved entity stands for its copy |  |
| ` rotate ` | ` object ` | No | A rotation \{"center": a point input of numbers or an existing point (left out: the entities' middle), "angle": radians\} |  |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` texts ` | ` array ` of (` string `) | No | The texts and QR codes (t\<n\>) moved or copied with them; one in a frame moves its frame, one on a path is refused |  |
| ` to ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: to: an existing point "p\<n\>", or \[x, y\] in mm (numbers: it is read once and cannot follow parameters) |  |


### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` from `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `

### Structure: ` hold `

- ` Array item ` — ` object `: A constraint as in the sketch definition, without id; model\_reference \{"feature": "sketch"\} gives each type's fields
    - ` type ` — ` string ` (required in this object): enum: ` ["coincident", "horizontal", "vertical", "horizontal_points", "vertical_points", "parallel", "perpendicular", "collinear", "tangent", "smooth", "equal", "concentric", "midpoint", "symmetric", "equal_spacing", "handle_horizontal", "handle_vertical", "handle_parallel", "handle_perpendicular", "handle_equal", "segment_horizontal", "segment_vertical", "segment_parallel", "segment_perpendicular", "segment_equal", "segment_coincident", "segment_midpoint", "segment_collinear", "handle_collinear", "handle_tangent"] `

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
              "handle_equal",
              "segment_horizontal",
              "segment_vertical",
              "segment_parallel",
              "segment_perpendicular",
              "segment_equal",
              "segment_coincident",
              "segment_midpoint",
              "segment_collinear",
              "handle_collinear",
              "handle_tangent"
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
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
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
    "cmd"
  ],
  "title": "sketch.move",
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
| `sketch.move` | `entities` and/or `texts` (texts and QR codes moved or copied with them; either list may be empty, not both; see [Moving and copying texts](#moving-and-copying-texts)), and one of: `by` [dx, dy], `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move), `rotate` {`center` (point input; left out: the entities' middle), `angle` (radians)}; `copy` (default false); `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities, not the dimensions, and a turned copy leaves out the horizontal and vertical ones; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies, then the copied texts; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) and [Moving and copying sketch geometry](#moving-and-copying-sketch-geometry) |

## 3D sketch coordinates as expressions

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

#### Feature definitions > sketch > Offsets of a sketch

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

### Sketch commands > Sketch texts and QR codes

A sketch text (`sketch.add_text`, `sketch.edit_text`) and a QR code (a
text with `code`, `sketch.add_code`, `sketch.edit_code`) are kept in the
sketch's `texts` (see the sketch definition) and laid out at every solve;
their glyph contours bound profiles, but they are no sketch geometry:
Trim, Offset and the other sketch tools do not take them until
`sketch.explode_text` turns them into curves ([Explode
Text](#explode-text)). A text's place moves with `sketch.move`'s `texts`
([Moving and copying texts](#moving-and-copying-texts)).

#### Sketch commands > Sketch texts and QR codes > Text numbers as parameters

- The `angle` of `sketch.edit_text` turns the frame of a text in a frame:
  its rectangle turns about its corner (`frame`'s first point), as `sketch.move`'s `rotate` about that corner does, so that the
  text runs at the angle; the frame's size and its other constraints stay.
  Where a driving angle dimension between a side of the frame and a line
  that is no side of it holds the direction, that dimension's value
  changes, to an expression where the angle is one (`Slope`, or
  `90 deg - (Slope)` where the dimension measures from another direction),
  and the frame follows it. Without such a dimension an expression is read once
  and not kept. A frame that other constraints or dimensions hold is
  refused, `the text's frame cannot turn to this angle: other constraints
  or dimensions of the sketch hold it`, and nothing changes.

- A move of the text (`sketch.move`'s `texts`, which a drag of the text
  sends) leaves the coordinates and the angle that follow parameters
  where the parameters put them and moves the others. A copy (Move/Copy's
  Create Copy, the clipboard) has the numbers the text has at the copy.

### Sketch commands > Moving and copying sketch geometry

`sketch.move` moves its `entities` (points and curves) and `texts` once:
by an offset (`by`), Point to Point (`from`, `to`) or by a rotation
(`rotate`); with `copy` it moves copies and leaves the originals.

```json
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1", "c2", "c3", "c4"], "from": "p5", "to": "p10"}
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1"], "rotate": {"angle": 1.5707963267948966}}
```

(`angle` is a number in radians.)

#### Sketch commands > Moving and copying sketch geometry > Holding moved geometry where it was dropped

`hold`: constraints, as `sketch.add_constraint` takes them, that hold the
moved geometry where the user dropped it on a point or a curve (the
application's Move/Copy: its Target Point, its handle). They are added
after the move, in its undo step:

```json
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c4"], "from": "p3", "to": "p7", "copy": true,
 "hold": [{"type": "coincident", "point": "p3", "entity": "p7"}]}
```

#### Sketch commands > Moving and copying sketch geometry > Moving and copying texts

`texts`: the sketch's texts (QR codes too) moved or copied with the
`entities`, by any of the moves (`by`, `from` and `to`, `rotate`); either
list may be empty, not both:

```json
{"cmd": "sketch.move", "sketch": "F1", "texts": ["t3"], "by": [10, 0]}
{"cmd": "sketch.move", "sketch": "F1", "entities": ["c1"], "texts": ["t3"], "rotate": {"angle": 1.5707963267948966}, "copy": true}
```

### Adding constraints and dimensions > Inactive constraints and dimensions

In the definition, an inactive constraint or dimension has
`"active": false` and an optional `inactive_reason`, both written only
for an inactive one:

- `sketch.set_active` sets the flag: `{"cmd": "sketch.set_active",
  "sketch": "F1", "items": ["k7", "k9"], "active": true}`; `active` false
  with an optional `reason`. Activating is refused, the sketch left as it
  was, when the sketch then does not solve (`cannot be activated: the
  Vertical on a line can't hold with the activated constraints`, then
  `[conflicts: k3]` on its last line; see [Conflicting
  constraints](#conflicting-constraints)) or when an activated one is
  implied by the others (over-constraining, as `sketch.add_constraint`
  refuses it). One undo step, `Activate in Sketch1` or `Deactivate in
  Sketch1`. An equal spacing takes its spacing dimension with it either
  way, and activating the spacing dimension activates its equal spacing,
  since it applies only with it; deactivating the dimension alone leaves
  the equal spacing. A copy (`sketch.move` with `copy`) of an inactive
  constraint is inactive too.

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

## Equal spacing in sketches

- A copy (`sketch.move` with `copy`) of all the anchors copies the
  constraint among the copies (a turned copy drops a horizontal or
  vertical one).
