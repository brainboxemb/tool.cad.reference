{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "section",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/section.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/section.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body-mitcad824)) |

### Feature definitions > fillet

- `continuity`: `tangent` (G1, default) or `curvature` (G2). A G2 set
  touches the faces where the G1 rounding of its radius would (the
  asymmetric one at its distances) and its quintic cross-section follows
  the faces' curvature there; `tangency_weight` (0.1 to 2, default 1)
  pulls it closer to the edge's corner (larger) or to the chord (smaller).
  MitCad's own shape; variable radius G2 sets are unsupported.
  `section` (G2 only, mitcad#3878): `quintic` (default, the shape above,
  left out when written) or `two_span`, the cross-section of the G2
  roundings stored in `.f3d` designs, which the import gives: a B-spline
  of degree 4 with the knots 0, 0.5 and 1 (two quartic spans, C3 where
  they meet) whose inner poles at each end lie on the face's tangent at
  `f` = weight × turn / 8 and at 1/4 + 5/3 `f` (at most 0.95) of the way
  from the contact point to the corner the tangents meet in, turn the
  angle the faces' tangents turn through (a quarter turn at a right angle
  edge), the second moved off the tangent so that the curve takes on the
  face's curvature. At weight 1 on a right angle edge between planes it
  removes 0.1682 r² of the cross-section where the quintic removes
  0.1365 r² and a circle 0.2146 r² (the stored roundings' poles to 1e-15 at weights 1
  and 2; other angles and curved faces follow the same rule, not measured
  against stored roundings). Without curvature continuity a `section` is
  refused (`a fillet's cross-section shape is taken only with curvature
  continuity`). Test: `geometry.fillet_g2_two_span`.

### Feature definitions > pipe

- `section`: `circular` (default), `square` or `triangular` (equilateral);
  `size` is the circle's diameter, the square's side or the triangle's
  height (the volumes of the .f3d variant models: mitcad#25). The section
  is at right angles to the path at its start; a square's sides follow
  the path's plane, a triangle's corner points along the plane's normal
  (along the normal of a straight path) and the path runs through the
  middle of the triangle's height. Round a whole closed path in no plane
  (mitcad#2863: a crown, a wavy ring; smooth where its curves meet and
  where it closes) a square or a triangle keeps its angle to the axis the
  path winds round (the direction of the loop's vector area): a pair of
  sides, or the side under the triangle's corner, stays along the level
  normal axis x tangent, the corner points along the axis made square to
  the path, and every section is still at right angles to the path. The
  geometry sweeps it with that axis as a fixed binormal (a pipe shell on
  the path's own support surface, as a sweep's fixed binormal is swept,
  mitcad#397), so the section comes back to itself where the path closes
  and its sides meet the start's there, hollow or not. Only where the
  path's tangent keeps at least about 11.5 degrees (a sine of 0.2) from
  that axis all round; otherwise, as along a loop that winds round no
  axis (a figure of eight), the section follows the corrected Frenet
  frame as along an open path, which can come back turned about the path
  where it closes. A circle about the path closes along any frame
  (mitcad#2718). The model's warning that the path bends tighter than the
  pipe reaches takes a square's corner circle (half its diagonal) on a
  path in no plane, whichever way the square turns; round such a crown a
  3 mm square whose sides keep inside the crests' bends is built whole
  and still warned of. Test: `tools/cli/tests/sketch3d_pipe.json` (a
  square and a hollow square round a closed spatial fit-point spline,
  and a 3 mm square, a hollow one and the circular control round a steep
  crown of seven waves that bends as tightly as the reported one, each
  previewed and committed, the volume the section's area times the
  path's length) and
  `cli.pipe_closed_square_reported` (GitHub #911's design, filed with
  the reported designs under `MITCAD_MITCAD_REPORTED`: a 2 mm square
  previewed and committed, a 3 mm square, the 3 mm square hollow with a
  0.5 mm wall and the 3 mm circular control, each one solid with no caps
  whose volume is the section's area times the path's length; skipped
  only where the reported designs are not there).

### Feature definitions > coil

- `section`: `circular`, `square`, `triangular_external` (a corner
  pointing out) or `triangular_internal`; `section_size` the diameter of
  the circle, the side of the square or the height of the triangle (its
  radial extent). `section_position`: `inside`, `on_center` (default) or
  `outside` the diameter: the section's radial extent touches the
  diameter from inside, is centred on it, or touches it from outside. The
  section lies in the plane through the axis and moves by a screw motion
  (the helix's; the volumes of the .f3d variant models, mitcad#25), so
  the volume is the section's area times the path of its centroid.

### Commands > Visibility and display

- Sketches and construction features: by default a sketch is hidden
  while a feature uses it (a profile, curves or points; suppressed
  features and those after the marker count too) and shown while none
  does; construction geometry is shown. A sketch or a 3D sketch that
  projects or intersects another sketch's curves or points
  (`sketch.project`, also with `section`, and a 3D sketch's linked
  projections) does not use that sketch: the source stays shown while
  more of its curves are picked (mitcad#2045). A light bulb set with
  `set_feature_visible` wins; it is kept and saved with the feature
  (`"visible": true` or `false`) only where it differs from the default,
  so showing a hidden sketch that no feature uses forgets it.

### Commands > Analyses

The `analyses` query lists them in the order added: `name`, `type`,
`visible`, the `def`'s fields, and `section`: {`origin`, `normal`} (the
plane in design coordinates at the marker, offset and flip applied; the
origin is the plane's origin, see [References to
geometry](#references-to-geometry)), or `error` when the plane cannot be
found there (a face of a body that is gone or rolled back). A face
reference follows the model by its topological name, as features' do.

### Queries > Analysis queries

- `Document::analysis(query, json)` (C++ `analysis`) answers
  `properties`, `measure`, `interference`, `section`, `compare_step` and
  `datums` as text (`mitcad-cli`) or pretty JSON.

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut (mitcad#438): one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates (mitcad#2685) |

Mesh bodies (triangles without surfaces, from STL, OBJ and the meshes of
imported models) are sectioned and clipped triangle by triangle
(mitcad#392): the `section` edges are one straight edge per triangle the
plane crosses (an edge of triangles lying in the plane counts once), and
it has faces and an area only when the mesh is closed. The `clip` shape
keeps the triangles behind the plane, cut along it, with the section
faces as planar caps when the mesh is closed; when the plane removes
nothing it is the body itself. A body that mixes mesh faces with faces on
surfaces is an error.

By default, `section` queries and the `section`/`clip` shapes operate in
component-local coordinates, preserving the original API. With `world:true`,
the `section` query resolves its plane in design coordinates and measures
each visible occurrence separately; entries also include `occurrence` (UID
path) and `component`. Repeated bodies contribute once per visible occurrence.
Resolve an ambiguous plane reference with `section_plane` first and pass
its fixed `origin`/`normal` to this query.

The `section` and `clip` shape requests accept an optional `occurrence`
UID path for the **body**. When supplied, their input plane is in design
coordinates and is transformed into that occurrence's local coordinates.
The returned shape remains local: display it using the body's original
placement. The path must own the body. This gives every displayed component
the same physical cutting plane without applying placement twice.

### Queries > Section Analysis of many bodies

The bodies' booleans run on all cores (OCCT's thread pool, each body one
operation of `geometry::run_operation`, so a crash inside OCCT is that
body's error), and so do the sections of the `section` query with
`world:true` (`Kernel::clip_all` and `Kernel::section_all`, whose defaults
take one body after another). A body the plane does not reach needs no
boolean: its kept bounding box tells the bridge
(`core/cpp/bridge/analysis.cpp`) that the clip keeps or removes it whole,
or that the plane passes it farther than the body's tolerances, which
gives an empty section.

### Queries > Section Analysis off the UI thread

`prepare_clips(request)` (C++ `Document::prepare_clips`) takes the same
request as `analysis_clips` and `prepare_query(request)` a `section` query
(`{"query": "section", ...}`, the only query it prepares; another is
refused as an invalid prepared query): each takes from the document what
the work needs (each body's shape with the plane in its coordinates, the
answer's fields, or a body's error) while the document is idle, and its
`run()` works it out later without the document, on any thread, as the
document would have answered when it was prepared: what it holds of the
bodies stays as it was when the document changes. The section worker of
the application runs them (`app/framework/SectionWorker.hpp`). What they
hold is detached from the bodies when they are prepared
(`Kernel::detach_all`, whose default takes the shapes as they are): a
body the plane may cut or touch as a copy that shares no face, edge or
vertex with it, with the same face names, its box and its mesh faces'
triangles; a body the plane passes farther than its tolerances as
itself, its box measured then, which alone tells its clip (kept or
removed whole) and its empty section. So `run()` never reads a sub-shape
the application's view or a model job may write into meanwhile (meshes),
and what it clips can be meshed on its thread. A clipped body is what is
left of its copy (the copy itself when the clip leaves it whole after
all); a body the plane passes and keeps is its own shape, as with
`analysis_clips`. `input(i)` and `detached(i)` tell what the clip of body
`i` reads.
Both stop when the running thread's geometry is told to
(`geometry/cancel.hpp`): the bodies not started by then fail as
cancelled.

### Queries > Section Analysis past every body

The `section` query's answer also tells what the clip of the view does
with each body: each body's `clip` is `cut`, `kept` (whole: its box lies
behind the plane, touching it at most) or `removed` (whole: its box lies
on the plane's normal side, touching it at most), told from the body's
box as the `clip` shape and `analysis_clips` tell it without a boolean
(`analysis::clip_side`, within `Precision::Confusion`; a body without a
box counts as cut). `cut`, `kept` and `removed` count them; with `world`
they count the visible occurrences the query measures, a body once per
occurrence. A plane that cuts none of the bodies (`cut` 0) leaves the
view empty (all `removed`) or shows the bodies uncut (all `kept`), with a
zero `area` and `length`; a plane on a face of a body behind it keeps the
body (`kept`) while its section is that face. `prepare_query` answers the
same: the boxes are read when it is prepared. The text answer
(`Document::analysis`, `mitcad-cli`) adds `The plane cuts no body: <n>
kept whole, <m> removed whole` then. Section Analysis' panel shows a
warning instead of the zero totals in that case (`app/COMMANDS.md`).

## Sketch commands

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

#### Import and export > .f3d import with the timeline > From the dump IR

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped` (mitcad#3922), the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess, mitcad#3922); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point (mitcad#3687); a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read, mitcad#2789), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback (mitcad#1363) |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points it no longer has on its faces; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file no longer has comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | | not translated (fallback) |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on, mitcad#96); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version, mitcad#74) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores (mitcad#733) |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` (mitcad#468). The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine` (mitcad#673). Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale` |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane` (mitcad#469), `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (mitcad#157: each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links` (mitcad#161), the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`, mitcad#2794), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` decoder | `rib` | (mitcad#2790) `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | (mitcad#2790) `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper` (mitcad#733), others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file (mitcad#335); a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after (mitcad#3924); then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle, mitcad#733), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start, mitcad#733); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first (mitcad#719), unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point (mitcad#733); a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames, mitcad#87: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value, mitcad#81), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item, mitcad#2706) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../import/docs/f3d-components.md#items-without-a-translation)) |

## A section limited to its line

`add_drawing_view` of a `section` takes `bounded` (false): limited to its
line. Then only what lies on the normal's side **and** within the line's
stretch goes (the prism of that stretch of the plane along the normal, as
deep as the part), and only that stretch of the plane is cut and hatched;
the rest of the part stays whole and is drawn as seen. A flange cut along
a radius from beyond its rim to near its middle shows the upper profile
hatched and the lower half seen from outside, its holes hidden. The mark
on the parent runs along the line as drawn. `edit_drawing_view` takes
`bounded` (true or false) for a section that has its line on a parent
(`view 3 has no line on a parent view to limit its section to`
otherwise); any other view refuses it (`view 1 has no section line`).
The `drawing` query gives a section's `bounded`.

### Weld > The `welds` query

A row's `status` is `ok`, `error` (with the `error` a person reads),
`suppressed` or `rolled_back`; a weld not built has no joints, length,
volume or mass. `length` is the welds' total length along their joint
edges (mm, spots 0), `section` the bead's section (mm², a spot's nugget's
round section), `volume` the filler metal's (mm³: a solid bead's as the
kernel measures it, a cosmetic one's its section along its length and
round its corners; spot and stake welds lay none), `mass` the filler's
(kg) of the density of the first part's material (steel when it has
none), `all_around` whether the joint edges close a loop. A groove's row
has its `angle` (degrees) and `root_gap`, an intermittent weld's its
`weld_length` and `pitch`, a spot weld's its `pitch`.

## Projected curves as construction geometry

- Every source takes it: body edges, faces and vertices, curves and
  points of earlier sketches, a whole sketch, an Intersection Curve, and
  sections (`section`). Points stay points (no construction flag); a
  pick of a point alone gives a projected point as before.

## CAM: machine libraries edited in place and tool tables

| Query | Fields | Result |
|---|---|---|
| `cam_library_machine` | `library`, `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out) | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, material, cut}` and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (worked out for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post`) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection. Seconds to the µs; kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post`; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate`; the end is `cam_simulate`'s turned stock to the bit |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free and within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}]}`: a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, probes, lathe tools, tapered mills, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |

## Projections of a part of an edge

A linked projection of an edge (or of a `chain` of edges) may follow a
part of the source's curve: `"part": [a, b]`, from and to as fractions
of the curve's parameter range (0 its start, 1 its end, `a < b`); of a
chain, of the edges' curves joined into one. The source's curve is cut
there before it is projected (`project::curve_part` in `core/sketch`): a
line between its two points, a circle's, an ellipse's or a helix's arc
between its two angles, a B-spline's piece as a clamped B-spline through
the same points at the same parameters. A line's and a conic's part may
reach past the curve's ends (a fraction below 0 or above 1), along the
same line, circle or ellipse, a conic's by at most one turn in all: a
part of a whole circle over its seam (`[0.9, 1.1]`), or an arc a fraction
of a micrometre past its edge's end, to the corner where its neighbour
starts. A source of several curves, or a part that does not fit
(fractions not in order, a conic's over more than a turn, a helix's or a
B-spline's outside 0 to 1), gives no curve and the projection keeps its
last geometry, as a lost one does.
Only with an edge source: not with `section` or `outline`. A projection
with a part is not followed onto an edge that took its source's place
(mitcad#1784) and is no curve a 3D sketch keeps linked.

## Construction planes, axes and points as sketch references

`sketch.project` takes a construction plane, axis or point, or an origin
datum, as its `source`: `{"datum": "F5"}`, `{"datum": "z"}`, `{"datum":
"origin"}`. No `body`. The feature is a construction plane, axis or point
(or a joint origin or coordinate system, whose datum is a plane) before
the sketch in the timeline, in the sketch's component, or in another
component through `occurrence` (and `context`), as other geometry is
projected. What it adds (`crate::sketch::datum_project::datum_curves`):

| Source | Project (`section` false) | Intersect (`section` true) |
|---|---|---|
| point | a projected point where it falls on the plane along the sketch's normal | refused: `a construction point does not cross the sketch's plane: use Project to place it on the plane` |
| axis | a guide line along its direction in the plane, 100 mm long (`GUIDE_LENGTH`), its middle where the axis's origin falls on the plane; a point there when the axis is normal to the plane | the point where it crosses the plane; refused when it is parallel to the plane (`… is parallel to the sketch's plane, so it does not cross it`) or lies in it (`… lies in the sketch's plane, so there is no single point …`) |
| plane | refused: `a construction plane is not projected: use Intersect for the line where it crosses the sketch's plane` | a guide line along the line where the planes cross, 100 mm long, its middle at the point of that line nearest the plane's origin; refused for a parallel plane (`the construction plane is parallel to the sketch's plane, so they do not cross in a line`) and for the sketch's own plane (`the construction plane lies on the sketch's plane, so there is no single line where they cross`) |

Linked (`linked`), the sketch keeps a projection whose `source` is
`{"datum": "F5"}` (in text and messages `F5/datum`, `xy/datum`,
`ProjectionSource::Datum`) and `section` as given; each evaluation makes
the curves again from the datum as it then is (`features::sketch::
linked_datum`, reading the construction feature for the recompute cache),
so that they follow edits to the construction feature and its
parameters, also after saving and opening again. A datum that then gives
nothing (a plane turned parallel to the sketch) leaves the projection's
last geometry, as a lost source does. Unlinked, the curves stay where
they were made. A 3D sketch made from such a sketch does not keep the
projection linked.

## Positions of an assembly

- `sketch.project` with `position` (Project, with the Position picked
  beside the source): an edge, a face or a vertex of another component's
  body, picked with `occurrence` (and `context`), or with `section` its
  section, seen where the Position places both occurrences and as it
  makes the body. Always linked; the projection's `link` keeps the
  Position's id (`{"source", "target", "position"}`), so another
  projection of the same edge in another Position is a curve of its own.
  Refused for another sketch's curves, construction planes, axes and
  points, intersection curves, geometry of the sketch's own component and
  together with `assembly_link`.

## A sketch's curves in an IGES file

A wire path through a whole body, for wire EDM, laser engraving or a
cutting table (GitHub mitcad/Mitcad#1163), is a sketch on the cutting
plane with a whole-body section in it, written to a DXF or an IGES file:

2. The section of the whole body: `sketch.project` with `body` and
   `section` (no `source`; linked by default in the application), the
   application's Create › Project / Include › Intersect with the body
   picked in the Browser. Every curve where the plane cuts the body's
   faces goes into the sketch, outlines and the contours of holes alike,
   without picking edge by edge.

## G2 fillet cross-section of two quartic spans

- A fillet set with `"continuity": "curvature"` takes `"section"`:
  `quintic` (default, MitCad's own shape, left out when written, so designs
  saved before read alike) or `two_span`, the cross-section of the G2
  roundings stored in `.f3d` designs (its rule under `fillet`,
  `continuity`). A `section` without curvature continuity is refused in
  words. The Fillet panel has no input for it and keeps the one a set was
  loaded with.

### BUILD: timber construction > Library metadata the model reads

The library's format is in [docs/libraries.md](../../../docs/libraries.md#build-components)
(*Timber*). The model reads these fields of a source's `build` block,
leniently (unknown fields are ignored, a value is a number in mm, kg,
kg/m³ or % or a text with its unit):

- **A timber member**: `role: "profile"`, `kind: "timber"`. `section`
  `{width, height}` is the actual size: the section lies on XY centred at
  the origin, `width` (W) along X and `height` (T, the thickness) along Y;
  `L` runs along +Z. `nominal` `{width, height}` is the nominal size (at
  20 % moisture), with an optional `name`, the nominal size it is sold by
  (`2x4`, mitcad#3210), which the cut list carries. `material` `{species, finish, grade, density, moisture,
  product}`: `species` `spruce`, `pine`, ...; `finish` `sawn`, `planed` or
  `dimensioned`; `grade` (`""` or `C24`, ...) the default grade;
  `density` kg/m³; `moisture` %. `availability` `standard` or
  `less common`. `tolerance` is carried, not used. `length` as a
  profile's (`parameter` `L`, `min`, `max`, `stock` the stock lengths,
  `default`). `frames`: `end_a`, `end_b` (kind `end`) and four `face`
  frames `face_xp`, `face_xn`, `face_yp`, `face_yn` at z = 0 on the side's
  centre line, z out of the side, x along +Z (as slot frames). No
  `system`, no slot frames, no `mass_per_metre`: the mass is the density
  times the volume (W × T × the length).

### BUILD: timber construction > edge_frame

- Along a sketch line, `start_meets` and `end_meets` (mitcad#2200,
  *Joint conditions*) keep the joint the member's end A (at `start`) or
  end B (at `end`) is in: `{"to", "edge", "section", "own"}`. `to` is
  `near_side` (the end's section middle on the side of the other member
  facing it), `far_side` (on its far side) or `corner` (a shared miter's
  long point: the end square to its line through the point where the
  outer sides of both members cross; the other member's end there is its
  line's end nearer this one); `edge` the other member's sketch line, in
  the same component; `section` and `own` the other member's and this
  one's section across their lines, `[x min, x max, y min, y max]` in mm
  in the frame of each line as it runs from its start to its end (x and y
  as above, `reversed` left out). The end is worked out from both lines
  at every evaluation and `start` or `end` adds to it; a line along the
  other one fails the feature in words.

### BUILD: timber construction > Lists

`build_cut_list` (a design without timber answers exactly as before):

- With timber the answer adds `timber: true` and `totals`
  (`{running_metres, volume, mass}` over the timber rows), and every row
  adds `kind` (`timber` or null), `material` (`{species, finish, grade,
  density}`, the grade the part's own), `nominal` and `section`
  (`{width, height}`, mm; `nominal` adds `name`, the nominal size the
  member is sold by, when its part's `nominal` has one: lumber's `2x4`,
  mitcad#3210), `availability`, `running_metres` (length ×
  quantity / 1000) and `volume` (m³, the section's area × length ×
  quantity; the area W × T, a profiled board's `board.area`). A timber
  row's `mass` (each) is the density × the area × length.

## Section curves in sketches

`sketch.project` with `"section": true` (mitcad#389) adds the curves where
the sketch's plane cuts a face (`source`, a face name; every face of a
name without `#k`) instead of the face's projected boundary:

- Refused: a vertex (`a section's source is a face, an edge or a body`);
  a face or edge that is not before the sketch or that the plane does not
  cut (`the sketch's plane does not cut it (or nothing named so is before
  the sketch)`); a body the plane does not cut (`the sketch's plane does
  not cut the body`); `sketch.project` without `source` and without
  `section` (`needs a source`).

## Drawings

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit; or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the isometric and section views) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`, mitcad#3310) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper (mitcad#1408, [DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies; also the fallback when the exact projection fails, and for mesh bodies). Views of bodies with free-form faces (not planes, cylinders, cones, spheres or tori), or with many edges on B-splines against many faces (mitcad#1033), or with many pairs of edges on B-splines whose lines lie on each other in the view (mitcad#2871: a railing seen along its posts, the handrail's notch edges on the posts' circles), come from a triangulation either way, their edges as lines and arcs where they follow them, polylines elsewhere (mitcad#962: exact edges took half a minute a view on modelled threads): within 0.02 mm of the edges on the sheet at the view's scale (0.1 mm in the model at 1:5), and never farther than 1.5 times a 2000th of the bodies' size (mitcad#1671). Only those bodies, and the bodies whose outline in the view overlaps theirs, take the triangulation: the others keep the exact edges when they are not slow on their own |
| `drawing` | none | a drawing kept in the design (`D1` or its name, *Drawings in the design*), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

## BUILD: timber frames

`build_frame` (class `remote`) takes `kind` (`wall`, `floor` or `roof`),
`part` (the members' timber: studs, joists, rafters; `role: profile`,
`kind: timber`, cut to length, with its `section`) and, by kind, the fields
below. Points are in the BUILD host's coordinates, lengths values (mm or
an expression), openings numbers in mm. `name` (optional) names the frame
(`Wall 1`, `Floor 1`, `Roof 1` by default; unique among the frames); the
members' components are named after it and their role (`Wall 1 stud
(3)`). `fastener` (optional) is a wood fastener: two of them, sized from
the members (*Wood fasteners*' default), are driven at every junction of
two of the frame's members that has no connector; a junction they are
refused at is left as it is.

## Selections by names and as entities

The `measure` query's selections (*Analysis queries*, *Measure in the
design*) also take what an agent has at hand without looking up ids
first, and every refusal names the values that would be taken
(mitcad#985; `api::analysis` `resolve_selection`, `occurrence_path`,
`selection_transform`):

- **Errors name the placements.** A body or construction feature of a
  component placed more than once, without an occurrence, is refused
  with each path that places it and its names (`Plane1 is in a
  component placed 3 times: O1/O2 (Arm:1/Pin:1),
  O1/O3 (Arm:1/Pin:2), O1/O4 (Arm:1/Pin:3); give one as occurrence`). An occurrence that
  does not place it, a path through the wrong parent (`Pin:2 is
  placed in Arm, not in …`) and an occurrence that does not
  exist (`occurrence O9 does not exist`) are refused with the same list
  (`…; Plane1 is placed at O1/O2 (Arm:1/Pin:1), …`); a root body or
  datum given another occurrence: `… is in the root: give no occurrence,
  or ""`. At most ten paths are listed, then `… and n more; the instances
  query lists them`. Measurement objects' picks (*Measurement objects*)
  are placed by the same code and refused with the same texts, and a
  body of Section Analysis's shapes (`section`, `clip`) given an occurrence
  that does not own it lists the paths that do.

## Drawings in the design

| `type` | Fields when added | What it shows |
|---|---|---|
| `base` | `direction` (`front` (default, from -Y), `back`, `top` (+Z), `bottom`, `left`, `right` (+X), `iso` (front, right, above), `iso_top_left`, `iso_bottom_right`, `iso_bottom_left`; `{"toward_eye", "x_axis"}`; or `{"toward_eye", "up"}`: the application's camera), `subject`, `at` (where its box's middle goes; the sheet's middle, moved right clear of the other views; a view placed for itself is moved on while it overlaps another, then the other way, never out of the sheet's area for views, and stays where it would go, overlapping, when there is no room), `scale` (`"fit"` or left out: the largest ISO 5455 scale at which it takes two fifths of the sheet at most each way) | the subject from that direction |
| `projected` | `parent`, `side` (`right`, `left`, `above`, `below`, or a corner `above_right`, …; from `at` when left out), `at` (where its box's middle goes; beside its parent, moved away from it clear of the other views, never back past it: with no room that way it stays beside its parent, overlapping) | an orthographic view seen from that side of its parent (third angle) or from the opposite one (first angle); at a corner, the view from that corner (an isometric view of a standard one) |
| `section` | `parent`, `line` (two sheet points on the parent), `flip` (look the other way), `bounded` (false: the whole plane; true: limited to the line, mitcad#2479), `section_type` (`view`: what lies in the plane and behind it; `cross_section`: only what lies in the plane, mitcad#3892), `placement` (`removed`; `revolved`: a cross-section turned onto its line on the parent, its `at` not used, mitcad#3892), `letter` (the next free: A, B, … without I, O, Q), `hatch` (true), `at` (where its box's middle goes; beside its parent on the side it is seen from in third angle, on the other side in first angle, clear of the other views, moved away from its parent only) | the parent's subject cut by the plane through the line and the parent's direction; what lies on the normal's side (left of the line as drawn, `flip`: right) goes and the view looks at the cut along -normal; the line, its arrows and letters are drawn on the parent |
| `detail` | `parent`, `center` (a sheet point on the parent), `radius` (sheet millimetres on the parent, 10), `letter`, `at` (where its centre goes; right of its parent, clear of the other views, moved away from its parent only) | what the parent shows inside the circle, projected in the detail's own style as its parent looks (a detail of a section cut by the section's plane), at twice the parent's scale unless given; the circle and its letter are drawn on the parent |

## How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`,
mitcad#140): the `bodies` and `instances` queries' `volume`, `area` and
`center`, `properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the
reports' masses and volumes, the print estimates ([Print analysis](commands-2.md#print-analysis) and
the Make tab's), the design checks (`"volume"`, `"area"`) and the
imports' reports. So the same body gives the same value everywhere.

### Flex > The `flex` feature

- `item`: the item itself, a copy of a [Flex type](#flex-types) or one
  written here; the design keeps it whole, so it opens the same without
  the library:
  - `name`;
  - `section`: `{"type": "round", "diameter": d}`, `{"type":
    "rectangular", "width": w, "height": h, "corner_radius": r}`
    (`corner_radius` 0 when left out) or `{"type": "outline", "loops":
    [[<segment>, …], …]}`: closed loops of curves in section coordinates
    (millimetres; the first loop the outside, the others holes; segments
    as a sketch profile's: `line`, `arc`, `circle`, `ellipse`,
    `ellipse_arc`, `bspline`). **Section coordinates:** the origin is on
    the route, `x` is the section's width (it lies along the surface the
    item rests on), `y` its height, away from that surface; the route's
    direction is `x × y`. A rectangle is centred on the route; an outline
    lies where it is drawn, and rests on the surface with its lowest
    point (its least `y`);
  - `wall`: makes a round or a rectangular section hollow, the wall
    inside the section; less than half the diameter or half the smaller
    side. An outline is hollow by its own inner loops, and takes no
    `wall`;
  - `bend_radius`: the smallest radius of the route's centre line. One
    value for a round section. For another section it is the radius of
    bending over its flat side (about the section's `x`), and
    `bend_radius_edge` the radius of bending over its edge (about its
    `y`); either left out (or `null`) says the item does not bend that
    way. A round section must have a `bend_radius`;
  - `max_twist`: the most the section may turn about the route, radians
    per millimetre of length (a non-round section only; left out: no
    limit);
  - `appearance`, `material`: ids of an appearance and of a material:
    the design's own or built-in ones. The item's body gets them when
    the item is made, and again when an edit changes what the item
    names (a look set on the body by hand stays through the item's
    other edits); a material brings its own appearance unless the item
    names one. Left out, or an id the design does not have: the
    component's defaults;
  - `mass_per_length`: grams per metre (reported with the length; the
    hanging slack's shape does not depend on it);
  - `origin`: `{"library": "built_in" | "user" | "project", "id": …,
    "version": n}` where the copy came from; left out for an item written
    in the design.

- `profile`: `{"sketch": "F4", "region": "r{…}"}`, a closed region of a
  sketch before the feature as the section instead of the item's
  `section`, followed when the sketch changes. The sketch's own
  coordinates are the section coordinates above (its origin on the route,
  its y axis away from the surface); where the sketch lies in the model
  does not matter. Saved as a type, its loops become an `outline`.

## The work steps of a sketch

- **Recording.** Every `sketch.*` command whose edit makes items records
  them as one step: its `id` (`s<n>`, one more than the largest in the
  sketch), its `kind` (the command's name without `sketch.`:
  `rectangle`, `add_line`, `project`, `fillet`, `add_constraint`,
  `add_dimension`, `add_text`, `paste`, `import_svg`, …; `intersect` for
  a `sketch.project` with `section`) and the ids of the items, texts
  (`t<n>`) among them. The command's answer names it: `"step": "s3"`. A
  command that makes nothing (a drag, a new value) records none.
  `sketch.explode_text`'s new curves and points are a step
  `explode_text` (mitcad#2163).

## Line art of the design: model_render's SVG

`model_render` with `format: "svg"` (an MCP tool, not a command:
`docs/mcp.md`, "Line art as SVG") answers the camera's view as black
vector lines for figures in manuals, instead of a shaded PNG. The model
draws it with `Document::render_lines` (`core/model/src/preview/lines.rs`):

- `section`, `overlay`, `print_colors` and `edges: false` are refused:
  they are the PNG's.
