{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.add_constraint",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.add_constraint.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.add_constraint.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.add_constraint.json)

## Native command JSON Schema

Adds a constraint; a coincident between two curves' end points merges them into one point. A point of coincident, horizontal\_points, vertical\_points and symmetric may be a line's or an arc's midpoint "c\<n\>:mid" (no point is made; it follows the curve). Its reference: model\_reference \{"command": "sketch.add\_constraint"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_constraint" ` | Yes |  |  |
| ` constraint ` | ` object ` | Yes | A constraint as in the sketch definition, without id; model\_reference \{"feature": "sketch"\} gives each type's fields |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` auto ` | ` boolean ` | No | Only when safe: refused when the others imply it, it conflicts or the solve moves anything | default: ` false ` |
| ` check ` | ` boolean ` | No | Nothing changes: answers \{"check": true\} when the constraint would be added, else refused as it would be | default: ` false ` |
| ` near ` | ` array ` of (` number `) | No | Where the curves were picked, a sketch point (mm): a perpendicular of a line and a spline holds its right angle at the crossing nearest the spline's point there; other constraints ignore it | minItems: ` 2 `; maxItems: ` 2 ` |


### Structure: ` constraint `

- ` type ` — ` string ` (required in this object): enum: ` ["coincident", "horizontal", "vertical", "horizontal_points", "vertical_points", "parallel", "perpendicular", "collinear", "tangent", "smooth", "equal", "concentric", "midpoint", "symmetric", "equal_spacing", "handle_horizontal", "handle_vertical", "handle_parallel", "handle_perpendicular", "handle_equal"] `

### Structure: ` near `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_constraint",
    "constraint": {
      "line": "c3",
      "type": "horizontal"
    },
    "sketch": "F1"
  },
  {
    "cmd": "sketch.add_constraint",
    "constraint": {
      "entity": "p5",
      "point": "p2",
      "type": "coincident"
    },
    "sketch": "F1"
  },
  {
    "cmd": "sketch.add_constraint",
    "constraint": {
      "entity": "c7",
      "point": "c3:mid",
      "type": "coincident"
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
  "description": "Adds a constraint; a coincident between two curves' end points merges them into one point. A point of coincident, horizontal_points, vertical_points and symmetric may be a line's or an arc's midpoint \"c<n>:mid\" (no point is made; it follows the curve). Its reference: model_reference {\"command\": \"sketch.add_constraint\"}.",
  "examples": [
    {
      "cmd": "sketch.add_constraint",
      "constraint": {
        "line": "c3",
        "type": "horizontal"
      },
      "sketch": "F1"
    },
    {
      "cmd": "sketch.add_constraint",
      "constraint": {
        "entity": "p5",
        "point": "p2",
        "type": "coincident"
      },
      "sketch": "F1"
    },
    {
      "cmd": "sketch.add_constraint",
      "constraint": {
        "entity": "c7",
        "point": "c3:mid",
        "type": "coincident"
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "auto": {
      "default": false,
      "description": "Only when safe: refused when the others imply it, it conflicts or the solve moves anything",
      "type": "boolean"
    },
    "check": {
      "default": false,
      "description": "Nothing changes: answers {\"check\": true} when the constraint would be added, else refused as it would be",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.add_constraint"
    },
    "constraint": {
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
    "near": {
      "description": "Where the curves were picked, a sketch point (mm): a perpendicular of a line and a spline holds its right angle at the crossing nearest the spline's point there; other constraints ignore it",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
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
    "constraint"
  ],
  "title": "sketch.add_constraint",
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
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` | a `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`; a constraint that older geometric constraints imply in part replaces them: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint that replaces one it makes redundant](#a-constraint-that-replaces-one-it-makes-redundant)); `auto` (default false): only when safe, nothing else changes (see [Constraints a drawing tool adds automatically](commands-2.md#constraints-a-drawing-tool-adds-automatically)); `check` (default false): nothing changes, the answer `{"check": true}` says it would be added, else it is refused as it would be (see [A constraint only checked](#a-constraint-only-checked)); `near` (`[x, y]`, optional): where the curves were picked, for a `perpendicular` of a line and a spline (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place-mitcad3946)) |

### Feature definitions > sketch

- `constraints` (`k<n>`, shared with dimensions): `coincident` (`point`,
  `entity`: a point or a curve; `sketch.add_constraint` merges two curve
  ends instead, see [Points that become one](#points-that-become-one);
  with a curve or a point a derived offset computes, it holds the point
  on the exact offset of the source, see `offsets` below, mitcad#2278),
  `horizontal`/`vertical` (`line`),
  `horizontal_points`/`vertical_points` (`a`, `b` points), `parallel`,
  `perpendicular`, `collinear`, `tangent`, `smooth` (G2), `equal` (lines; circles and arcs;
  ellipses by their minor radius); `tangent` and `smooth` take an optional
  `at` (a point, mitcad#783): the end of each curve at that point (joined
  to it, else the nearer end), so that a curve can be tangent at both ends,
  to different curves or to the same one; with `a` and `b` the same open
  spline whose ends are both `at`, the spline is smooth where it closes;
  an elliptical arc takes a `tangent` or `smooth` only with a spline that
  ends at one of its ends (mitcad#2107); a `tangent` also between an
  ellipse or elliptical arc and a circle or arc, in either order
  (mitcad#3235): at the point both curves hold (an end of the arc held on
  the ellipse by a `coincident`, a shared end, `at`), else where they come
  nearest to touching, the contact then moving along both curves; an
  ellipse takes no other `tangent`.
  Without `at` (older designs), at the point the curves share or their
  nearest ends,
  `concentric` (`a`, `b` curves), `midpoint` (`point`, `curve`),
  `symmetric` (`a`, `b`: points or curves, `axis`: a line to mirror
  about, or a point as the center they are a half turn apart about, see
  [Symmetry about a center point](#symmetry-about-a-center-point-mitcad3394);
  `radii`, two circles or arcs only, default true: their radii are made
  equal too, see [Symmetry of circles with fixed radii](#symmetry-of-circles-with-fixed-radii);
  `centres`, two arcs about a line only, default true: false leaves the
  centres to other constraints, see [Mirror holds each point
  once](#mirror-holds-each-point-once-mitcad3491)),
  `equal_spacing` (`anchors`, `mode`, `direction`; see [Equal spacing in
  sketches](commands-2.md#equal-spacing-in-sketches)).
  `perpendicular` (`a`, `b`, mitcad#2114) takes two lines, a line and a
  circle or arc in either order, or two circles or arcs. With a line, the
  center of the circle or arc lies on the infinite line: the line need not
  reach the arc, only its extension passes through the center, as with two
  perpendicular lines. Two circles or arcs: the circles they lie on cross
  at right angles, `|c1 c2|^2 = r1^2 + r2^2` (one degree of freedom, as
  for two lines); for arcs the crossing may lie on an arc's extension.
  Circles with a common center (coincident centers or a `concentric`)
  conflict with it; ellipses, conics and points are refused. A spline or
  fitted spline goes with a line (either order; see [Perpendicular to a
  spline](#perpendicular-to-a-spline-mitcad3902)), with anything else it is
  refused.

### Sketch commands > Points that become one

Curves are joined only through a shared point (Offset's chains, the
chain selection, the free-end markers); two ends held together by a
point-to-point `coincident` are two ends. So (mitcad#259, mitcad#260,
mitcad#1191, `sketch/points.rs`):

- `sketch.add_constraint` with a `coincident` between two points that are
  both ends of curves (lines, arcs, elliptical arcs, spline ends) merges
  them: one is kept (a fixed point over a free one, else the one more
  constraints and dimensions name, else the lower id) and everything that
  named the other (curve ends, constraints, dimensions, text frames) names
  the kept one. Constraints and dimensions that then say nothing go (a
  distance between the two points, a point-on-curve on a curve the point
  now ends, the same constraint twice); a point symmetric to itself about
  a line becomes a point on the line. The sketch is solved with the
  coincidence first, where it solves, so the kept point is where the solve
  puts it; a merged sketch that does not solve, or that the merge
  over-constrains, is refused, and nothing changes. It stays a constraint
  when either point is no curve end (a lone point, a centre, a spline's
  inner point), one curve has both points, both are fixed, or either is
  projected, computed by a derived offset or a pattern's. Existing
  constraints are not migrated.

### Sketch commands > A constraint that replaces one it makes redundant

A new constraint the others already imply is refused ("the new constraint
would over-constrain the sketch: …"; a new driving dimension "the new
dimension …", without ids since mitcad#1566). When it is implied only in part, it
replaces the older constraint it makes redundant, as the user's last
intent (mitcad#287, `SketchEdit::drop_implied` in `sketch/edit.rs`): a
rectangle standing on a projected line, its bottom `horizontal` and its
left corner `coincident` with the line's left end; a `coincident` of its
right corner with the line's right end fixes the corner's x, which
nothing else does, and its height, which the left corner and the
`horizontal` already fix. The `horizontal` goes and the `coincident` is
added:

- `sketch.add_constraint` removes older geometric constraints from the
  redundant sets the new constraint makes (the solver's diagnosis), one
  at a time, each only when it lowers the redundant count, until the
  count is back where it was before the command; the new constraint must
  still take at least one degree of freedom away.

### Sketch commands > A constraint only checked

`sketch.add_constraint` with `"check": true` (mitcad#2184) runs the same
edit on a copy of the design and drops it: nothing changes, not the
sketch, its solution, the undo history or the evaluated design
(`Document::check_sketch_edit` in `core/model/src/document.rs`). When
the constraint would be added the answer is `{"check": true}`, with the
`merged` and `implied_removed` the command would give; otherwise the
command is refused with the words the plain command would give (implied
by the others, a conflict, a kind of curve it does not take). With
`auto` it checks the automatic addition.

### Sketch commands > Symmetry of circles with fixed radii

A `symmetric` constraint of two circles or two arcs mirrors their
centres and makes their radii equal (an arc: its ends mirrored, start to
end). When the others already make the radii equal (both dimensioned,
or an `equal`), `sketch.add_constraint` leaves the radius equality out
(mitcad#865, `SketchEdit::fit_symmetric` in `sketch/edit.rs`) and stores
the constraint with `"radii": false`: it then mirrors the positions only
(the centres, and an arc's end directions from its centre), so that it
takes what is not fixed yet instead of over-constraining the sketch:

- Implied in part, it replaces the older geometric constraints it makes
  redundant, as in [A constraint that replaces one it makes
  redundant](#a-constraint-that-replaces-one-it-makes-redundant), never a
  dimension: four Ø10 circles in a dimensioned square, the bottom left
  one free along a construction diagonal (1 degree of freedom), and a
  Symmetry of the two left circles about the x axis: the radii are left
  to the dimensions, the bottom left centre's `coincident` with the
  diagonal goes, and the sketch is fully constrained.

- Implied in full, it is refused as before (`the new constraint would
  over-constrain the sketch: …`).

- Without `radii` (all designs before), or with two radii free, the
  radii are made equal as before.

### Sketch commands > Rounded corners of offsets and partly implied constraints

- **A constraint implied only in part is kept.** `sketch.add_constraint`
  (and `sketch.add_dimension`, `sketch.set_driven`, `sketch.set_active`
  and the holds of Move/Copy) refuse what the others imply in full: it
  raises the solve's redundant count and takes no degree of freedom away
  (`SketchEdit::require_needed` with `edit::Freedom`; "the new constraint
  would over-constrain the sketch: it takes no freedom away, the others
  already fix all it constrains (a dimension can be added as driven)"; a
  person reads one whole message for each kind of change, `conflict::implied`
  since mitcad#3303: "the new constraint would over-constrain the sketch:
  it takes no freedom away, the others already fix all it constrains", "the
  new dimension … (it can be added as a driven dimension)", the sentence
  above being the agents' detail). A
  constraint that contradicts the others is refused by what blocks it
  ("… can't hold with the new constraint", [Conflicting
  constraints](#conflicting-constraints)). One that raises the count but
  takes at least one degree of freedom away is added: the centre of an arc
  tangent to two parallel offset lines slides along the corner's bisector
  (its radius is free); a `coincident` of the centre with the corner is two
  equations of which one (the centre on the bisector) follows from the
  tangents, and it fixes the radius. Before, it was refused as if the
  others fixed all it constrains. Where removing older geometric
  constraints brings the count back, they still go in its favour first
  ([A constraint that replaces one it makes
  redundant](#a-constraint-that-replaces-one-it-makes-redundant)); else
  its redundant part is listed in `redundant` like any other, and undo,
  the constraint list and the sketch's status show it as any constraint.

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

## Symmetry about a center point

```json
{"cmd": "sketch.add_constraint", "sketch": "F1",
 "constraint": {"type": "symmetric", "a": "p1", "b": "p4", "axis": "p9"}}
{"cmd": "sketch.add_constraint", "sketch": "F1",
 "constraint": {"type": "symmetric", "a": "c3", "b": "c6", "axis": "p9"}}
```

## Mirror holds each point once

- **An arc whose centre another copied arc holds:** an exact offset's
  arc shares its source arc's centre point, as do arcs drawn about one
  centre point. The copy of the first holds the centre; the other takes a
  Symmetry with `"centres": false` (`symmetric` of `sketch.add_constraint`
  takes it too, for two arcs about a line only): the end of `a` and the
  start of `b` mirrored, and the end of `b` in the mirrored direction of
  the start of `a`, the centres left to the other constraints (the
  solver's `SymmetricEnds`). It is written only when false, so older
  designs read and save as before.

- **Unchanged:** a point's own Symmetry (a picked point no curve holds),
  ellipses (their points' Symmetries and the Equal of the minor radius),
  splines, a Symmetry added by hand (`sketch.add_constraint`, mitcad#865's
  `radii`), and the other Modify commands.

## Constraints and dimensions on Fit Point Spline handles

- `sketch.add_constraint` and `sketch.add_dimension` take them as any
  other (`"dimension": {"type": "handle_length", "handle": "c4:p1:after"},
  "value": 5`); the `dof`, `conflicts`, `set_dimension`, Undo and Redo work as
  for any other constraint or dimension.

```json
{"cmd": "sketch.add_constraint", "sketch": "F1", "constraint": {"type": "handle_horizontal", "handle": "c4:p1:after"}}
{"cmd": "sketch.add_dimension", "sketch": "F1", "dimension": {"type": "handle_angle", "handle": "c4:p2:after", "to": "c4:p1:after"}, "value": "60 deg"}
```

In the application the Dimension tool and the constraint tools
(Horizontal, Vertical, Parallel, Perpendicular, Equal) show and pick the
handles of every editable Fit Point Spline as they pick lines: one handle
gives a length, a handle and a line or another handle an angle; the
labels and glyphs sit on the handle.

## Circles tangent to derived offsets

GitHub mitcad/Mitcad#1339. A `tangent` (`sketch.add_constraint`, `a` and
`b`, no `at`) between a circle or an arc of the sketch and a curve a
derived offset computes (an offset of a chain with a spline or an
ellipse, the line and arc pieces of a mixed chain too) holds the circle
tangent to the exact offset of the source curve, not to the fitted
spline, and keeps the result linked to Sketch Offset:

- The circle's centre is on the exact offset of the source by the
  distance plus or minus its radius, `c = S(t) + (d ± r) n(t)` (`n` the
  source's unit normal on the offset's side, `d` the distance read for
  every solve as a known value; the solver's `TangentToOffset`), solved
  with the source in the same solve: the circle touches the offset where
  its normal is the source's.

- The side (the circle beyond the offset, or between it and the source)
  and the contact are taken for every solve where the circle's centre is
  when the solve starts: the side of the offset it is on, measured
  against the offset as the sketch last stored it (the distance its
  curve's ends are at from the sources, so that a circle beyond an
  offset whose distance grows past it stays beyond and moves out with
  it), and the place on the picked curve nearest the centre. Of several
  candidate contacts (a wavy curve, a curve with several parts) the
  nearest is taken, and the contact `t` stays within the part of the
  source curve the picked curve shows (what is cut where it meets a
  neighbour's offset, and stretches that fold over, are left out), as a
  point held on the curve does (mitcad#2278).

- Every solve starts the circle where it touches (its centre moved along
  the normal there, an arc moved whole with its ends), unless it is fixed
  or its centre is, so that a new Tangent moves the circle onto the
  offset and leaves the source where it is.

- The circle stays tangent as the source changes, as the distance changes
  (`sketch.edit_offset`), through undo and redo and in the saved design
  (the constraint is the ordinary `tangent`, `{"type": "tangent", "a":
  "c7", "b": "c9"}`).

- Refused in words, before any geometry moves: a round corner arc of the
  offset ("… is a round corner of an offset of a spline or an ellipse: a
  circle or an arc is held tangent to the offset's other curves, not to
  its round corners"), a curve other than a circle or an arc ("… only a
  circle or an arc of the sketch can be held tangent to it; constrain its
  source for the rest"), two computed curves, and a Tangent at a chosen
  end (`at`). A contact the solve cannot reach (the part the circle
  touched gone, or the circle fixed away from the offset) is a conflict:
  the change is refused and nothing moves. Converting such a sketch to a
  3D sketch is refused until the Tangent is removed.

- Unchanged: Tangent between ordinary curves and with exact offsets (of
  lines and arcs, which are solver curves), Coincident with derived
  offsets, the Offset command, and the refusal of every other constraint
  and dimension on what a derived offset computes.

- Tests: `core/model-tests/sketch-offset/src/sketch_offset_tangent_3847_tests.rs`
  (the reported case through the api: source drag, distance edits, undo,
  redo, reopening and a radius dimension; a round corner and a line
  refused; a contact out of reach refuses the change and moves nothing),
  `core/sketch/src/offset_tangent_3847_tests.rs` (both sides of a spline
  offset, two candidate contacts on a wavy offset, an ellipse's offsets
  outward and inward, circles and an arc on the line piece of a mixed
  chain kept within it, refusals) and
  `core/solver/tests/planar/tangent_offset_3847.rs`.

## Perpendicular to a spline at the picked place

A `perpendicular` of a line and a `spline` or `fitted_spline` (or a curve a
derived offset computes, see [Perpendicular to a
spline](#perpendicular-to-a-spline-mitcad3902)) whose line and curve share
no point holds its right angle at a contact of its own. Where the line
crosses the curve more than once, or not at all, the place where the curve
was picked chooses that contact:

- `sketch.add_constraint` takes `near` (`[x, y]`, sketch coordinates): where
  the curves were picked. For such a `perpendicular` without an `at` of its
  own, the relation stores `at`, the parameter of the curve's point nearest
  `near` (the curve as the sketch solves at that moment); for any other
  constraint `near` is ignored. The Perpendicular tool sends the click on
  the spline; picks taken from the selection send none.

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

## Constraints a drawing tool adds automatically

The sketch tools add the constraints the geometry they have just drawn
already satisfies (mitcad#1024; `app/COMMANDS.md`): an end at a
circle's quadrant is held on the circle and level or plumb with its
centre, a line drawn level gets `horizontal`, a line ending where it
touches a circle gets `tangent`. They add them with
`sketch.add_constraint` and `"auto": true`, which adds the constraint
only when that is safe (`SketchEdit::add_constraint_if_safe`,
`core/sketch/src/auto.rs`):

- the others do not imply it, in full or in part: the redundant count
  does not rise. Unlike a plain `sketch.add_constraint`, no older
  constraint is removed in its favour ([A constraint that replaces one it
  makes redundant](commands.md#a-constraint-that-replaces-one-it-makes-redundant)),
  no Symmetry is fitted, and a `coincident` of two curve ends is refused
  instead of joining them into one point;

- the sketch still solves with it (no conflict);

- the solve moves no point and changes no radius by more than 1e-9 mm
  (`AUTO_CONSTRAINT_TOLERANCE`): the geometry stays as drawn.

Otherwise the command is refused and nothing changes; the message says
why after `auto constraint k<n>: `: `redundant`, `conflict: <the
solver's reason>` or `moves p3 by 1.000e-2 mm` (the point or curve that
moved most). The tools skip such a constraint without a hint and log
the reason. Accepted, the result is that of any `sketch.add_constraint`
(`constraints`: the new id). Order matters for a tangent: a line end
first held on a circle (`coincident`) is then tangent there, at the
shared point; the tools add the end holds first.

Example: a circle of radius 10 about the origin and a line from
(-20, 10) to (0, 10). `coincident` of the line's end with the circle,
`vertical_points` of that end and the centre, and `tangent` of the
circle and the line are added; a `horizontal` of the line is then
refused as `redundant` (the end above the centre on the circle and the
tangent make the line level), and so is the same tangent again. A
`horizontal` of a line 0.01 mm off level is refused as `moves p… by
5.000e-3 mm`, where a plain `sketch.add_constraint` would level it.

## References between the entries of a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions-mitcad1897)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

## Auto Constrain of a sketch

**Phase 1, relations** (`relations`), in this order, the stronger first:

1. Curve ends (and lone points, a centre with an end) within the length
   tolerance of each other: two curve ends become one point, as
   `sketch.add_constraint` joins them (mitcad#260); the others get a
   point-to-point `coincident`.
