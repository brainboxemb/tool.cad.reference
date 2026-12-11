{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "datum",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/datum.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/datum.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `datum` | `uid` (`F3` or `xy`) | `type` `plane`: `origin`, `normal`, `x_axis`, `y_axis`; `axis`: `origin`, `direction`; `point`: `point`; `display_size` and `drawn` as `datums` gives them |

### Feature definitions > construction_plane, construction_axis, construction_point

Fractions and lengths beyond a path's ends continue straight along the
end tangent. A plane's frame (`x_axis`, `y_axis`) is what a sketch on it
uses: offsets and angles move the reference frame; other planes take the
model X axis projected onto them (Y when X is along the normal). Inputs
that do not fit (parallel lines, collinear points, lines that pass each
other) fail the feature with a message. The `preview` of a construction
feature adds its `datum`.

#### Commands > Visibility and display > Display size of construction planes and axes

- The `datums` and `datum` queries list `"display_size"` for a datum that
  has one (left out otherwise); the design file keeps it on the feature
  (`"display_size": 40`, left out when not set), a design comparison lists
  it as a `display_size` change. Deleting the feature forgets it; a file
  with a size on another feature reads without it, a size that is not a
  positive number is refused. Code: `document/browser.rs`. Tests:
  `core/model-tests/api/src/datum_display_size_tests.rs`.

- **Where it is drawn (mitcad#1827, GitHub mitcad/Mitcad#321):** without a
  `display_size` a construction plane or axis is drawn at the size and
  shape of what it is made from, worked out with the feature
  (`features/construction/drawn.rs`), so it follows the model. The
  `datums` and `datum` queries (and a construction feature's preview,
  under `datum`) give it as `drawn`:

### Queries > Analysis queries

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut (mitcad#438): one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates (mitcad#2685) |

## Preview

`preview` takes an `add_feature` or `edit_feature` command and evaluates
it on a copy of the document without committing it. An `add_feature`'s
`component` (mitcad#1856) evaluates it in that component, as
`add_feature` would add it there; the active one when left out. The
result:

- A pattern adds `elements`: every element's transform as 3 rows of 4 by
  element number, suppressed ones too, and `element_points`: where each
  element is, by the same numbers ([Where a pattern's elements
  are](#where-a-patterns-elements-are-mitcad3050)). A construction feature adds its
  `datum`. A sweep adds `sweep_path`, where its profile lies on its path
  ([sweep](#sweep), mitcad#795); a pipe too, with the number of its
  path's sharp corners ([pipe](#pipe), mitcad#1448).

## The choices of a press held still on a view

- **Within reach, as a click takes it**: a point (an edge's end, a
  circle's centre, a curve's extreme point) within 2 mm of paper, an
  edge, a circle, a round face or a cut line's piece within 3 mm, where
  the view shows it (inside a detail's circle, beside a break's bands).
  What is taken follows the want as the click's does: `dimension` and
  `any` (and `datum`) points and wholes, the Dimension tool's centre
  pattern circles too; `round`/`circle` circles and round faces;
  `straight`/`line` straight edges (and for `straight` the centre lines
  the view draws); `point` and `snap` points (for `point` a circle's or a
  round face's centre within reach too); `edge` model edges whole. With
  `from` (a dimension's first pick) the extreme points along the line
  from it are among them, as for the click.

## Drawing picks: a round face only where the view draws it

A follow-up of "a plain click takes hidden and tangent lines only where
the view draws them" (mitcad#3499). `drawing_pick` (and
`add_drawing_annotation`'s picks given as sheet points), for every `type`
and `want` but `snap`:

- **A straight edge the view draws along a round face's axis** (both its
  ends on the axis's line, within 0.05 mm of paper): a click on the axis
  (within half the radius) for `any`, `dimension` or `datum` takes that
  edge rather than the face, whichever is nearer the eye. `round` and
  `circle` still take the face.

## Plane Along Path's path limits in its preview

The preview of a `construction_plane` of type `along_path` (`add_feature`
and `edit_feature`) reports, beside its `datum`, where its path begins and
ends as the plane reaches them, for the panel's markers at Distance 0 and
1 (GitHub mitcad/Mitcad#1194):

```json
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false}
```

- `start`, `end`: the path's points at the fractions 0 and 1 (with
  `physical`, at the lengths 0 and `length`), through the same path
  evaluation as the plane (`EvalContext::path_point`): the chain's order,
  `reversed`, the occurrences the path is linked from; in the datum's
  coordinates, as `datum.origin` is.

- `length`: the path's length in mm, as its fractions measure it
  (`resolve_path_length`, `core/model/src/features/geom_ref.rs`): the sum of
  a sketch chain's pieces, a 3D sketch's route or an Intersection Curve
  measured along it; for a path of body edges how far the fraction 2 lies
  past the fraction 1 along the end tangent, as the kernel's chain goes on
  straight past its end.

- `closed`: the two points one, within the join tolerance of where they
  lie (`join_tolerance_of`, mitcad#3563): a closed sketch chain, a circle, a
  closed route.

- `at` and `tangent` (mitcad#3895): where the previewed plane stands, for
  its Distance handle; see "Plane Along Path's Distance handle" at the end.

## Plane Along Path's Distance handle

GitHub mitcad/Mitcad#1195. The `path_limits` of a `construction_plane` of
type `along_path` in its preview (`add_feature` and `edit_feature`, the
section "Plane Along Path's path limits in its preview") also say where
the previewed plane stands on its path, for the panel's Distance handle
that drags the plane along the path:

- `tangent`: the path's unit tangent there, the way the distance grows
  (the plane's normal before `flip`; with `flip` the `datum`'s normal
  points against it). In the datum's coordinates, as `datum.origin` is.

## Selections by names and as entities

The `measure` query's selections (*Analysis queries*, *Measure in the
design*) also take what an agent has at hand without looking up ids
first, and every refusal names the values that would be taken
(mitcad#985; `api::analysis` `resolve_selection`, `occurrence_path`,
`selection_transform`):

- **Origin datums by name.** `datum` (and a text selection) takes the
  origin datums by id or name in any case: `"xy"`, `"XY"`, `"xz"`,
  `"yz"`, `"x"`, `"y"`, `"z"`, `"origin"`; with `occurrence` it is that
  occurrence's own origin datum. Anything else that is no construction
  feature is refused as `invalid datum top: a construction feature
  ("F5") or an origin datum ("xy", "xz", "yz", "x", "y", "z", "origin")`.
  The `datum` query takes them the same way.

- **The entity form.** A selection can be an entity as `ui_state` lists
  the selection and `ui_select` takes it: `kind`, `owner`, `name`,
  `occurrence` (its `geometry`, `reference` and `text` are taken and not
  used, so an entity can be passed on unchanged). `face`, `edge` and
  `vertex` are `{"body": owner, kind: name}`, `body` is `{"body":
  owner}`, `plane`, `axis` and `point` are `{"datum": owner}` (`name`
  empty), each with the entity's `occurrence`; so `{"kind": "point",
  "owner": "origin", "name": "", "occurrence": "O1/O3"}` is that
  occurrence's origin point. Other kinds (sketch curves, profiles,
  components, sketches, features) are refused (`a sketch entity cannot be
  measured: …`), as is an entity that also gives `body`, `face`, `edge`,
  `vertex` or `datum`.

### Annotations > Datums and feature control frames

- **`datum`**, a datum label (ISO 5459) on a planar face, an edge, a
  round face (its axis) or a datum plane or axis: its `letter`, one or two
  capitals but I, O and Q, each letter once in the design; left out, the
  first free one (A, B, C, … Z, then AA, AB, …). Its default name is `Datum<letter>`
  (`DatumA`). Its leader ends on the feature in a filled triangle: the
  drawing's `terminator` is `datum`. The label is `{"text": "A", "datum":
  "A"}`.

## Annotations on drawing views

| `type` | Picks | Shows |
|---|---|---|
| `linear` | two | the distance of the picks along the view's x (`"along": "horizontal"`), its y (`"vertical"`; from the picks when left out: the axis they lie further apart along) or `"aligned"` (square to a straight edge picked, else along the line between them); a straight edge stands for its middle, its extension line starts at its end nearer the dimension line |
| `angle` | two straight edges or centre lines (mitcad#1693, below) | the angle between them as seen, an arc about their corner (refused for parallel ones) with an arrow at each end, each along the chord from its tip to the arc's point an arrow length back so that its base's middle lies on the arc; the value outside the arc's middle, across its bisector, its near edge 1 mm clear of the arc whatever the text's height (mitcad#1433) |
| `radius`, `diameter` | a circle or a round face, or a centre pattern's circle (mitcad#1693, below) | its true radius or diameter: end on, a line from the centre (across for a diameter) to the rim, run on to the text on a shoulder; from the side, a linear dimension across it |
| `ordinate` | an origin and a point | the point's coordinate from the origin along the view's x or y (`along`), on a leader to the origin's level |
| `center_mark` | a circle seen end on, or a round face from the side | crossed centre lines beyond the rim, or the face's centreline |
| `centerline` | a round face, two circles or points, or two parallel edges | the axis; the line through the centres; the line halfway between the edges, over both |
| `note` | one | `text` (lines split at `\n`) on a shoulder, a leader to the pick's point nearest where it was clicked |
| `datum` | one | the letter (`letter`; the first one neither the drawing's datum labels nor the model's have) in a square on a leader ending in a filled triangle (ISO 5459, mitcad#1294; a filled dot on a face picked face on, `terminator`, mitcad#1296): the triangle's base along the pick at the tip (an edge's direction, a circle's tangent, a round face's outline; square to the leader on a point), on the square's side of it; the leader from the triangle's apex to the middle of the square's side that faces it (bottom, top, left or right), never through the square or its letter |
| `frame` | one | `frame`'s cells (the characteristic's symbol drawn as lines, the zone, the datums) on a leader from the end of the frame its arrow lies beyond, else from the middle of its lower or upper side, never through the frame (mitcad#1294) |
| `finish` | one | ISO 1302's symbol on the surface: `finish` `{"process": "any" \| "removal" \| "no_removal", "text": "Ra 1.6"}` |
| `hole_callout` | a hole's circle seen end on, or its round face from the side (mitcad#2054, below) | the lines the model's hole callout writes for that hole (count, `Ø` or thread, `THRU` or `↧` depth, counterbore or countersink), on a shoulder with a leader to the pick, worked out whenever the sheet is drawn; `format`'s `before`, `after` and `replace` |
| `weld` | one: an edge, a corner or a joint's edge (mitcad#2350) | a weld symbol by ISO 2553 or AWS A2.4 as the drawing's standard says: its arrow side's and other side's welds with their sizes, all around, field weld and tail (`weld`; *Weld symbols on drawing views*) |
| `edge_break` | one: an edge or a corner (mitcad#3793) | an edge break symbol by ISO 13715: a passing, an undercut or either, with one limit or the upper over the lower (`edge_break`; *Edge break symbols on drawing views*) |

**Datum labels on an extension line and on a face** (mitcad#1296, ISO
5459):

- A Datum Label click inside a planar face's outline, where the view
  sees the face face on and no edge, point or round face is within reach
  (the `drawing_pick` query's `type` `datum`, or its `want` `datum`;
  `seen` `face`), picks the face with the point: `{"body", "face",
  "on_face": [u, v]}`, the point in the face's own coordinates
  (millimetres from its plane's origin along axes chosen from the
  plane's normal, in its body's coordinates), so it keeps its place on
  the face when the model or the view changes. The face nearest the eye
  wins. The tip is that point; `slide` moves it over the face's plane.
  `on_face` is refused with an edge or a point.

The `drawing` query's sheet asked for has `annotations`: each view
annotation in its file form with `view`, `broken`, `label` (its words on
one line: `40 ±0.1`, `Ø10 H7`, a note's lines joined by ` / `, a datum's
letter, a frame's cells joined by ` | `), `value` (a dimension's, mm or
radians), `measured` (a dimension's value as the sheet writes it without
its own texts: its prefix, value and tolerance, `40 ±0.1`, what a
`format.replace` stands in place of; mitcad#1292), `warning` (a fit code out of range, a datum referred to that no
label has), `box` (on the sheet), or `error`; then the text notes
(`"type": "text"`, `text`, `at`, `box`). Views list `center_marks`,
`retrieved_dimensions` and their annotations' ids. Groups: `dimension`
(`id` `A3`), `center-mark`, `note`, `datum`, `feature-control-frame`,
`surface-finish`, `retrieved-dimension`. The export draws them and counts
the dimensions in its `dimensions`.

## A drawn line's own edge, the hovered body and the preview's value

**A line the view draws is its straight edge's.** A click for anything
(`drawing_pick`'s `want` `any`, `dimension` or `datum`, the Dimension
tool's Auto, a linear dimension, a note) that finds a round face seen from the side
(`"seen": "axis"`) on its outline, nearer the outline than half its
radius from its axis, picks instead the straight edge drawn along that
outline within 3 mm of paper, parallel to the axis: the edge where a
rounded tube's corner meets its flat side lies on the tube's long line,
which is also the round face's outline. Alone that edge is the tube's
length. A click on the face's axis keeps the face, and the `radius`,
`diameter` and centre mark types (`want` `circle`) pick the face on its
outline too.

## Coordinate System

- **Its datum** is a plane with the frame (as a joint origin's): the
  `datum` and `datums` queries give `type` `plane`, `origin`, `x_axis`,
  `y_axis` and `normal` (Z). So everything that takes a plane with its
  frame takes it: a sketch on it (`sketch.create` with `"plane": "F5"`:
  the sketch's x and y along the frame's X and Y), a joint's or joint
  origin's geometry (the frame itself), Align's plane, and another
  coordinate system's `z_axis` (its Z).
