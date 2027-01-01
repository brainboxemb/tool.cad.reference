{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "profiles",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/profiles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/profiles.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `profiles` | `hashes`, `sketch` (optional: a sketch's uid or name, as [Feature names are not unique](#feature-names-are-not-unique) reads it; only that sketch's regions; a name or uid no sketch has is refused), `measures` (optional: each region's `area`, `center` and `box`; MCP asks for them), `point` (optional, `[u, v]` in sketch coordinates: only the region that holds it), `texts` (optional, false: which regions are the letters of a sketch text) | `sketch`, `sketch_name`, `component` (the sketch's component, `C0` for the root's; the profile commands take a region by themselves only of the active component), `region`, `consumed` (an extrude uses it), `face_bounded`: true when an implicit supporting-face boundary participates; `outline` (whether the region is in its sketch's outline set, false for a hole's disc; left out for a face-bounded region and for a sketch whose closed curves cross) and `curves_cross` (true on every region of a sketch whose closed curves cross, see [The outline set](sketch-projections.md#the-outline-set)); with `"hashes": true` also `hash` (16 hex digits of the region's geometry and sketch frame: the same while the profile's face would be the same); with `"measures": true` also `area` (mm², the outer loop less the holes, exact on its curves: lines, arcs, circles, ellipses, elliptical arcs and splines) and `center` (its centre of area, `[u, v]`, exact too) and `box` (`[[u, v], [u, v]]`, its least and greatest corner; a curved edge's from points along it); with `"texts": true` also `text_ink` (the ids of the texts, `["t5"]`, whose letters' strokes the region is or is a piece of) and `text_openings` (those in whose letters it is an opening), each left out when there is none and for a QR code, see [A whole sketch text as one profile](sketch-projections.md#a-whole-sketch-text-as-one-profile); `point` decides on the curves themselves (a point 1e-6 mm inside a curved edge is found), see [Exact profile measures](sketch-projections.md#exact-profile-measures) |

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

## Auto Fix

A feature whose stored reference is no longer found exactly is computed
with what the model found instead and keeps a warning naming both: a
region `found as` another region or the sum of several ([Profile
references after a sketch change](sketch-projections.md#profile-references-after-a-sketch-change)),
a face, edge or vertex a sketch change renamed ([Names after a
sketch change](#names-after-a-sketch-change)).
The definition keeps the old reference, so the warning stays. Auto Fix
(`core/model-commands/src/document/auto_fix.rs`, `api/auto_fix.rs`)
writes into the definitions what the model found and used, so that the
bodies stay as they are and the warnings go:

- **What it writes** is read from the warnings themselves, which name the
  stored reference and exactly what the computation used: `face F2:side(c1[c4,c2])
  found as F2:side(c1[c4,c9]) after a change in Sketch1` replaces the name
  wherever the definition holds it (a face, the faces of an edge or a
  vertex, a plane or a sketch on the face, a projection). `region r{…}
  found as r{…} + r{…} after a change in Sketch1` gives a reference in a
  list of `profiles` every region it was found as, at its place and in
  that order, each once (a region the list has later moves up); a region
  reference elsewhere (a loft section, a sheet's panel slot) takes the
  main region, the first one named, which is the one the computation used
  there. Only references of the sketch the warning names are changed.

### Scripts > A query's answer from mitcad-cli run

Code: `tools/cli/main.cpp` (`info_or_run`). Test:
`cli.sketch_text_overlap_reported`
(`tools/cli/sketch-text-overlap-reported-test.py`, skipped without the
font file): a reported case of letters whose outlines overlap, rebuilt
with the real fonts. One sketch with "Test" and "Roboto Black" in Roboto
Black (the openly licensed font file in the private test files'
`sketch-text-overlap/` under `MITCAD_MITCAD_REPORTED`, found by its
content id) and "Arial Black" in Arial Black where it is installed
(`MITCAD_ARIAL_BLACK`, else the usual Linux path; its text is left out
without it), 10 mm high. Every letter is one region in the sketch's
outline set (an i two: its dot apart) with its counters as regions
outside it (T, t, s none; e, R, A one; B two), no closed curves cross,
and one Extrude of every letter's regions, 5 mm, builds, also after a
Recompute All. Each letter extruded by itself has its regions' area
times 5 mm within 0.1 %: the `profiles` query measures `area` on the
loops' curves (exact, see
[Exact profile measures](sketch-projections.md#exact-profile-measures)), while a
filled counter or a missing piece changes it by that whole area. The one
Extrude's volume is the letters' sum and an i's two pieces add up to it,
both to a part in a million, and the saved design opened again (its
texts laid out from their stored outlines) has the same volume.

### Sketch commands > Sketches on round faces

`plane` in `sketch.create` (and `sketch.redefine_plane`) takes
`{"face": "F2:side(c1)", "body": "F2.b0", "developed": {"angle": 0.5}}`
(`body` optional, `angle` radians, default 0) for a cylindrical or conical
face of the bodies before the sketch (faces that are general cones and
cylinders: [Surface Loft to a point from curves or edges; sketches on
general cones and
cylinders](sweeps-surfaces.md#sketches-on-general-cones-and-cylinders)):

- The `sketch` query has `surface` (null on a plane): `kind`
  (`cylinder`, `cone`), `axis` (`origin`, `direction`: a cylinder's at
  the sketch's y = 0 and along its y axis, a cone's at its apex where its
  radius grows), `radius` (a cone's at the sketch's origin), `half_angle`
  and `apex` (a cone), `internal` (the material outside: a bore's wall)
  and `frame`, the *carrier plane*: the sketch's frame (the query's
  `frame` too) is a plane parallel to the axis through the sketch's
  origin, the face's outward normal its normal; a sketch point is wrapped
  from it onto the face as Emboss wraps a sketch
  ([emboss](sweeps-surfaces.md#emboss)). The `profiles` query's regions
  and the sketch's own geometry are in these flat coordinates. The
  `sketch_surface` query maps sketch points onto the face and back
  ([Sketch queries](#sketch-queries)).

### Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.create` | `plane` (default `xy`; `xz`, `yz`, a construction plane `"F5"`, a planar face `{"face": …, "body": …}` (`body` optional; `placed`, a frame carried with the face, may be given, see [A face sketch on a tilted face](core.md#a-face-sketch-on-a-tilted-face)) or a cylindrical or conical face `{"face": …, "body": …, "developed": {"angle": …}}`, see [Sketches on round faces](#sketches-on-round-faces)), `frame` (its own frame on the plane), `name` (optional; default the next `Sketch<n>`), `occurrence` and `context` (optional: a plane of another component, linked as `plane_link`, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)), `upright` (default false; without `frame`: the frame that shows the design upright, see [An upright sketch frame](#an-upright-sketch-frame)), `origin` (optional: `"face_center"`, a vertex, an edge's centre or middle, or a construction point, see [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane)), `project_face` (default false: on a planar face, its outline projected into the sketch, linked, in the same undo step; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)), `project_face_construction` (default false: with `project_face`, the outline's curves are construction geometry, bounding no profile; see [The face's outline as construction geometry](sketch-projections.md#the-faces-outline-as-construction-geometry)) | adds a planar sketch at the timeline marker; one undo step `Add Sketch2`; result `uid`, `name`; with `project_face`, `projected` (the outline's entities) or `warnings` (why it was not projected); refusals of a plane or an origin as in [A sketch's origin on its plane](#a-sketchs-origin-on-its-plane) and [Sketches on round faces](#sketches-on-round-faces) |
| `sketch.redefine_plane` | `plane` (optional, as `sketch.create`; left out: the sketch keeps its plane), `occurrence`, `context` (as `sketch.create`), `offset`, `x`, `y`, `angle` (values: numbers or expressions, kept as the sketch's own parameters; left out: kept, a plain zero: none), `flip` (left out: kept), `upright` (on a new plane: the upright frame), `origin` (as `sketch.create`, or `"plane"` for the plane's own; left out: kept on the same plane, dropped on another) | the sketch moved to another plane or face and placed there, its 2D coordinates kept; a plane or origin made at or after the sketch, or one the sketch does not find, is refused and the document is unchanged; result `uid`, `name`, `plane`, `plane_link`, `placement`, `plane_changed`, `label`, `parameters`, `warnings`, `frame`, `origin`, and `failed_features`; one undo step `Redefine Plane of Sketch1` (see [Redefine Sketch Plane](#redefine-sketch-plane)) |
| `set_sketch_place` | `sketch` (a sketch of either kind, `sketch` or `spatial_sketch`), `occurrence` (the occurrence path from the root to the sketch's component, `O2`, `O1/O4`; empty or left out: none kept) | keeps the occurrence a sketch of a component placed several times was made at, display state saved with the design; an undo step `Place Sketch4` that recomputes nothing (none when nothing changes); refused for a sketch that is not there, a feature that is no sketch, or a path that is not one or does not lead to the sketch's component; answer `{}` (see [Where a repeated sketch was made](#where-a-repeated-sketch-was-made)) |
| `sketch.add_text` | `text` (may be left out with `value`), `height` (required), `at` (or `frame`; `at` is a position [x, y] only: a text has no point there), `angle`, `spacing` (percent) — `height`, `angle`, `spacing` and each coordinate of `at` a number or a parameter's name or an expression the text follows (see [Text numbers as parameters](#text-numbers-as-parameters)) — `font`, `bold`, `italic`, `align` (`left`, `center`, `right`), `valign` (`baseline`, `bottom`, `middle`, `top`), `frame` (three point ids, or `{"corner": [x, y], "diagonal": [x, y]}`: a new construction rectangle, turned by `angle`), `path` (`{"curve", "valign", "above", "fit"}`, see [Text on a path across the curve](#text-on-a-path-across-the-curve)), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing` (mm), `width_scale` (percent, default 100) and `frame_margin` (mm) — each a number or a parameter or expression the text follows —, `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `glyphs` (stored outlines, see the sketch definition's `texts`), `font_file` (a font file's path instead of `font`: the file's family becomes `font`, its outlines of the text are stored; a file that cannot be read or is not a font is refused), `value` (a text parameter's name or a text expression the text follows, [Text parameters](parameters.md#text-parameters)) | a text whose glyphs bound profiles; result `texts` [its id]; undo step `Add Text to Sketch1`; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.edit_text` | `id`, and any of `text`, `at`, `height`, `angle`, `spacing` (each a number, or a parameter or expression the text follows; a number replaces one; the `angle` of a text in a frame turns the frame, [Text numbers as parameters](#text-numbers-as-parameters)), `font`, `bold`, `italic`, `align`, `valign`, `path` (the whole path, with its `valign`; a path given drops the place's parameters), `flip_x`, `flip_y`, `cap_height`, `wrap`, `line_spacing`, `width_scale`, `frame_margin` (each a number or a parameter or expression the text follows), `fit_frame`, `pen_align`, `ink_top`, `no_kerning`, `font_file` (a font file's path; `""` leaves the file for `font`), `value` (a text parameter's name or a text expression the text follows; `""` stops it following one and keeps its string, [Text parameters](parameters.md#text-parameters)) | the fields left out stay; a new `text`, `font`, `bold` or `italic` drops the text's stored `glyphs`; for a text in a font file it stores the file's outlines again (refused when the file is not there, or when its path came with the design and no `font_file` is given), and another `font` leaves the file; see [Sketch texts and QR codes](#sketch-texts-and-qr-codes) |
| `sketch.add_code` | `text` (the content), `at` (the lower left corner of its modules, default [0, 0]), `module` (the module size, mm, default 1) — `module` and each coordinate of `at` a number or a parameter's name or an expression the code follows — `angle` (radians, a number), `kind` (`qr`), `ecc` (`L`, `M` default, `Q`, `H`) | a text with `code` (see the sketch definition's `texts`), `texts` [its id]; undo step `Add QR Code to Sketch1`; a content no QR code holds (too long for the level) or a module size not greater than zero (with the values the expressions give) is refused in words; see [QR codes](#qr-codes) |
| `sketch.edit_code` | `id` (`t5`), and any of `text`, `at`, `module` (`at` and `module` as in `sketch.add_code`; a number replaces a parameter), `angle`, `ecc` | undo step `Edit QR Code in Sketch1`; refused as `sketch.add_code` |
| `sketch.explode_text` | `text` (`t5`: a text or a QR code) | the text becomes plain, unconstrained, not construction lines and splines (degree 2 or 3, by their control points) where it is laid out at the command, the pieces of each contour sharing their end points; its frame or path curve stays; later features' names of its pieces rewritten to the new curves (a name that cannot be mapped is a warning); result: the editing commands' fields (`entities`, `removed`: the text), `made` (the new curves in order: contour by contour, piece by piece), `rewritten` (`{"uid", "name"}` of each feature changed), `warnings`; undo step `Explode Text in Sketch1`; refused in words for a text that does not exist or has no outlines; see [Explode Text](#explode-text) |
| `sketch.add_rectangle` | `corner` [x, y] (a position only: the corner is a new fixed point; `sketch.rectangle` takes point ids), `width`, `height` (values) | a dimensioned rectangle: fixed first corner, horizontal and vertical constraints, `width` and `height` dimensions; result also `curves`, `region` |
| `sketch.add_circle` | `center` [x, y] (a position only: the centre is a new fixed point; `sketch.circle` takes a point id), `diameter` (value) | fixed centre and a diameter dimension; result also `curves`, `region` |
| `sketch.add_point` | `at` [x, y] (a position: the new point; its coordinates may be expressions, see [Point coordinates as expressions](core.md#point-coordinates-as-expressions)), `fixed` (default false) | |
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint, see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs); `made`: the line |
| `sketch.rectangle` | `mode`: `two_point` (`a`, `b` corners), `three_point` (side `a`–`b`, `c` on the opposite side: a position [x, y] only), `center` (`center`, `corner`); `a`, `b`, `center` and `corner` are point inputs (an existing point is that corner, or the centre point held at the diagonal's middle); `construction`; `radius` (value, optional: rounded corners, [Rounded rectangles and fillets of several corners](#rounded-rectangles-and-fillets-of-several-corners)) | four joined lines (counter-clockwise), horizontal and vertical (perpendicular for `three_point`), a construction diagonal with the centre at its midpoint for `center`; with `radius` also four arcs (`made`: the lines, then the arcs) |
| `sketch.circle` | `mode`: `center` (`center` point input, `radius`), `two_point` (`a`, `b`: a diameter), `three_point` (`a`, `b`, `c`), `two_tangent` (`lines` [2], `radius`, `near`: a position [x, y] only), `three_tangent` (`lines` [3]); `construction`; `a`, `b` and `c` are point inputs: an existing point is held on the circle with a `coincident` | tangent constraints for the tangent modes |
| `sketch.arc` | `mode`: `three_point` (`start`, `through`, `end`), `center` (`center`, `start`, `end`: the direction of the end, a position [x, y] only, `clockwise`; the result's `inputs.end` is the arc's end point on that side, the end as written also for a clockwise arc), `tangent` (`from`: an end point of a curve, or with `curve` a point or a position [x, y] partway along that line, arc, circle or ellipse, see [Tangent arcs from inside a curve](#tangent-arcs-from-inside-a-curve); `end`), `normal` (`from`: an end point of a line or a circular arc, `end`; `toward` (optional, a position [x, y]): the side the arc leaves toward, else the side `end` is on; see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs)); `curve` (optional, `tangent` and `normal`): the curve ending at `from` that the arc continues, by default the one leaving `from` nearest the way to `end` (see [Tangent arcs from a shared point](#tangent-arcs-from-a-shared-point)); `construction`; the other points are point inputs: `start` and `end` are the arc's ends, `center` its centre point, and an existing point as `through` is held on the arc with a `coincident` | `tangent` adds a tangent constraint; `normal` leaves `from` square to its curve: it holds the arc's centre on the line with a `coincident`, or adds a construction line from the circular arc's centre to `from` that the new arc is tangent to; refused from a spline or an ellipse and for an `end` straight across from `from` |
| `sketch.polygon` | `center`, `vertex` (point inputs: an existing point as `center` is the polygon's centre point, no new one is made; as the `vertex` of an inscribed polygon it is the first corner; a circumscribed polygon's `vertex` is a position [x, y] only), `sides` (3–256), `inscribed` (default true; false: `vertex` is a side's middle), `construction` | joined lines that stay a regular polygon (four degrees of freedom: placement, orientation, size): inscribed, equal sides with the corners on a construction circle; circumscribed, the sides tangent to a construction circle and the corners on a second construction circle around the same centre point (the first circle is the one through `vertex`). A polygon in a stored design keeps the constraints it was stored with; `sides` outside 3–256 is refused |
| `sketch.slot` | `mode`: `center_to_center` (`a`, `b`), `center_point` (`center`, `end`: an end's centre), `arc` (`center`, `start`, `end`: the direction of the far end, a position [x, y] only); `width` (a number); the other points are point inputs: an existing point is that end arc's centre, the slot's middle (held at its centre line's middle) or the arc slot's centre; `construction` (default false: true makes the outline construction geometry too) | two end arcs, two tangent sides, a construction centre line or arc with the arc centres at its ends; a straight slot's end arcs held Equal, an arc slot's equal by its tangents alone (no Equal, which would repeat them) |
| `sketch.ellipse` | `center` (point input), `major` (end of the major axis; a point input), `minor_radius` (a number), `start` and `end` (point inputs; an elliptical arc), `construction` | |
| `sketch.spline` | `points` (point inputs), `degree` (optional), `closed` (optional), `tangents` (optional), `construction` | without `degree` a cubic through the points (a `fitted_spline`); with it, a B-spline with these control points; `closed` (fit points only, at least three): the cubic runs on from the last point back to the first and is smooth (C2) through it; `tangents` (fit points only): each point's own tangent `[dx, dy]` or `null` ([Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines)); the result's `inputs` has `points` and, for an open spline, `start` and `end`: the points at the curve's own two ends (its first and last fit or control point), for a closed spline neither |
| `sketch.conic` | `start`, `end`, `apex` (point inputs: the ends and the shoulder), `rho` (optional, 0.5: a number between 0 and 1, a parameter's name or an expression), `construction` | a conic whose end tangents meet at `apex`; `made` is the conic; one undo step `Add Conic to <sketch>`; refused in words for `rho` outside (0, 1), two of the points at one place (or one point given twice) and `apex` on the line through the ends; see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.set_rho` | `curve` (a conic), `rho` (a number, a parameter's name or an expression; `""` stops it following a parameter) | one undo step `Change Rho in <sketch>`; refused for a curve that is no conic and a value outside (0, 1); see [Conic curves in a sketch](#conic-curves-in-a-sketch) |
| `sketch.equation_curve` | `sketch`; `mode` (`explicit`, the default, `parametric` or `polar`); the mode's formulas as texts: `y` (explicit, of `x`), `x` and `y` (parametric, of `t`), `r` (polar, of the angle `t`); `start`, `end` (the range: an expression, or a number as commands give values: an explicit curve's `x` in mm, a polar curve's angle in radians, a parametric curve's `t` plain); `tolerance` (mm, 0.01 when left out, from 0.000001 to 10); `construction` (false); `variable_unit` (`none`, the default, `length` or `angle`: [a variable with a unit](#equation-curve-variables-with-a-unit)) | a fit point spline through points the formulas place, following the parameters; one undo step `Add Equation Curve to <sketch>`; result: the editing commands' fields, `made` (the curve), `curve`, `points` (its points in order), `point_count`, `closed`, `deviation` (the largest distance of the spline from the formulas found, mm), `capped` (the points reached the most a curve takes with the deviation still above the tolerance); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.edit_equation_curve` | `sketch`, `curve`; any of `mode`, `x`, `y`, `r`, `start`, `end`, `tolerance`, `construction`, `variable_unit` (each left out stays as it is; the formulas a new mode does not use are dropped) | one undo step `Edit Equation Curve in <sketch>`; result as `sketch.equation_curve`'s, without `made`; the start point keeps its id (an open curve's end point too); see [Equation curves in a sketch](#equation-curves-in-a-sketch) |
| `sketch.insert_spline_point` | `curve` (a `spline` or a `fitted_spline`), `at` [x, y] (a place on or near the curve) | a point on the spline where it is nearest `at`: a fit point between its neighbours, or a control point by knot insertion that keeps the shape exactly; one undo step `Insert Spline Point in <sketch>`; result `made`: the new point; see [Insert Point on a spline](#insert-point-on-a-spline) |
| `sketch.remove_spline_point` | `curve` (a `spline` or a `fitted_spline`), `point` (one of its fit or control points) | the point leaves the spline, which stays and keeps its id: a fitted spline is fitted again through the rest, a spline by control points loses the point and one interior knot; constraints and dimensions on the point, and on a tangent handle the spline then no longer has, go with it (unlike `sketch.remove`, which deletes the spline with its point); one undo step `Remove Spline Point in <sketch>`, result `removed`; refused in words where too few points would remain, for a point another curve uses, a projected or derived offset's curve, and the point where a spline by control points closes; see [Remove Point on a spline](#remove-point-on-a-spline) |
| `sketch.set_spline_tangent` | `curve` (a `fitted_spline`), `point` (one of its fit points), and one of `tangent` [dx, dy] (its own tangent), `to` [x, y] with `side` (`after`, the default, or `before`: that handle's tip dragged to the place) or `automatic`: true (automatic again) | one undo step `Change Spline Tangent in <sketch>`; the point stays; refused for an equation curve, a projected or derived offset's spline, a point that is no fit point of the curve, a side without a tip, a tangent of no length, an end a `smooth` constraint holds and a handle whose length and direction its dimensions or relations hold (its `drag` is `fixed`); a `turn` handle keeps its length, a `length` one its direction; see [Tangent handles of fit point splines](#tangent-handles-of-fit-point-splines) |
| `sketch.add_constraint` | `constraint`: as in the definition, without `id` (a point of `coincident`, `horizontal_points`, `vertical_points` and `symmetric` may be a line's or an arc's midpoint `c<n>:mid`, see [Midpoints as constraint points](sketch-constraints.md#midpoints-as-constraint-points)); `auto` (default false); `check` (default false); `near` (`[x, y]`, optional, a position only) | adds the constraint; the result's `constraints` has its id; undo step `Add Constraint to Sketch1`. A curve of a kind the constraint does not take is refused in words before the solve. A `coincident` between the end points of two curves merges them into one point (see [Points that become one](#points-that-become-one)): the result has no new constraint, `removed` lists the removed point (and what the merge dropped), and `merged` is `{"kept": "p3", "removed": "p7"}`. A constraint the others already imply is refused ("the new constraint would over-constrain the sketch: …"); one they imply in part replaces the older geometric constraints it makes redundant: `removed` lists them and `implied_removed` is `[{"constraint": "k1", "type": "horizontal"}]` (see [A constraint replacing a redundant one](sketch-constraints.md#a-constraint-replacing-a-redundant-one)). `auto`: added only when safe, nothing else changes, else refused (see [Automatic drawing constraints](sketch-constraints.md#automatic-drawing-constraints)). `check`: nothing changes; the answer `{"check": true}` (with the `merged` and `implied_removed` the command would give) says it would be added, else it is refused as it would be (see [A constraint only checked](sketch-constraints.md#a-constraint-only-checked)). `near`: where the curves were picked, for a `perpendicular` of a line and a spline or a curve a derived offset computes; ignored for any other constraint (see [Perpendicular to a spline at the picked place](#perpendicular-to-a-spline-at-the-picked-place)) |
| `sketch.add_dimension` | `dimension`: as in the definition, without `id`, `value`, `driven`; `value` (a number, a parameter's name or an expression; default: what it measures), `driven` (default false), `text` [x, y] (a position only: where the value is shown), `scale_sketch` (default false: the first driving dimension scales the sketch to itself, see [Scaling a sketch](#scaling-a-sketch)), `tolerance` (see [Tolerances of dimensions](sketch-constraints.md#tolerances-of-dimensions)) | adds the dimension, driving (with a parameter of its own) or driven; the result's `dimensions` has its id; undo step `Add Dimension to Sketch1`. A driving dimension the others already imply is refused ("the new dimension would over-constrain the sketch: … (it can be added as a driven dimension)"); one that conflicts is refused naming what blocks it (see [Sketch conflict messages as whole messages](#sketch-conflict-messages-as-whole-messages)). The point slots of `distance`, `horizontal_distance`, `vertical_distance` and `point_line_distance` take a line's or an arc's midpoint `c<n>:mid` (see [Sketch dimensions from midpoints](#sketch-dimensions-from-midpoints)) |
| `sketch.set_dimension` | `dimension` (`k3`), `value`, `tolerance` (one of the two at least; `tolerance` `null`: none, left out: kept) | a `tolerance` alone leaves the value, the parameter and a driven dimension as they are (undo step `Change Tolerance in Sketch1`), and an offset's distance label takes none; a number or an expression changes the dimension's own parameter; a parameter name makes the dimension use that parameter; `name = expression` renames its parameter and sets it (see [Values](core.md#values)); a value that uses the dimension's own parameter keeps that parameter as a user parameter, and its bare name only moves it there (result `user_parameters`; see [Values](core.md#values)); a driven dimension becomes driving (its reference parameter becomes its parameter, under the same name); a radius or diameter's `switched` mark is cleared (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)); an offset's distance label sets that offset's distance (see [One sketch dimension label per offset distance](#one-sketch-dimension-label-per-offset-distance)); a value the others already fix is refused ("the new value would over-constrain the sketch: …"); undo step `Change Dimension in Sketch1` |
| `sketch.set_driven` | `dimension`, `driven` (default true) | driven: it only measures, and its own parameter becomes its reference parameter under the same name; driving again: it takes the value it measures, and a driving dimension that would over-constrain the sketch is refused in words and stays driven; asking for the state it has changes nothing; undo step `Make Driven in Sketch1` (with `driven` true) or `Make Driving in Sketch1` (see [Make Driven and Make Driving](#make-driven-and-make-driving)) |
| `sketch.set_signed` | `dimension` (a `horizontal_distance` or `vertical_distance`), `signed` (default true) | kept for older scripts: every horizontal and vertical distance keeps its stored direction, so the dimension, its value and its point stay as they are; another dimension type is refused (see [Signed point dimensions](sketch-constraints.md#signed-point-dimensions)) |
| `sketch.set_diameter` | `dimension` (a `radius` or `diameter`), `diameter` (default true; false: a radius) | in place: the dimension keeps its id, curve, `text` and whether it drives, the sketch keeps its size; what uses its parameter keeps its value; any other kind of dimension is refused ("the dimension is not a radius or a diameter"); switching to what it is changes nothing; undo step `Make Diameter in Sketch1` / `Make Radius in Sketch1` (see [Radius and diameter switched in place](sketch-constraints.md#radius-and-diameter-switched-in-place)) |
| `sketch.set_dimension_text` | `dimension` (`k3`), `text` [x, y] (a position only) | where the value is shown; undo step `Move Dimension in Sketch1`. A placed value moves with its geometry in drags and moves (see [Placed values follow translated geometry](sketch-constraints.md#placed-values-follow-translated-geometry)) |
| `sketch.set_active` | `items` (constraints and dimensions, `k3`), `active` (default true), `reason` (optional, with `active` false: stored as `inactive_reason`) | inactive ones are kept but left out of the solve; activating is refused, the sketch left as it was, when the sketch then does not solve ("the activated constraints can't hold with other constraints of the sketch (in conflict: 1)") or an activated one is implied by the others; an equal spacing and its spacing dimension go together (activating the dimension activates its equal spacing; deactivating the dimension alone leaves the equal spacing); `made` lists the items whose state changed; undo step `Activate in Sketch1` / `Deactivate in Sketch1` (see [Inactive constraints and dimensions](sketch-constraints.md#inactive-constraints-and-dimensions)) |
| `sketch.remove` | `items`: `p3`, `c4`, `t5`, `k6` | a point takes the curves that use it, a curve its points no other curve uses, except a point a projection made for itself ([A projection's own point stays](#a-projections-own-point-stays)); constraints and dimensions on removed entities go too; a curve or point a derived offset computes (a spline or ellipse chain's) is refused alone (`… follows offset k6; select all of the offset's curves to delete them together, or use Convert to Unlinked Sketch Geometry`), its source goes with the offset; all of a derived offset's curves (its results and round corners) picked, with or without their points, go with its record, so that nothing makes them again ([Deleting a derived offset's whole result](#deleting-a-derived-offsets-whole-result)); an offset (`k8`) removed leaves its curves as plain sketch geometry, not tied to its source (see `offsets` in [the sketch definition](#sketch)); a pattern (`k5`) removed leaves its originals and copies where they are as plain sketch geometry (Free Pattern), and a pattern's copy removed leaves its instance out of the pattern (`skipped`, see `patterns` in [the sketch definition](#sketch)); a projected point that a curve of the sketch's own uses (its end, its centre or another of its points) stays as an ordinary point of that curve, only its projection goes ([Deleting a projected point a curve uses](sketch-projections.md#deleting-a-projected-point-a-curve-uses)) |
| `sketch.set_construction` | `curves`, `construction` (default true) | makes the curves construction curves (not in profiles) or ordinary ones |
| `sketch.set_centerline` | `lines`, `centerline` (default true) | makes the lines centre lines or not |
| `sketch.set_fixed` | `entities` (points and curves), `fixed` (default true) | fixes them where they are, or frees them |
| `sketch.trim` | `curve`, `at` [x, y] (a position only) | removes the piece around `at` between its cuts: where other curves cross it and at every lone point and other curve's end lying on it (not another curve's centre, an ellipse's major point, a conic's shoulder or a spline's inner point; within a millionth of the sketch's size, the diagonal of its curves' bounds taken as at least 1 mm; never its own ends, centre or fit points, and no cut at an open curve's own end), the piece the application's Trim and Break preview; a curve with no cut, a closed one with fewer than two, is deleted; a cut at a point lying on the curve ends there in that point, whose point-on-curve constraint on the curve goes; a cut end on an existing point becomes that point, so that both curves of a crossing trimmed there share one end; a projected or computed point holds it with a point-to-point `coincident` instead, and elsewhere (a T) the end is a new point on the crossing curve ([Points that become one](#points-that-become-one)); a joined end that meets a curve there tangentially gets a `tangent` to it, and a `tangent` that held the cut-off end to a curve the trimmed curve then misses goes; a curve trimmed in the middle falls into two, a line's pieces `collinear` and an arc's or an elliptical arc's `equal`, so that they stay on one line or curve; of a closed spline the rest becomes a spline by control points; the solve starts from the sketch as shown; a `symmetric` of the whole curve (Mirror's) keeps holding the curve as it was; refusals and the curves first freed: see [Trim, Extend and Break](#trim-extend-and-break) |
| `sketch.extend` | `curve`, `at` [x, y] (a position only) | extends the end nearest `at` (a line or an arc) to the next curve; an arc extended all the way round becomes a circle; reaching an existing point joins it (a shared end; a projected or computed point holds the end with a point-to-point `coincident` instead), elsewhere the end lies on the curve; result `joined`: the point reached, when it joined one ([Points that become one](#points-that-become-one)); the solve starts from the sketch as shown, and a `symmetric` of the whole curve keeps holding the curve as it was ([Trim, Extend and Break](#trim-extend-and-break)) |
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays; the picks are positions only), `result` (an integer, which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result: the editing commands' fields, `joined` (the shared point), `results` (how many there were), `result` (the one taken); one undo step `Extend to Meet in <sketch>`; see [Extend to Meet in a sketch](#extend-to-meet-in-a-sketch) |
| `sketch.break` | `curve`, `at` [x, y] (with `mode` `point` also an existing point id), `mode` (`crossings`, the default, or `point`) | splits a curve into pieces that all stay, sharing one point at each split: `crossings` (Break) at the cuts that bound the piece around `at`, on one side or both, found as `sketch.trim` finds them; `point` (Split at Point) at the curve point nearest `at`, or at the existing point `at` names, which becomes the pieces' shared end; constraints and dimensions of the curve go to the piece they belong to; result: `made` (the pieces in order along the curve, the curve first), `notes`; one undo step `Break` (`Split at Point` for `point`), and a work step `break` (`split`); the pieces, the hand-over and the refusals: see [Break and Split at Point](#break-and-split-at-point) |
| `sketch.fillet` | `a`, `b` (lines, circular arcs, elliptical arcs or conics, ending together when either is curved), or `curves` and/or `points` (corners) for several corners; `radius` (value) | a tangent arc with a radius dimension; the old corner stays as a point on both curves, a length dimension of either line becomes a distance to it, and its Midpoint, midpoint references and Equal length move to the line's full side between the kept corners; a conic or an elliptical arc is trimmed to its exact piece with Coincident and Tangent at the join; several corners: one arc each, one radius dimension and the others Equal to the first; one undo step `Fillet in <sketch>`; see [Sketch Fillet](#sketch-fillet) |
| `sketch.chamfer` | `a`, `b` (lines), or `curves` and/or `points` (corners of lines) for several corners; `distance`, and `distance2` or `angle` (values); `flip` (with `curves` or `points`: corners, each by its two lines, whose lines swap) | a line across each corner and its distance (and distance or angle) dimensions from the kept corner, the corners after the first dimensioned by expressions of the first one's parameters; a trimmed line's Midpoint, midpoint references and Equal length move to its full side between the kept corners; result `made` (the chamfer lines), `parameters`; one undo step `Chamfer in <sketch>`; see [Sketch Chamfer](#sketch-chamfer) |
| `sketch.drag` | `entity`: a point with `to` [x, y], or a curve with `by` [dx, dy], `radius` (a circle's or an arc's target radius, mm), or `from` [x, y] (the grabbed point of it) and `to`; or `entities` (points and curves) with `by` only, not together with `entity` (an empty list is refused) | pulls as far as the constraints allow; a derived offset's curve or point pulls its source chain by as much; `entities` drags a selection together in one solve (see [Dragging a selection](#dragging-a-selection)); an ellipse's rim by `from` and `to` changes the radii its held points leave free (see [Dragging an ellipse's rim](#dragging-an-ellipses-rim)); one undo step `Drag in Sketch1` |
| `sketch.move` | `entities` and/or `texts` (texts and QR codes moved or copied with them; either list may be empty, not both; see [Moving and copying texts](#moving-and-copying-texts)), and one of: `by` [dx, dy], `from` and `to` (point inputs: Point to Point, by `to` − `from`, both read before the move), `rotate` {`center` (point input; left out: the entities' middle), `angle` (radians)}; `copy` (default false); `hold` (constraints added after the move where it was dropped, a moved entity standing for its copy; see [Holding moved geometry where it was dropped](#holding-moved-geometry-where-it-was-dropped)); a move is read once: a coordinate written as an expression in `by`, `from`, `to` or `rotate`'s `center` is refused in words | a move keeps the constraints (the points are dragged); a copy copies the constraints among the entities, not the dimensions, and a turned copy leaves out the horizontal and vertical ones; a derived offset's curves move their source chain, their copies are ordinary curves; `made` lists the copies, then the copied texts; a rotation turns what holds the moved geometry to the axes, see [Rotating sketch geometry](#rotating-sketch-geometry) and [Moving and copying sketch geometry](#moving-and-copying-sketch-geometry) |
| `sketch.mirror` | `entities`, `axis` (a line `c4`, or the sketch's own axis `"x"` or `"y"`, made in the same undo step when the sketch has none, see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities)) | copies tied to their originals by symmetric constraints, each point of the copies held once (see [Mirror holds each point once](#mirror-holds-each-point-once)); an ellipse copy also keeps an equal minor radius, a conic copy its original's Rho; points on the axis are not copied and are held on it; the axis line among `entities` is left out (refused only when nothing else is left), and a point whose curve is mirrored too (a circle's centre picked with the circle) gets no symmetry of its own |
| `sketch.circular_pattern` | `entities`, `center` (point input; a new point is fixed, or, with a coordinate written as an expression, held by signed dimensions from the origin in both coordinates so that it follows the parameters), `count` (originals included), `angle` (value, default a full turn; negative: clockwise), `symmetric` (bool, default false: the originals are the middle instance of an odd `count`, the others turned to both sides, over `angle` in all), `radial_count` (default 1: rows outward along each turned direction, the first row included) and `radial_spacing` (value, positive, needed for more than one row: the distance between rows along the line from `center` through the middle of the originals' points) | a `patterns` record (see [Sketch patterns](#sketch-patterns)); 2 to 1000 instances in all (`count` times `radial_count`); radial rows need the originals' middle away from the centre; result `constraints` [the pattern's id] |
| `sketch.rectangular_pattern` | `entities`, `direction` (default [1, 0]), `direction2` (the second direction, at any angle to the first but not parallel; left out: a quarter turn counter-clockwise from the first), `count` [n1, n2], `spacing` [s1, s2] (values, signed: a negative spacing goes against its direction; not zero), `symmetric` ([bool, bool], default none: per direction the originals are the middle instance, an odd count, and the copies lie on both sides), `guide` and `size_increment` (see [Guided copies and size increments of sketch rectangular patterns](#guided-copies-and-size-increments-of-sketch-rectangular-patterns)), `distance_type` ([t1, t2], each `"spacing"` (default), `"extent"` or `"fit"`) and `gap` ([g1, g2], Fit to Extent's Minimum Gaps) (see [Sketch Rectangular Pattern's Distance Type](#sketch-rectangular-patterns-distance-type)) | a `patterns` record; 2 to 1000 instances in all; result `constraints` [the pattern's id] |
| `sketch.edit_pattern` | `pattern` (`k5`), and any of `count` (n, or [n1, n2]), `angle`, `spacing`, `direction`, `direction2` (`null`: back to a quarter turn from the first; left out: kept), `center` (as `sketch.circular_pattern`'s), `entities` (the originals), `symmetric` (a circular pattern's bool, a rectangular one's [b1, b2]), `radial_count` and `radial_spacing` (a circular pattern's; a spacing stays stored when the rows go back to one), `guide` and `size_increment` (a rectangular pattern's, `null` takes one away, left out: kept; a circular pattern refuses them), `distance_type` and `gap` (a rectangular pattern's; left out: as stored) | the copies follow (the stored record and what a new count keeps: [sketch](#sketch), `patterns`); see [Sketch patterns](#sketch-patterns) |
| `sketch.paste` | `fragment` (a `sketch_fragment` answer's `fragment`), `at` [x, y] (where its base point goes; where it was when left out) | adds the copied geometry with new ids, `made` in the fragment's order; result also `kept`, `left_out`, `values` and `warnings` (dimensions that took their values, constraints dropped); one undo step `Paste into Sketch2`; refuses a 3D sketch's copy, a newer `version`, curves using points the fragment lacks, an empty fragment, a place that is not finite; see [Copy and paste of sketch geometry](#copy-and-paste-of-sketch-geometry) |
| `paste_sketch` | `sketch` (the planar sketch's uid) | a copy of the sketch as a sketch feature of its own at the timeline marker, with parameters of its own; result `uid`, `name` (the next free `Sketch<n>`), `parameters` (the names made for the copy), `status` (as the `feature` query's), `warnings` (when any), and as every command's answer `error` (null, or the failure, with `failed_features`); undo step `Paste Sketch3` (the copy's name); see [Paste a sketch as a new sketch](#paste-a-sketch-as-a-new-sketch) |
| `sketch.offset` | `curves` (a chain of joined curves, or one closed curve), `distance` (value, not zero; its sign picks the side), `corners` (`"sharp"`, default, or `"round"`), `direction` (`"one_side"`, default, `"two_sides"` or `"symmetric"`), `distance2` (with `two_sides` only, and required there: the other side's distance, above zero), `keep_construction` (default `false`), `constrained` (default `true`), `construction` (default `false`) | offsets the chain to the right of its direction (a closed curve: a positive distance is out), held to the source by constraints on one parameter for the distance, as an `offsets` record of the sketch (derived, computed after every solve, when the chain has an ellipse, an elliptical arc or a spline); result `made` (the curves, the first side's then the second's), `constraints` [the offset's id; both sides' with `direction`], `warnings` and `notes`; a curve the same as another counts once; curves that vanish at the distance are left out and their neighbours trimmed to meet, named in the record's `dropped` and the result's `notes`; lines on one line across them are one result (`merged`), and a closed chain may fall into several outlines in one record (`outlines`); curves that are no chain are refused with the reason and its places; `constrained: false` makes the same curves as plain sketch geometry, `construction: true` makes them construction curves; `sketch.trim`, `sketch.extend`, `sketch.fillet`, `sketch.chamfer` or `sketch.convert_projected` on one of its curves, or `sketch.remove` of the offset, frees its curves from the source as plain sketch geometry; one undo step; see [Sketch offsets](#sketch-offsets) |
| `sketch.edit_offset` | `offset` (`k8`), `distance` (value; a negative number is refused: flip the side instead), `flip`, `corners` (`"sharp"` or `"round"`; left out, as they are), `direction` (`"one_side"`, `"two_sides"` or `"symmetric"`; left out, as it is), `distance2` (the other side's distance, Two Sides) | the distance changes, `flip` moves the offset to the other side, other `corners` make it again with them; of an offset with a pair, both sides; `direction` turns an offset to one side into a pair and a pair into an offset to one side; the curves keep their ids; when curves vanish or come back at the new distance the offset is made again, kept curves keeping their ids and a curve that comes back getting a new one; result `made` (the picked side's curves, then the other side's); one undo step; see [Sketch offsets to both sides](#sketch-offsets-to-both-sides) and [Edit Offset between One Side and a pair](#edit-offset-between-one-side-and-a-pair) |
| `sketch.blend_curve` | `curve1`, `at1`; `curve2`, `at2` (each a curve of the sketch, `"c3"`, with `at` [x, y] in sketch coordinates; or a model edge, named `{"body", "edge"}` or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}`, with `at` [x, y, z] where it was picked, in its component's coordinates; the end of each curve nearest its pick is joined; `curve2` may be `curve1`, its two ends then joined across the gap), `continuity` (`tangent`, the default, or `curvature`), `occurrence1` / `occurrence2` (another component's edge: the occurrence path that shows it), `linked` (default true: a model edge's projection follows the edge; false: a fixed copy whose source is remembered) | Blend Curve: a spline from one curve end to the other, its ends the curves' end points, held by a `tangent` (degree 3) or `smooth` (degree 5) constraint at each end; a model edge is projected into the sketch first, as `sketch.project` makes it; refused for closed curves, a curve a derived offset computes, one end picked twice and ends that already meet; the editing commands' fields, `made` (the spline) and `constraints`; undo step `Blend Curve in <sketch>`; see [Blend Curve in a sketch](#blend-curve-in-a-sketch) |
| `sketch.convert_to_curve` | `curves` (two or more joined pieces, any order), `tolerance` (mm, default 5 % of the median nonzero piece length), `keep_originals` (default false), `linked` (default false; needs `keep_originals`), `max_control_points` (a whole number 4–60), `keep_corners` (default false), `corner_angle` (degrees 0–180, default 30), `endpoint_conditions` (`[{"point", "condition": "position" or "tangent"}]`) | Convert to Curve: one open path or simple closed loop of lines, arcs, elliptical arcs, open splines and conics replaced by (or, with Keep Originals, drawn beside) smooth cubic splines within the tolerance; refused with nothing changed when the path forks or does not join, a piece is kept or computed by something else, or the fit misses the tolerance; the editing commands' fields, `made`, `replaced`, `removed_points`, `dropped`, `moved`, `closed`, `tolerance`, `deviation`, `control_points`, `kept_originals`, `end_conditions`, `stretches` and `fit` (the linked record, else null); undo step `Convert to Curve in <sketch>`; see [Convert to Curve](#convert-to-curve) |
| `sketch.edit_convert_to_curve` | `fit` (`k<n>`, a linked conversion's record), and any of `tolerance` (mm or `"auto"`), `max_control_points` (4–60 or `"auto"`), `keep_corners`, `corner_angle` (degrees 0–180, or null: 30), `start`, `end` (`"position"` or `"tangent"`) | Edit Convert to Curve: the record takes the settings given (the others as stored) and its splines are fitted again, keeping their ids; an out-of-date record becomes current; refused with nothing changed as [Linked and edited Convert to Curve](#linked-and-edited-convert-to-curve) says; result `fit`, `made`, `splines`, `tolerance`, `deviation`, `control_points`, `settings`; undo step `Edit Convert to Curve in <sketch>` |
| `sketch.convert_projected` | `entities`: curves and points; `profiles` (optional, region keys of the sketch: the projected curves of their boundaries, and the face's edges that bound them projected first; see [The face's outline in a sketch on a face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)) | Convert to Unlinked Sketch Geometry: the projected ones become ordinary free sketch geometry; a curve an offset made frees all of that offset's curves from its source; a spline that follows its original pieces drops its record; an [airfoil](#airfoils-in-a-sketch) drops its values; as other edits, and `converted` (the entities converted, an offset's curves and a record's splines too), `kept` (their points that stay projected), `offsets` (the offsets freed, when any; a note says `the offset is no longer linked to its source`), `curve_fits` (the records dropped), `airfoils` (the airfoils made ordinary) and `warnings`; undo step `Convert to Unlinked Sketch Geometry in Sketch1`; see [Convert to Unlinked Sketch Geometry](#convert-to-unlinked-sketch-geometry) |
| `sketch.project` | `source`: an edge, a face (its outline seen along the sketch's normal: its boundary edges without the seams off the outline, and its silhouettes; see [Projecting a curved face](sketch-projections.md#projecting-a-curved-face)) or a vertex of the bodies before the sketch (left out for a whole `body`: its outline seen along the sketch's normal, see [Projecting a whole body](sketch-projections.md#projecting-a-whole-body), or its section), or a curve or point of an earlier sketch, `{"sketch": "F1", "curve": "c4"}` / `{"point": "p3"}`, or `{"sketch": "F1"}` for all its curves (see [Projecting another sketch](sketch-projections.md#projecting-another-sketch)), or a curve feature's curve `{"feature": "F5"}`, or an open edge of a surface body `{"body", "free_edges": {"opening", "at"}}` (see [Project and Blend Curve take open edges of surface bodies](sketch-projections.md#projecting-an-open-edge-of-a-surface-body)), or a construction plane, axis or point or an origin datum, `{"datum": "F5"}` / `{"datum": "z"}` (a guide line or a point, see [Construction planes, axes and points as sketch references](construction-measure.md#construction-planes-axes-and-points-as-sketch-references)); `body` (optional; none for a sketch's geometry or a datum); `linked` (default false); `occurrence` and `context` (optional: geometry of another component, see [Geometry of other components](sketch-projections.md#geometry-of-other-components)); `section` (default false: a face's or a body's section curves, or the crossing points of an edge or of another sketch's curves, instead; see [Section curves in sketches](sketch-projections.md#section-curves-in-sketches)); `construction` (default false: the new curves are construction geometry, see [Projected curves as construction geometry](sketch-projections.md#projected-curves-as-construction-geometry)); `keep_source` (default false: without `linked`, the source is remembered so that the projection can be linked later; not for a section; see [Projection Link of projected geometry](sketch-projections.md#projection-link-and-reused-geometry)); `unlink_if_moved` (default false: with `linked`, geometry that a later feature moves relative to the sketch's component is projected where a sketch edit shows it, without the link, instead of refused; see [Geometry a later feature moves](sketch-projections.md#geometry-a-later-feature-moves)); `assembly_link` (default false: while the design is edited in place, a pick of the assembly around it stays linked to the assembly's file; implies `linked`; see [Assembly projections and Freeze Projection](sketch-projections.md#assembly-projections-and-freeze-projection)); `position` (a saved assembly Position, by name or id: another component's geometry picked with `occurrence` is seen where that Position puts it; implies `linked`; see [Positions of an assembly](assemblies.md#positions-of-an-assembly)) | fixed reference entities, a curve or point the same as another of the source once; a planar B-spline seen edge on is the line between its extreme points, as a conic is; a linked projection follows its source when the model changes, each entity the fresh curve of its kind most like it (`by_geometry` in its record); a projection without `by_geometry` (imports, files written before it was kept) follows only a source whose curves come back of the same kinds, in the same order and joined the same way, or the same curves listed in another order or from another start, only moved or resized (each pairs with one of its kind, none is left over and nothing tears), and otherwise keeps its geometry and warns; one that cannot follow is repaired by [Project Again](sketch-projections.md#project-again); joined to the projected geometry already in the sketch, see [Projected outlines and their offsets](sketch-projections.md#projected-outlines-and-their-offsets) |
| `sketch.project_again` | `projection` (optional: its index in the sketch's `projections`, an entity of it such as `"c4"`, or its source's name; all the sketch's linked projections that do not follow when left out), `successor` (optional: for one whose source edge is gone, one of its `candidates`, the edge on its curve that took its place, which becomes its source; the projection with that candidate when `projection` is left out) | as other edits, and `again` (one per projection: `{"source", "carried": [{"from", "to"}], "kept": [{"entity", "held_by"}], "left": [constraints and dimensions]}`: the old entities and the new ones that took their place, the old ones kept as construction references with the constraints, dimensions, patterns, offsets, texts and curves that hold them, and the constraints and dimensions that stay on them) and `warnings` (what was kept and why, curves the same as another projection's, regions later features use that change their names); undo step `Project Again in Sketch1`; refused for a projection that follows its source and for one whose source is gone (one with `candidates` asks for a `successor`); see [Project Again](sketch-projections.md#project-again) |
| `sketch.clean_up_projections` | `merge` (default true: also lines on or overlapping a collinear one) | as other edits, and `cleaned` (`[{"curve", "kept", "how", "link"}]`; `how`: `same`, `on` or `joined`; `link`: the source the removed curve followed when the kept one does not) and `warnings` (what it removed, links lost, regions later features use that change their names); undo step `Clean Up Projections in Sketch1`; see [Clean Up Projections](sketch-projections.md#clean-up-projections) |
| `sketch.clean_up_stale_projections` | none | as other edits, and `stale` (`{"removed": [curves], "trimmed": [lines], "unlinked": [sources], "kept": [{"curve", "why"}], "preview": {"removed": [{"curve", "type", "geometry"}], "cut": [{"line", "start", "end"}]}}`; `why`: `region`, `user_curve`, `constrained` or `used`; `preview`: the removed curves as they were, geometry as the `sketch` query gives it, and the pieces trimmed off lines, from the old end to the new one, for a preview to draw) and `warnings` (the same in words, and regions later features use that change their names); undo step `Clean Up Stale Projections in Sketch1`; see [Clean Up Stale Projections](sketch-projections.md#clean-up-stale-projections) |
| `sketch.insert_block` | `block` (a name or a number), `at` ([x, y] or a point, default the origin), `angle` (radians, default 0) | Insert Block: an instance, its base point at `at`; refused into the block being edited or a block that holds it; the editing commands' fields, `block`, `name`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `sketch.explode_block` | `instance` (`k9`) | Explode Block: the instance becomes plain sketch geometry with its block's constraints and dimensions; see [Sketch blocks](#sketch-blocks) |
| `add_sketch_block` | `sketch`, `items` (points and curves), `name` (default `Block<n>`), `base` [x, y] (default the first item's first point), `angle` (radians, default 0) | Create Block: the selection becomes block `name` and an instance of it in place, keeping its ids and the sketch's constraints that place it (dropped when the sketch would not solve with them); undo step `Create Block Slot`; result as a sketch edit, with `block`, `name`, `sketch`, `instance`; see [Sketch blocks](#sketch-blocks) |
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |
| `rename_sketch_block` | `block` (a name or a number), `name` | a name another block has is refused |
| `sketch.axis` | `axis`: `"x"`, `"y"` or `"origin"` (anything else is refused: `unknown axis “z” (x, y or origin)`) | the entity that stands for the sketch's own axis or origin, made on demand: `entity` (its id) and `new`; one that is there is returned with `"new": false` and nothing changes (no undo step); a new one is one undo step `Axis in Sketch1` and the result also has the editing commands' fields (`entities`, `status`, …); see [Sketch axes and origin as entities](#sketch-axes-and-origin-as-entities) |
| `sketch.import_dxf` | `path` (.dxf), `unit` (of a drawing that names none: `mm` default, `cm`, `m`, `in`, `ft`), `at` (the sketch point the drawing's origin goes to, default [0, 0]), `layers` (only the entities on these layers; all when left out; a layer with nothing on it is refused) | as other edits, and `curves`, `points` (shared points made), `text_count`, `warnings`, `region_count` (the profiles the sketch has after the import); one work step `import_dxf`; undo step `Insert DXF into Sketch1`; see [DXF](import-export.md#dxf-into-sketches) |
| `sketch.import_svg` | `path` (.svg), `scale`, `at`, `angle`, `flip_x`, `flip_y`, `stroke_outline` | one work step `import_svg`; see [SVG](import-export.md#svg-into-sketches) |

### Sketch commands > Convert to Unlinked Sketch Geometry

`profiles` converts the projected curves of the boundaries of those
regions, projecting first the face's edges that bound them ([The face's
outline in a sketch on a
face](sketch-projections.md#the-faces-outline-in-a-sketch-on-a-face)),
of a face seen in a saved Position where that Position has it.

### Profiles > Profile selections

The `profiles` of extrude, revolve, sweep and helix select an area of
their sketch, the same in a preview and in the feature:

- A selectable area is one profile region: a face of the planar
  arrangement of the sketch's curves with its holes, as the application
  shows and highlights it. Nested and overlapping shapes are separate
  regions: squares A, B and C, each inside the one before, make the ring
  between A and B (B its hole), the ring between B and C and the square C;
  two overlapping shapes make each one's own part and their overlap.

- A sketch whose plane is a planar body face also uses that face's named
  boundary edges in the arrangement. They are transient profile geometry,
  not sketch entities or projections. A line across the face splits it; an
  octagon inside a circular face adds the region between them.
  Construction curves do not split profiles, face holes stay holes, and
  closed sketch regions outside the face remain selectable.
  - Such regions carry `"face_bounded": true` in `profiles` and the
    `sketch` query's `regions`. Their keys use `b{<edge>}` for a boundary
    curve, for example `r{b{E{F2:end(r{c2})|F2:side(c2)}}}`.
  - A one-sided open edge constructed from a sketch profile uses
    `b{O{<source profile face>|<source segment>}}` instead, for example
    `b{O{F2:patch(r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]})|c1[c4,c2]}}`.
    This names the actual source profile segment in its creating face's
    namespace; a profile Patch accepts regions of one sketch only. It is
    not an edge index, a coordinate-derived identity or a fictitious pair
    of adjacent faces. Ordinary face and edge selections keep their names;
    `O{...}` is a profile-boundary reference only.
  - Intersection ends use the same curve names; face edges in a hole also
    participate in the region's key. These are ordinary profile references
    accepted by Extrude, Revolve and the other profile consumers, including
    previews and joins or cuts.
  - Boundaries follow the supporting body on recompute. Redefining the
    sketch onto another plane, or offsetting it off its face, removes them;
    a feature using one then reports `has no profile`, rather than falling
    back to a remaining region sharing only a sketch curve. Source-profile
    boundary provenance follows explicit operation history and survives
    stored results and save/reopen.
  - A boundary without a usable named edge or unambiguous source-profile
    provenance retains the sketch's own regions and reports a warning that
    face-bounded profiles are unavailable. History that merges distinct
    provenance references or splits one into ambiguous boundary pieces is
    diagnosed rather than numbered by geometry.
  - A reference whose key has no boundary curve and is not one of these
    regions (a region of the sketch's own curves that the face's edges cut:
    a design saved without face-bounded regions, or a face that changed
    under the sketch) means the region the sketch's curves bound by
    themselves: it is found exactly, without a warning, not as the
    face-bounded piece most like it.

- The face's edges and the outline a sketch got when it was made
  (`sketch.create` with `project_face`, a projection with `"automatic":
  true`) are **automatic boundaries**: geometry the user neither drew nor
  chose, which does not split what the user drew. The sketch's other
  profile curves (drawn curves, texts, projections the user made) are its
  **own curves**, and an **own area** is a region of the own curves alone,
  with its holes.
  - An own area is one profile region whatever automatic boundaries cross
    it, keyed as without them: a circle across the face's edge is one disc
    (`r{c5}`), a rectangle reaching past the face is one region with its
    holes, and a hole of the face inside it makes no hole in it.
  - Outside every own area the automatic boundaries bound regions as above:
    the face's leftover around the shapes, a region closed by drawn lines
    and the face's edge, the face alone. A line across the face splits it
    (a line closes no area), and so does an edge the user projected: a
    projection the user made is a choice. A 3D sketch on a face follows the
    same rule. There is no preference for it: the regions are part of the
    design.
  - A key with an automatic boundary inside an own area (a piece of the own
    area that the boundary cuts, as some saved designs store) means that
    piece, found exactly and without a warning, so that those designs keep
    their bodies; new picks take the own area.
  - A face outline without the `automatic` mark counts as the user's: one
    projected by hand, and the outline of a design saved without the mark
    (it cannot be told from a Project of the face as the sketch's first
    step). Curves of the automatic outline the user chose with
    `sketch.set_profile_boundary` (the projection's `boundaries`) are own
    curves too ([Profile Boundary](#profile-boundary)).

- The selected area is the odd/even (XOR) composition of the selected
  regions: covered by an odd number of them, it is extruded. Regions of one
  sketch never overlap, so that is each selected region once: the outer
  ring alone is A minus B (its hole stays a hole, it is neither filled nor
  taken away twice), the outer ring and C are A minus B plus C (A xor B
  xor C), all three regions are A; the two own parts of overlapping shapes
  leave their overlap out (their xor). The order of the list does not
  matter for the area.

- The list is a set: a reference listed twice is read once (a definition
  keeps it once), and references that find the same region (a key that
  changed with the sketch and the current key) use it once. Neither is an
  error; an empty list is (`no profiles selected`).

- Toggling is the application's: a click on a selected region takes its
  entry out (every entry that finds that region; a click on one piece of a
  region a sketch edit split takes out that piece, the reference's other
  pieces staying listed under their own keys), a click on another one adds
  it ([app/COMMANDS.md](../../../../app/COMMANDS.md), "Selection inputs").
  The application tells by the `profile` query whether a click is on a
  selected region, whatever key the selection keeps for it:

| Query | Fields | Answer |
|---|---|---|
| `profile` | `sketch`, `region` (a region key of it) | the region a profile reference means in the current state of the sketch: `sketch`, `region` (its current key: the same key, or the main region found when the sketch changed, [Profile references after a sketch change](#profile-references-after-a-sketch-change)), `regions` (the current keys of every region it means, the main one first: more than one when a change split it; a whole text's letters, [A whole sketch text as one profile](#a-whole-sketch-text-as-one-profile)), `exact` (the key is the region's own); null when no region shares a curve with it. `profile_shape` (the bridge) draws all of them |

### Profiles > A whole sketch text as one profile

- The `profiles` query marks the letters it means as `consumed`. With
  `"texts": true` it says of each region which texts' letters it is
  (`text_ink`, the regions `r{t5}` means) and in which texts' letters it is
  an opening (`text_openings`: inside the text's contours, not ink, and
  bounded outside by a curve of the text, so that a shape drawn inside an
  `O` is none; `SketchOutput::text_parts`). The panels take a list that
  holds every ink region of a text as `r{t5}`
  (`app/command-notes/whole-text-picks.md`); the model keeps a list as it
  is given.

Tests: `core/model-tests/sketch-text/src/whole_text_profile_4339_tests.rs`
(an Extrude and an Emboss of `r{t}` with the text parameter `Label` set to
`'IO'`, `'IOX'`, `'lO'` and `'B'`, by `set_parameter` and by
`apply_configuration`, every letter with its counters open and no warning;
the other features of whole profiles against the letters listed one by one;
the `profiles` query's `text_ink` and `text_openings`;
a letter and a counter picked alone; an empty text told in words; the
design file read again; Explode Text), with the real kernel and the
letters' exact areas `cli.whole_text_profiles` (Extrude, Emboss, a Sheet
Cut, a joined Face and a Perforate) and `cli.whole_text_profiles_reopened`;
Living Hinge (`living_hinge_tests.rs`), Support Regions
(`support_regions_4406_tests.rs`) and the terrain boundary
(`survey_point_cloud_tests.rs`) each follow a text to more letters with
their openings left out; the key's form in
`core/model-base/src/topo.rs` and the explode rewrite in
`sketch_explode_text.rs`.

### Profiles > The outline set

- Regions bounded in part by the supporting face's edges (the face's
  leftover region around the drawn shapes) are not part of it, and their
  holes do not count in the depth: a circle drawn on a face is in the set.
  Where the automatic outline lies on the face's edge, the leftover region
  is bounded by that outline, which is the same leftover: while the
  sketch's own curves bound an area, a region bounded in part by the
  face's edges or by that outline is not part of the set and its holes do
  not count, so a circle drawn inside the face is the set, not a hole of
  the face less the disc. When the own curves bound no area (the outline
  alone, lines drawn from edge to edge), the regions that outline bounds
  are the set, as any closed curve's. Such a leftover row of the
  `profiles` query has no `outline`, as a face-bounded one.

The `sketch` query gives `outline_set` (region keys) and `curves_cross`;
each row of the `profiles` query gives `outline` (true or false) for a
region the sketch's own curves bound in a sketch without crossing curves,
and `curves_cross: true` for every region of a sketch with them. A row with
`"outline": false` is what Show profiles draws without fill.

### Profiles > Autoselect profile groups

This query neither changes selection nor creates features. The application
toggles each candidate against the actual current selection, preserving
unrelated items; hover only previews. Query again after edits, undo/redo
and timeline changes. Keys are current exact identities, not cached or
best-matched references; `profiles` lists the current identities of all
evaluated sketches when pruning stale application selection.

### Profiles > Curve portions and profiles across sketches

**Profiles of curves.** `extrude`, `revolve` and `sweep` take
`profile_curves` instead of `profiles`: entries of sketch curves, one per
sketch, of planar sketches or 3D sketches (their curves in the sketch
plane), each with `chain` and `portions` as above:

```json
{"type": "extrude", "profile_curves": [
   {"sketch": "F2", "curves": ["c4", "c5"]},
   {"sketch": "F3", "curves": ["c4", "c5"]}],
 "extent": {"type": "distance", "distance": 5}, "operation": "new_body"}
```

- The curves are cut at their joins and joined end to end. A solid feature
  takes the areas their closed loops bound in the plane of the first
  entry's sketch (for a 3D sketch's curves that leave its sketch plane but
  all lie in one other plane, that plane: see "A 3D sketch's loop in a
  plane of its own" in [sketch-3d.md](sketch-3d.md)), as that sketch's
  profile regions: each loop inside an even number of others bounds a
  region, the loops directly inside it its holes; every option of a
  profile (extents, tapers, thin walls along the profile, operations,
  patterns) is as for regions.

- Refused at evaluation in words: `the profile's curves do not close: a
  curve ends with no curve going on`, `the profile's curves do not lie in
  one plane`, `the profile's curves do not make loops: more than two of
  them meet at one point` (agents read the sketch, the curve and the
  point).

- The side faces are named by their segments as a sketch's are, the first
  entry's curves `c<n>`, another sketch's `s<sketch>.c<n>`
  (`F6:side(s3.c4[c5,s3.c5])`, `CurveId::SketchCurve` in
  `core/model-base/src/topo.rs`; a copied feature's names follow the copied
  sketch).

- A surface feature (`"surface": true`, a new body or component) sweeps the
  loops and open chains, as its `curves`, its faces `side(<curve>)` named
  so.

- `profile_curves` go alone: no `profiles`, `curves`, `profile_face`,
  `wrap` or thin walls along curves (`a profile of curves goes alone: …`);
  a surface sweep of them takes a twist, a taper, guide rails and guide
  surfaces, but no frame, as one of `curves` does ([Surface sweeps with sweep
  options](sweeps-surfaces.md#surface-sweeps-with-sweep-options)).

- A `loft` section `{"type": "profile_curves", "entries": [...]}` is the
  area of one closed profile of such curves (`a loft section of curves is
  one closed profile of them`), as a `profile` section, its holes too.

### Profiles > The sketch's component in the profiles query

Each row of the `profiles` query names its sketch's `component` (`C0` for
the root's), also when the query asks for one sketch's rows. The
application's profile commands take a region by themselves only of the
active component's sketches, and Extrude's Sketch row shows and replaces
the sketch of its profiles ([app/COMMANDS.md](../../../../app/COMMANDS.md),
"Extrude's Sketch and Manual Profile Selection").

Code: `model-api/src/lib.rs` (the `profiles` query). Test:
`core/model-tests/api/src/profiles_component_3642_tests.rs`.

### Profiles > Exact profile measures

The `profiles` query's `area` and `center` (with `"measures": true`) are
measured on the region's curves: by Green's theorem along each segment of
each loop, lines in closed form, arcs, circles, ellipses, elliptical arcs
and splines (rational and periodic ones too) by five-point Gauss quadrature
on pieces of at most π/16 of a conic and an eighth of a spline's knot span,
the holes subtracted: to rounding, not a polygon's. A Ø5 circle reads
19.634954 (π·2.5²), a slot 4.2857 wide with centres 190.001 apart
828.712870. They agree with the sketch arrangement's own measure of each
region (`Region::area`, `centroid`).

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

### Geometry of other components > Sketch profiles of another component

- Where: `profiles` of Extrude, Revolve, Sweep, Patch, Emboss, Helix, Cell
  Grid, Sheet Face (with its panel slots), Sheet Cut and Perforate's
  `outline`, a Flex item's `profile`, and a Loft's `profile` section
  (`{"type": "profile", "sketch": …, "region": …, "link": {…}}`).

#### Feature definitions > spatial_sketch > Profile regions of a 3D sketch

A solved 3D sketch's closed loops in its sketch plane (`|z|` at most 1e-6
mm: its On Sketch Plane geometry and any loop drawn there) bound profile
regions as a planar sketch's curves do, with the supporting face's edges,
its texts and derived offsets, and under the keys a planar sketch's same
curves have (`r{c1[c4,c2],...}`). Extrude, Revolve, Sweep and Loft profiles
and every other profile user take them as `{"sketch": "F3", "region":
"r{...}"}`; the `profiles` query lists them, and the `sketch3d` query's
`regions` names them. Loops out of the plane bound none of these regions;
a loop in one other plane is taken as a profile of curves (next), and the
`spatial_profiles` query lists those ([Profiles out of the sketch
plane](#profiles-out-of-the-sketch-plane)).

## Profiles out of the sketch plane

The closed flat loops that a 3D sketch's curves make in planes other than
its sketch plane, each with the profile of curves
([A 3D sketch's loop in a plane of its
own](#a-3d-sketchs-loop-in-a-plane-of-its-own)) that Extrude, Revolve,
Sweep and a Loft section take it by. The `profiles` query lists the
regions in the sketch plane alone, as before.

- **`region`** names the loop among the sketch's profiles, for the `profile`
  query and the application's picks. It is no region of the sketch: a
  feature's `profiles` do not take it.

### Feature definitions > extrude

- `profiles`: regions of one sketch, a set (see [Profile
  selections](sketch-projections.md#profile-selections)); touching regions
  make one body (and taper as one region), up to an object too with the faces
  and edges of an extrusion of their outline alone, each face under the names
  of all its pieces. A region of a sketch of
  another component than the feature's carries `link`, the occurrence it
  was picked at (`{"source": "O1", "target": "O2"}`): the sketch is read in
  its component and its frame moved into the feature's coordinates by the
  placements at the feature's point of the timeline
  ([sketch-projections.md](sketch-projections.md), *Sketch profiles of
  another component*).

- `profile_curves`: sketch curves of one sketch or several as the profile
  instead of `profiles` (*Profiles of curves* in
  [sketch-projections.md](sketch-projections.md)): a solid extrusion takes
  the areas their closed loops bound in the plane of the first entry's
  sketch, a surface extrusion sweeps their loops and open chains. No
  `profiles`, `curves`, `profile_face`, `wrap` or thin walls along curves
  beside them.

#### Feature definitions > extrude > Extrude's Taper Edges

`taper_edges` leans only the walls of picked profile edges, each set of
them by the side's `taper` or by an angle of its own; every other wall
stays straight:

- Refused by the check: an extrusion that is a surface, a wrap, a profile
  of `curves`, `profile_curves` or `profile_edges`; `curves` with a
  `profile_face` or `edges` with sketch `profiles`; a side whose sets hold
  no edge; a curve in two sets; `side2` without `two_sides`. Its angle in
  Where Used is "edge taper" ("edge taper of side 2").

#### Feature definitions > extrude > A body face as the profile

`profile_face`, `{"body": "F2.b0", "face": "F2:end(r{…})"}`: a planar face
of a body as the profile instead of `profiles`: its bounded area, holes
kept, swept along its outward normal (against it with `flip` or a negative
distance).

- From the face (`profile_plane`) or an `offset` along its outward normal,
  and a `direction` of its own (not in the face's plane; the distances
  along it, a taper growing the face in its plane by `d tan(taper)` at
  distance `d`). No `profiles`, `surface`, `curves`, `wrap`, `cut_scope` or
  start object (refused: `an extrusion of a body face starts at the face
  or offset from it`, `… takes no sketch profiles`, `… has no surface,
  curves or wrap`, `… works on the bodies of its own component, without
  cut_scope`). With `thin`, walls around the face's boundary loops ([Thin
  walls](#thin-extrude-walls)); with `profile_offset`, the face's area offset in
  its plane ([Profile offsets of a solid Extrude and
  Revolve](#profile-offsets-of-a-solid-extrusion-or-revolution)).

#### Feature definitions > extrude > Body edges as the profile of an extrusion or revolution

`extrude` and `revolve` take edges of one body as their profile, without a
sketch: `profile_edges`, `{"body": "F2.b0", "edges": ["E{…|…}", …]}` (the
form of Thin Extrude's `thin.edges`, each edge once, any order), instead
of `profiles`, `profile_face`, `profile_curves` or sketch `curves`.

#### Feature definitions > extrude > Thin Extrude walls

- `curves`: walls along these sketch curves instead, `{"sketch": "F1",
  "curves": ["c1", "c4"], "chain": false}` (a [path](core.md#paths)'s
  curves, any order; `chain` adds the curves joined to them end to end);
  the extrusion then has no `profiles` (refused with them). The curves
  make chains: runs joined end to end through points where exactly two of
  them meet, open or closed; walls that meet or cross (a T, a cross) make
  one solid. A closed chain walls like a region's boundary: side 1 outside
  the area it encloses, side 2 inside. An open chain runs so that it bends
  to its left (with its chord it encloses an area counter-clockwise about
  the sketch normal), a straight one the way its first listed curve was
  drawn; side 1 lies to its right, side 2 to its left (towards where it
  bends), and its ends are square to it; corners are mitred. A wall
  thicker than a curve's radius on its inside, or one that folds over
  itself, fails.

### Feature definitions > revolve

- `profiles`: regions of one sketch, as for [extrude](#extrude).

- `profile_curves`: sketch curves of one sketch or several as the profile,
  as an extrusion's: a solid revolution turns the areas their closed loops
  bound, a surface revolution their loops and open chains. No `profiles`,
  `curves` or `profile_face` beside them.

- `profile_face` (optional): `{"body": "F2.b0", "face":
  "F2:side(c1[c4,c2])"}`, a planar face of a body as the profile instead
  of `profiles`, as an extrusion's `profile_face`: its bounded area, holes
  kept, turned about the axis. The face is found by its topological name
  on every recompute; the feature depends on its body and on the features
  the name refers to. Extents `angle`, `full`, `symmetric`, `two_sides`
  (as for profiles: a negative single angle turns the other way, a side of
  nothing leaves one side) and `to_object` (the positive way up to the
  object as for profiles, with the same plane, face and body
  rules, `object_links` and refusals; the face's turn is trimmed where it
  first reaches the object, or with a body's `through` where it leaves the
  body for the last time, and the object's body is a dependency, so the
  turn follows a move of that body); no `profiles`, `surface`, `curves`
  or `project_axis` (refused: `a revolution of a body face takes no
  sketch profiles or edges`, `a revolution of a body face has no surface
  or curves`, `a revolution of a body face does not project its axis`).
  The face may touch the axis. A face that straddles the axis line is
  parted there as a sketch profile is (below), for every
  extent of less than half a turn and up to an object. A face that is
  gone, not planar, a mesh body's, names several faces, straddles the
  axis for half a turn or more (`the face reaches 0.64 mm past the
  revolve axis; it can only turn less than half a turn`; up to an object:
  `…, and the turn up to the object is half a turn or more`) or has the
  axis through it fails the feature, and so does an axis square to the face,
  beside it or at its rim, about which it turns within its own plane and
  sweeps no volume (`the revolve axis is square to the face`), and an object
  the turn does not reach with the whole face (`the target does not cut across the whole profile`); no
  other profile is taken instead. Faces: `side(<edge>)` from each edge of
  the face off the axis (by the edge's name in the body, an edge without
  one by its index among the face's edges), `start(<face>)` and
  `end(<face>)` keyed by the stored face reference (up to an object, the
  end is where the turn meets it); a full turn has no caps.

## New Bodies and New Components

**Which body is whose.** Each area has a number: `area` in its entry of
`profiles`, or, for picked curves and edges, a number for each pick in the
definition's `areas`. The document gives them; a definition in a command
leaves them out. A profile that an edit keeps keeps its number, wherever it
is in the list and also when a sketch change gave its region another name.
Its body keeps its uid and its component stays, with their names, materials,
looks, joints and later features. A profile that is added makes a new body
or component; one that is removed takes its own away. The numbers of removed
areas are not used again (`next_area`). A profile that a line cuts in two
stays one area: one body where the pieces touch, else a body for each piece,
all in the one component.

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

### Feature definitions > sweep

- `profiles`: regions of one sketch (touching regions sweep together,
  holes stay holes). Instead of them: `profile_curves`, sketch curves of
  one sketch or several ([Curve portions and profiles across
  sketches](sketch-projections.md#curve-portions-and-profiles-across-sketches)),
  a body's planar face ([A body face as the
  profile](#a-body-face-as-the-profile)), or, for a surface sweep, curves.
  Points at the path's ends may be added as profiles ([Points as a
  sweep's profiles](#points-as-a-sweeps-profiles)).

#### Feature definitions > sweep > A fixed binormal

`"binormal": [x, y, z]` (any length but zero: `the binormal must be a
direction of some length, got …`; left out by default) keeps a
perpendicular sweep's profile at its angles to that direction instead of
to the path: its frame along the path is the tangent, `binormal ×
tangent` and the binormal made square to the tangent. With the binormal
up, a profile whose x is level where the sweep starts stays level and
square to the path all along a sloped path (the `.rvt` import's sloped
elliptical rail pieces), where without it the profile keeps its angle to
a planar path's plane. Refused with the `parallel` orientation (`a fixed
binormal needs the perpendicular orientation`), a guide rail or guide
surfaces (`a fixed binormal is not taken with a guide rail or guide
surfaces`), a twist or a taper (`a fixed binormal is not taken with a
twist or a taper`) and an end scale. It fails where the path runs along
the binormal or turns at a corner (`unsupported: a fixed binormal along a
path with corners`: the frames either side of a corner do not meet in a
mitre). A [surface sweep](#surface-sweeps) follows it with its `profiles`
and with its `curves`, `profile_curves` and `fixed_curves` alike, and fails
at the same paths. The geometry sweeps the profile with the path's curves on
the surfaces they sweep along the binormal, whose normals give the frames
(`binormal_support` and `require_binormal_frames` in
`geometry/src/spine.cpp`; `test_fixed_binormal` in
`geometry/tests/test_sweeps.cpp`, for curves
`geometry.surface_sweep_binormal`).

#### Feature definitions > sweep > A body face as the profile

`"profile_face": {"body": "F2.b0", "face": "F2:end(r{…})"}` instead of
`profiles` sweeps a planar face of a body (as an extrusion's and a
revolution's `profile_face`): its bounded area with its holes, found by
its topological name on every recompute, its plane the profile's
(`Kernel::face_sweep`); the body is left as it is. Faces: `side(<edge>)`
by the edges' names in the body (an edge without a name by its index
among the face's edges), the caps `start(<face>)` and `end(<face>)` keyed
by the stored reference. Perpendicular or parallel, with a frame or a
fixed binormal. Refused with `profiles`, `curves` or `surface` (`a sweep
of a body face takes no sketch profiles, curves or surface`), guide rails
or guide surfaces (`a sweep of a body face is not taken with guide rails
or guide surfaces`), and a twist, a taper or an end scale (`a sweep of a
body face is not taken with a twist, a taper or an end scale`). A face
that is gone, not planar or of a mesh body fails the sweep
(`geometry/tests/test_sweeps.cpp`, `test_face_sweep`). The Sweep command
does not open such a sweep (its profiles are a sketch's); the FreeCAD
import's pipes of a face are these.

#### Feature definitions > sweep > Points as a sweep's profiles

The rules, in words when broken:

- Beside a profile that is not a point (`profiles`, `profile_curves` or
  `profile_face`): else `a point can only be a profile beside a profile
  that is not a point`. The profile has no holes (`a sweep to a point
  takes a profile without holes`; one area: the geometry refuses several
  apart, `a sweep to a point takes one profile without holes`). A point
  at the end of the path where the profile lies leaves nothing to
  narrow: `a point can only be a profile at the end of the path away from
  the profile`.

#### Feature definitions > sweep > Guided sweeps along a helix

Where the path crosses the profile's plane at several places (a helix
passing a thread's profile on either side of it, equally near), the
profile lies at the crossing nearest to its regions themselves, and of
crossings equally near at the first along the path (see `profiles`
above).

#### Feature definitions > sweep > Surface sweeps

- `profiles`: the walls the regions' boundaries sweep, the solid sweep's
  faces without its caps, so every option of the solid sweep applies
  (partial paths, guide rails and surfaces) and the walls keep its names,
  `<feature>:side(<segment>)`.

- `curves`: sketch curves (of the profiles' sketch; `chain` adds the
  curves joined to them) in chains of curves that meet end to end, open
  or closed; each curve's wall is `<feature>:side(<curve>)` (`#k` pieces
  along the curves of the path). A sweep of curves takes the solid
  sweep's options too: extent, orientation, flip, guide rails, guide
  surfaces, twist, taper and end scale, but no `frame` ([Surface sweeps
  with sweep options](#surface-sweeps-with-sweep-options)), and a
  [fixed binormal](#a-fixed-binormal) (the curves keep their angle to it
  as a solid sweep's profile does: a level line stays level along a sloped
  path), which takes none of twist, taper, end scale, guide rail or guide
  surfaces; `Kernel::sweep_sheet`. With both, the profiles' walls are the
  first new body (`<feature>.b0`), the curves' walls the second.
  Curves of a replaced component that the replacement does not have are
  written `{"body", "edges"}`, the mark of [Replace
  Component](linked-designs.md#replace-component) (beside `profiles` they
  are marked as the profiles are); a body's other edges are
  refused (`a surface sweep's curves are a sketch's, not a body's edges`).

#### Feature definitions > sweep > Fixed curves of a surface sweep

`"fixed_curves": [...]` (the curves of a path's
[`fixed_curves`](core.md#paths)) with `"surface": true` sweeps curves that
no sketch can hold, lying in no plane, into walls without caps, as a
surface sweep's `curves`: their chains (open or closed) along the path,
faces `side(fixed<n>)` by the curves' places in the list. The sweep
starts where the path meets the plane through the first curve's start
square to the path at its start (to its exact tangent there, so curves
that start beside the start of a bent path, in that plane, are swept from
the path's start). Refused with `profiles`, `curves` or
`profile_face` (`fixed curves are a surface sweep's alone: no profiles,
sketch curves or body …`), a solid sweep, a join or cut, a twist, a
taper, guide rails, guide surfaces or a frame (`a surface sweep of fixed
curves takes no twist, taper, guide rail, guide …`). The FreeCAD
import's Part sweeps of a section in no plane are these.

### Feature definitions > patch

- `profiles`: regions of one sketch, as an extrusion's (a set); each is a
  new surface body of one planar face `<feature>:patch(<region>)`, its
  normal the sketch's.

- Both `profiles` and `boundary` may be given: the regions' bodies first
  (`<feature>.b0`, …), then the loop's. The body of the loop is not
  changed.

#### Feature definitions > patch > Patterns and mirrors of a Patch or a Boundary Surface

A mirror, a rectangular, circular or path pattern, a Pattern at Points or a
Table Pattern of `features` that lists a `patch` that sews nothing onto a
body (sketch `profiles`, or a `boundary` loop without `stitch`) or a
[boundary_surface](#boundary_surface) copies every body the feature made,
as it made it: at each copy, each of those bodies moved (or reflected)
there is a surface body of its own, in the order the feature made them (a
patch of two regions: two bodies per copy, element after element), its
faces named after the copy (`F3:inst1(F2:patch(r{…}))`), its material and
appearance taken from the body it copies. `compute` `adjust` and
`identical` give the same copies: these features leave no tool to build
again at a copy's place.

### Surface modelling > Surface extrusions, revolutions, sweeps and lofts

- `profiles`: the walls the regions' boundaries sweep: the solid feature's
  faces without its caps (`Kernel::open_faces` drops the faces
  `<feature>:start`, `end` and `mid`), so every option of the solid
  feature applies (two sides, tapers, up to an object, partial paths,
  guide rails and surfaces) and the walls keep its names,
  `<feature>:side(<segment>)`. A full revolution is a closed surface
  without caps.

## Surface Sweep: exact sides

A perpendicular surface sweep of sketch curves (`"surface": true` with
`curves`) along a smooth path in no plane gets its
sides along the path's straight and circular pieces on the surfaces the
curves sweep there exactly, as a solid Sweep's (see
[Exact sides along lines and arcs](#exact-sides-along-lines-and-arcs)):
a circle centred on the path a cylinder along each line and a torus along
each arc, a line a plane along a line and a plane, cylinder or cone about
an arc's axis, any other curve its extrusion or revolution surface. The
sides along spline pieces (a Blend Curve) keep their B-spline surfaces.
The sheet has one side per piece of the path and curve, with the names it
had (`<feature>:side(<curve>)#k`). A side whose built surface lies farther
than twice the sweep's tolerance (0.2 µm) from the exact one stays as
built, and so does every side where the sheet with them would not check
valid, a face's area or boundary would move past what the fit explains
(the checks that hold a sheet's open edges in place; a sheet has no volume
to check); `MITCAD_SWEEP_TRACE` names them. Unchanged: the parallel
orientation, paths in one plane and straight paths. (A surface sweep of
`profiles` is the solid Sweep's walls and has their exact sides already.)

### Feature definitions > sheet_face

| Field | Meaning |
|---|---|
| `rules` | The rules feature's uid; in `add_feature` and its `preview` also an inline rules definition (below). |
| `profiles` | Closed regions of one sketch (`{"sketch", "region"}`). |
| `body` | Optional: a sheet body the Face joins, in a panel's plane or (with `bend_edges`) by a bend. |
| `panel_slots` | The settled panel slots of the profiles (`{"profile", "slot"}`), written by the model. |
| `thickness_side` | `"default"` (left out when saved), `"flipped"` or `"symmetric"`. |
| `bend_edges` | `true` with `body`: a face in no panel's plane joins the sheet by a bend. |

### Feature definitions > sheet_lofted_flange

- `profiles`: two, each a sketch's `region` (its outer boundary) or `curves`
  of one sketch joined end to end; both closed or both open, on sketch planes
  (parallel or not). They lie on the sheet's front; the rules' thickness lies
  behind it, outwards of a closed transition, along the surface's normals for
  an open one; `flip` puts it on the other side.

### Feature definitions > sheet_cut

Sheet Cut removes material of a sheet-metal body through its thickness. Its
`mode` (the panel's Type) is one of four:

| Field | Meaning |
|---|---|
| `body` | the sheet-metal body |
| `mode` | `developed` (default), `straight`, `plane` or `projected` |
| `profiles` | closed regions of sketches (`developed`: of one or several sketches; `straight` and `projected`: of one sketch) |
| `stationary` | `developed`, needed: the flat panel that stays fixed while the bends are developed |
| `second_stationary` | `developed`, optional, saved only when set: a second flat panel cut from the same profiles |
| `open_bends` | `developed`: the bends developed for the cut (bends already open stay open) |
| `extent` | `straight` and `projected`, needed: `{"type": "distance", "distance": d}`, `{"type": "through_all"}` or `{"type": "symmetric"}` |
| `flip` | `straight` and `projected`: sweep against the sketch's normal; `plane`: take away the other side of the plane |
| `plane` | `plane`, needed: an origin or construction plane or a planar face |
| `panels` | `plane`, needed: the flat faces to trim, at least one, each once |
| `surface` | `projected`: the surface the profiles meet, `front` (default), `middle` or `back` |

#### Feature definitions > sheet_cut > Sheet Cut: To Plane

Refused in words by the definition's check: `profiles`, `stationary`,
`second_stationary`, `open_bends` or an `extent` (`a sheet cut to a plane
takes no profiles, fixed face, bends or extent`); no plane (`a sheet cut to
a plane needs its plane`); no panels (`a sheet cut to a plane needs the flat
faces to trim`); a panel twice (`a face to trim is selected more than
once`). Refused when it is built, with the face painted: a plane whose
taken side reaches the panel's bend (`the plane would cut into the bend of
a selected face; Sheet Cut to a plane trims only the free ends of flat
faces, so pick a plane that leaves the bend whole, or turn Flip to keep the
bend's side of it`) or a seam to another panel (`the plane would cut where
a selected face joins the rest of the sheet; Sheet Cut to a plane trims
only the free ends of flat faces`), and a plane that would leave a panel
nothing, such as a panel parallel to the plane past it or through its
thickness (`the plane would remove a selected face whole; Sheet Cut to a
plane trims only the free ends of flat faces, so turn Flip to keep the
face's side of the plane, or pick another plane`). A panel the plane does
not reach, or one parallel to it on its kept side, stays as it is with a
warning (`the plane does not reach the material of a selected face; it
stays as it is`, `a selected face lies parallel to the plane on its kept
side; it stays as it is`).

## Insert Sheet Parts

Insert Sheet Parts (the Sheet Parts tab's **Insert Sheet Parts…**) makes
sheet parts, each in a component of its own, from a 2D drawing (DXF, DWG or
SVG) of flat parts: a cut sheet of a laser, a router's or a boat builder's
panels. It is two commands, so that the closed profiles can be chosen by
hand in between, as Extrude's profiles are picked in a sketch:

| Command | Fields | Result |
| --- | --- | --- |
| `sheet.insert_source` | `path` (a `.dxf`, `.dwg` or `.svg` file), `plane`, `occurrence`, `context` (as `sketch.create`'s), `unit` (of a DXF or DWG drawing that names none: `mm` by default, `cm`, `m`, `in`, `ft`), `scale` (an SVG drawing's, 1 by default), `at` (where the drawing's origin goes in the sketch, [0, 0] by default), `layers` (the layers read; all when left out), `bend_layers` (layers of bend lines: read as construction lines), `gap_tolerance` (mm, 0 to 10, 0.01 by default), `name` (the sketch's; `<file> Sheet` by default) | `sketch`, `name`, `format`, `unitless`, `curves`, `record`, `layers`, `regions`, `automatic`, `bend_lines`, `texts`, `open_ends`, `duplicates_removed`, `gaps_closed`, `warnings`; undo step `Insert Sheet Parts from <file>` |
| `sheet.parts_from_sketch` | `sketch` (the source sketch), `profiles`, `layers`, `thickness`, `material`, `process`, `bend_radius`, `bend_lines`, `texts`, `keep_layout` (false), `layout_margin` (mm, 10), `same_shapes` (true), `with_source_step` (false) | `components`, `parts`, `parameters`, `layout`, `source`, `warnings`; undo step `Insert Sheet Parts` (with `with_source_step` the source step's) |

### Insert Sheet Parts > Insert Sheet Parts: the parts

| Field | Meaning |
| --- | --- |
| `profiles` | the chosen profiles of the source sketch, as a Face takes them (`{"sketch", "region"}`, `sketch` may be left out), each with its `layer` and optionally its own `name`, `thickness` and `material` |
| `layers` | `{name, thickness, material, process, bend_radius}` per layer: `process` `metal`, `board` or `laser_sheet` (left out, the material decides: wood and plastics are Laser Sheet), `bend_radius` the inside radius (the thickness when left out) |
| `thickness`, `material`, `process`, `bend_radius` | for the parts whose layer gives none |
| `bend_lines` | `{curve, stationary_side, angle}`: a straight line of the source sketch inside a part (a bend layer's, or any line picked), the side of the directed line that stays (`left` by default) and the signed angle (90 degrees by default) |
| `texts` | the source's `texts`: a part is named by the text inside it |
| `keep_layout` | a cut sheet and nests with the parts where the drawing has them (below) |
| `same_shapes` | parts of one shape as occurrences of one component (below) |
| `with_source_step` | when the last undo step is the source sketch's, this command joins it: one undo takes back the sketch and the parts |

### Insert Sheet Parts > Sheet Cut: Projected

| Field | Meaning |
|---|---|
| `surface` | `front` (default), `middle` or `back`: the surface of the sheet the projection meets, by the sheet's own sides (the rules' `reference_side`); `middle` lies at half the thickness, not at the K-factor's surface |
| `extent` | needed, as a straight cut's: `distance`, `through_all` or `symmetric` along the sketch's normal |
| `flip` | project against the sketch's normal |
| `profiles` | closed regions of one sketch |

## Replace Component

- **The other features' picks are re-pointed too**, in both modes: a
  feature outside the old component that picks its geometry through a
  replaced occurrence (a sketch's plane and projections, a derive's
  bodies, construction geometry, a combine's, split's or extrusion's tool
  and object bodies, a sweep's bodies, a move's points and axes, a seat's
  shaft, the axes, path and plane of a Circular Pattern, a Pattern on Path
  and a Mirror of components) keeps its links and occurrence paths, and
  its picks go to the replacement: faces, edges and vertices by name, else by place, as above
  (one face, edge or vertex of the replacement for each old one, shared
  with the joints); bodies, sketches, sketch curves, construction geometry
  and mount frames by the feature map. Which occurrence a pick is seen
  through is the link its feature reads it through, at the place each
  feature type declares (`links_of` in `replace_component/picks.rs`, a
  match that names every feature type): its own link or occurrence path
  (a projection's `link`, a combine tool's or a pattern point's
  `occurrence`, an edge frame's or a body transfer's for the whole
  feature), the one beside its field (`plane_link`, `from_occurrence`,
  `axis_occurrence`, `path_occurrence`, `plane_occurrence`; for the
  `support` of a 3D sketch converted from a planar one its
  `planar.plane_link`, so that plane goes where a planar sketch's goes;
  tests: `core/model-tests/links/src/replace_component_7076_tests.rs`), or
  the map of links by body or feature (`links`, `tool_links`,
  `object_links`, `body_links`, `datum_links`); a link that sees its
  geometry in a [saved Position](assemblies.md#positions-of-an-assembly)
  keeps its `position`; a pick with none is the
  feature's own component's, as its evaluation reads it, and stays; but one
  in the sketch of the feature's linked profiles (a surface sweep's
  `curves`, the axis of a revolution, a path) is read through the profiles'
  link, and goes where they go. So a
  feature that sees the component both through the occurrence replaced
  and through one that keeps it (This one; a sketch projecting a face of
  each) has the picks through the replaced occurrence re-pointed and the
  others kept, each told by its own link; nothing is refused for it. A
  pick through an occurrence that keeps the old component stays. Each
  pick re-pointed or marked is a row of `references` (`slot` the
  feature's field: `projections 1`, `plane`, `bodies 2`). Unmatched, it
  is marked, and the feature stays and fails on the timeline (a
  projection is lost) until it is given other geometry:
  - a face, edge or vertex becomes one on the replacement that no face
    is (`F12:replaced(F7:import(3))`); a Flex item whose end was at such a
    face (`port`) stays where it was and warns that the end is gone. So does
    one whose end was at a face the replacement matches with a face that is
    no end of a pipe or of a Flex item (an imported body's): only that `port`
    is marked, other picks of the face go to the match, and its row says so
    ("the replacement's face there is not an end of a pipe or of a flex item;
    it stays, marked as broken, until it is given new geometry");
  - a body becomes a body of the replacement that is not there, one for
    each body (`BodyUid::missing`, `core/model-base/src/ids.rs`: indices
    counted down from 4294967294, which a design file reads back); the
    feature's error says it in words (`it uses a body of a replaced
    component that the replacement does not have; give it another
    body`), not with the number;
  - a sketch, sketch curve or point, construction geometry or mount frame
    the feature map finds nothing for becomes a face of the replacement's
    first body that no face is (`{"body": "F12.b0", "face":
    "F12:replaced"}`), keeping its own link. A field that takes no face (a
    line's, a point's) gets the edge between that face and itself instead
    (`{"body": "F12.b0", "edge": "E{F12:replaced|F12:replaced}"}`), each
    field by itself, so a feature may name one frame both as a plane and as
    a point; a path (a Pipe's, a Sweep's, a Loft's center line, a plane's or
    a point's along a path, the curve an end of a Curve on Face meets) gets a
    path along that edge (`"edges": [...]`), and so do the `curves` of a
    surface sweep ([Surface sweeps](sweeps-surfaces.md#surface-sweeps)),
    which fails with `the curves it sweeps are on a sketch of a replaced
    component that the replacement does not have; give it other curves`. A
    point of a 3D sketch attached to such geometry (a construction point, a
    sketch's point, the start, middle or end of a curve) gets the vertex of
    that face alone (`{"body": "F12.b0", "vertex": "V{F12:replaced}"}`), its
    own link kept: the 3D sketch fails with `the source of an attachment: the
    component it was on no longer has it; attach the point to another one`
    (`sketch3d.replace_reference` gives it one). A Move/Copy's start or target frame
    ([Coordinate System to Coordinate
    System](solid-features.md#coordinate-system-to-coordinate-system)) takes
    the marker face. A projection of a sketch's or construction geometry
    (a datum; also one that a sketch turned into a 3D sketch keeps) becomes a
    projection of that face (its `source` the face, its
    `body` beside it), a sketch's plane on construction geometry a plane on that
    face, and a link a map by feature kept (`datum_links`) moves to the map
    by body (`links`) under that body; a Pipe or a Loft has no such map, and
    the link goes. The path of a Pattern on
    Path of components becomes a path along an edge of that body that no
    edge is (`{"body": "F12.b0", "edges": ["E{F12:replaced|F12:replaced}"]}`):
    the pattern fails with `its path is on a sketch of a replaced component
    that the replacement does not have; give it another path`. Its row says so
    in words ("the replacement has no sketch geometry that matches it; it stays,
    marked as broken, until it is given new geometry");
  - a profile, which has no place for a face or an edge, names a sketch no
    design has (`FeatureUid::MISSING`, `core/model-base/src/ids.rs`), its
    link gone and its region or curves kept: a region (`{"sketch":
    "F18446744073709551614", "region": "r{c5,c6}"}`; the `profiles` of an
    Extrude, a Revolve, a Sweep, a sheet feature and the others that take
    them, a Cell Grid's `keepouts`, a Loft's `profile` section, a Flex item's
    profile, the `boundary` of a Rectangular Pattern), an entry of
    `profile_curves` (a Sweep's, a Loft's section's) and a Loft's section of
    a sketch's or a curve feature's curves. The `curves` beside marked
    `profiles` are marked so too, both being of one sketch. The feature
    fails with `its profiles or curves are of a replaced component and the
    replacement does not have them; give it others`; its panel opens without
    them;
  - a mark no longer says which sketch or point it was, so two picks may get
    equal marks: two sections of a Loft, two points of a Sweep
    (`profile_points`), a profile and a keep-out of a Cell Grid. Both stay,
    and are not taken for one picked twice, which is refused as ever. Marks
    of two bodies' faces or edges may go to one body of the replacement: two
    `sources` of a Reference Faces or Reference Edges on it stay likewise.
    And one of a body whose other faces matched may go to another body: a
    Curve on Face over several faces stays with them on two bodies;
  - the mate of a hub's Shaft Spline (`slot` `mate`) goes to the
    replacement's shaft spline by the feature map; a spline that mates
    itself is no counterpart. Without one, `mate` names a feature of the
    replacement that is no spline, its `mate_link` kept, and the hub's
    spline fails in words (`the component it mates with has no such
    spline: pick the shaft's spline`) until it is given another mate. The
    mate of a hub's keyway goes to the replacement's keyway likewise; a
    ring's groove is no counterpart of a keyway;
  - a pick into a component inside the replaced one that has no
    counterpart is marked likewise, its link cut at the replaced
    occurrence;
  - an origin plane, axis or point of a component inside the replaced one
    goes to that of the replacement's component paired with it, whether
    that has bodies or not: the definition stays, the link or path goes
    through the new component ("its origin plane is that of the
    replacement's component of the same name"). Such an origin is one a
    construction plane links in its `origin_links` ([Planes from
    another component's origin](construction-measure.md#planes-from-another-components-origin)),
    and one read through the link or occurrence path beside its field or
    its object's own: a sketch's `plane` (`plane_link`), a projected
    `datum`, a move's axis, points, pivot point and frames, the axes of a
    Circular or Rectangular Pattern of components with what the latter
    measures `from` and `to`, the plane of a Mirror of components, a point
    of a Pattern at Points. Without a counterpart it is marked: a plane as
    a face of the replacement's first body that no face is, an axis or a
    point as an edge that no edge is (`{"body": "F12.b0", "edge":
    "E{F12:replaced|F12:replaced}"}`), a projection as above; its path is
    cut at the replaced occurrence, and its link in `origin_links` goes to
    `links` under that body. It is never read from the replacement's own
    origin. An origin of the replaced component itself stays as it is,
    without a row, as a joint's does. Tests:
    `core/model-tests/links/src/replace_component_origins_7081_tests.rs`
    (construction planes) and
    `core/model-tests/links/src/replace_component_origin_paths_7089_tests.rs`
    (patterns, mirrors, moves and sketches).

## Paths on another component

A Pipe's path, a Sweep's (and a Surface Sweep's) path, guide rails and
auxiliary curve, and a Loft's centre line, rails and auxiliary curve may
run along curves of another component: a curve feature (`{"feature":
"F12"}`, a linked skeleton's Curve Through Points among them), a 3D
sketch's curves (`{"spatial_sketch": "F8", "curves": [...]}`) or a
sketch's curves. Each such sketch or curve feature is named, with the
occurrence it was picked at, in the feature's `datum_links`, as a Curve
on Face's ends ([Curve on Face's ends at other components'
curves](sketch-3d.md#curve-on-faces-ends-at-other-components-curves)) and
a construction feature's datums are:

- A Sweep's `profiles` region and a Loft's `profile` section of another
  component's sketch, given without a `link` of their own beside a path
  that `datum_links` links to the same sketch, get that link when the
  feature is added or edited, and when a design saved so is opened: the
  region lies where the design shows the sketch, as the path does, a
  surface sweep's `curves` beside it too, and the `feature` query shows the
  `link` on the region. From then on it is the region's own link. A
  region of the feature's own component's sketch gets none and stays where
  it is, also where a path runs along that sketch seen at another
  occurrence of the component. A loft that would have one region as two
  sections so is refused (`section 2: it is listed more than once`); a
  design saved with one opens, both sections at the one place.

## Inserted drawings of many segments

Each stage is timed with the real kernel by `cli.dense_dxf_timing`
(`tools/cli/dense-dxf-timing-test.py`, label `timing`): a generated
drawing of 22 571 polyline vertices inserted (Insert DXF at most 3 s, the
`sketch` and `profiles` queries at most 1 s each; exactly its 22 571 lines
and arcs, 27 621 sketch points (the shared vertices and the 5050 arc
centers) and 203 profiles); a generated design of a 777-segment outline
with two pockets: each pocket's depth edited (at most 3 s each), a new
sketch on XZ and one on XY (at most 1 s each), a line in the first (at
most 1 s) and the top face's outline projected into the second (at most
3 s; exactly its 777 curves). With the reported files under
`MITCAD_MITCAD_REPORTED` (found by content id, never committed) the same
stages on them. Every stage's time is printed before the limits are
checked.

#### Import and export > .f3d import with the timeline > Dump IR features and their MitCad definitions

| IR `objectType` | MitCad | Fields |
|---|---|---|
| `FilletFeature` | `fillet` | each `edgeSets[]` item a set: `ConstantRadiusFilletEdgeSet` → `constant` (`radius`), `ChordLengthFilletEdgeSet` → `chord_length`, `VariableRadiusFilletEdgeSet` → `variable` (`startRadius`, `endRadius`; `midRadii` with `midPositions` → `mid`), an asymmetric set (`offsetOne`, `offsetTwo`, `isFlipped`) → `asymmetric` (`distance1`, `distance2`, `flip`; `offsetOne` on the face on the left of the file edge's direction, the other face with `isFlipped`, the other way round a guess the history may pick); `continuity` Curvature (or legacy `isG2`) → `curvature` with `tangencyWeight` → `tangency_weight`, except on an asymmetric set, which the file rounds with the conic whatever its flag says (that reading only after the conic ones, as a guess); `isTangentChain` → `tangent_chain`; `isRollingBallCorner` → `rolling_ball_corners`; entities that are faces → `faces`, a feature → its faces. a variable set takes `"law": "natural"` and, as one edge without a tangent chain, the `start_vertex` at the file edge's start point; a set with mid radii is matched within the plain tolerance. G2 and asymmetric sets and setback corners follow MitCad's own conventions, so they are matched against the history within 0.5 %; what the kernel cannot build falls back |
| `ChamferFeature` | `chamfer` | `EqualDistanceChamferEdgeSet` → `equal_distance`; `TwoDistancesChamferEdgeSet` → `two_distances` with `reference_face` = the face left of each edge (sets split by face), `isFlipped` → `flip`; `DistanceAndAngleChamferEdgeSet` → `distance_angle` with `reference_face` = the face right of the edge, `isFlipped` → `flip`; `cornerType` `ChamferCornerType`, `MiterCornerType`, `BlendCornerType` → `corner` `chamfer`, `miter`, `blend` (miter and blend matched within 0.5 %) |
| `ShellFeature` | `shell` | `inputEntities` faces → `faces`, a body → none; `insideThickness`, `outsideThickness`, `isTangentChain`, `shellType` RoundedOffset → `rounded` |
| `DraftFeature` | `draft` | `inputFaces` → `faces` (one feature per body), `plane` (a planar face or a plane) → `plane`, `draftDefinition.angle` → `angle`, `isTangentChain` → `tangent_chain`; `flip` for a face (the `.f3d` file pulls out of the material) or `_ipt_flip` (the `.ipt` decoder's, from the pull direction it read), the other way a guess after it; a second angle and a parting-line draft about one face as guesses; a zero angle, several neutral faces or parting faces → fallback |
| `OffsetFacesFeature` (Press Pull) | `offset_face` | `faces` (one feature per body), `distance` |
| `DeleteFaceFeature` | `delete_face` | `deletedFaces` by their names (one feature per body); the faces are found among the replay's by a point on them |
| `ReplaceFaceFeature` | `replace_face` | `targetFaces`: a construction plane → `plane`, one face → `face` (a planar face of a body the replay lacks → a fixed plane), all faces of one body or a body → `body`. Dumps do not record the faces replaced (`sourceFaces` or `inputFaces` are read when a dump has them): the history gives them, the faces of the body the next state changed whose points are not on its faces in that state; listed in full with `tangent_chain` false. Matched against the history within 0.5 %; without a history, or with a target the replay lacks (a curved face of a surface body), fallback |
| `SplitBodyFeature` | `split_body` | `splitBodies` → `bodies`, `splittingTool` → plane / face / body / sketch (a plane the file does not keep comes with the geometry it kept), further tools of the file's selection (`splittingTools`) → `more_tools`, `isSplittingToolExtended` → `extend`; IR body names after the step name the pieces |
| `RemoveFeature` | `remove_body` | `itemToRemove` (a body) → `bodies`; the body leaves the history's states from the replay's on |
| `SplitFaceFeature` | `split_face` | `facesToSplit` (a point on each piece) → `faces` (one feature per body), `splittingTool` (a sketch, a construction plane or a face) → `tool`; without the faces the history gives them, else fallback |
| `CombineFeature` | `combine` | `targetBody` → `target`, `toolBodies` → `tools`, `operation` (Join/Cut/IntersectFeatureOperation), `isKeepToolBodies` → `keep_tools` (tools consumed: the history's copies of them are left out from the combine's state on); `isNewComponent`: the combine goes into the component the import puts the item in |
| `MirrorFeature` | `mirror` | `patternEntityType` + `inputEntities` → `objects` (Faces → faces of one body, Features, Bodies; not Occurrences), `mirrorPlane` (origin `XY`/`XZ`/`YZ` → origin plane; other construction planes → a fixed plane from `geometry`; face fingerprint → face), `isCombine` → `combine` (the stream decoder's, then the other way as a guess; not given: separate copies, then joined), `patternComputeOption` → `compute` |
| `RectangularPatternFeature` | `rectangular_pattern` | `directionOne/TwoEntity` → axes (origin X/Y/Z, edge, fixed from `directionOne/Two` when the entity is null or a sketch line), `quantityOne/Two`, `distanceOne/Two`, `isSymmetricInDirectionOne/Two`, `patternDistanceType` (Extent/Spacing), `patternComputeOption`, `suppressedElementsIds` → `suppressed_elements` matched by `outputs.patternElements[].transform`; without directions (the oldest item version) the history checks guesses: direction one along an origin axis, two across it at 90°, 60° or 120°, both symmetric or not (`core/import/docs/f3d-history.md`). For this and the circular and path patterns, tapped holes among the features come with their threads, then (inferred) without them: a pattern whose copies the file keeps as plain bores |
| `CircularPatternFeature` | `circular_pattern` | `axis` (a sketch circle or arc: the axis through its centre, the line the stream decoder's `_f3d_axis` gives where the sketch faces the other way; an axis entity not found: that line), `quantity`, `totalAngle` → `angle`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds` |
| `PathPatternFeature` | `path_pattern` | `inputEntities` → `objects`, `path` (one sketch curve → `{"sketch", "curve"}`, lines and arcs of one sketch → `{"sketch", "curves"}`; edges are not translated), `quantity`, `distance`, `patternDistanceType`, `startPoint` → `start`, `isFlipDirection` → `flip`, `isOrientationAlongPath` → `along_path`, `isSymmetric`, `patternComputeOption`, `suppressedElementsIds`. The stream decoder gives the flip, orientation and symmetry, and instead of `startPoint` the patterned objects' centre → `start_point`; a pattern of features that made no body → `combine`. Where a flag is not given: the default, then the other way as a guess the history checks ([core/import/docs/f3d-history.md](../../../import/docs/f3d-history.md#path-patterns-mitcad468)) |
| `MoveFeature` | `move` | bodies of `inputEntities`; `transform` (rigid, cm) → `free` matrix, or `moveFeatureDefinition` (`TranslateXYZ`, `TranslateAlongEntity`, `Rotate`, `PointToPoint`, `PointToPosition`) to keep it editable; moves of faces are unsupported |
| `CopyPasteBody` | `move` with `copy: true` | `sourceBody` (decoded from the file's item inputs), an identity `free` move; a cut and paste into another component is not translated, and one whose body the file lost keeps the cached result |
| Align (not in the API) | `move` (`free`) or `align` | |
| `ScaleFeature` | `scale` | `inputEntities` (bodies), `point` (origin point → origin, vertex, else fixed), `isUniform`, `scaleFactor`, `xScale`, `yScale`, `zScale`; `_about_centre` of the `.sldprt` decoder → a `construction_point` `body_center` of its body before the scale, which is about that point |
| `SurfaceCutFeature`, `SurfaceTrimFeature`, `SurfaceExtendFeature` of the `.sldprt` decoder | `split_body` with `keep`; a `trim_surface` per trimmed surface; `extend_surface` | [core/sldprt](../../../sldprt/README.md#what-the-history-reads-since-mitcad6547) |
| `Box/Cylinder/Sphere/TorusFeature` | `box`, `cylinder`, `sphere`, `torus` | sizes from `parameters.model` by `createdBy` (`DistanceX` the width and `DistanceY` the length of a box); the placement (not in the API) from the stream decoder: `plane` (the plane or face), `frame` and `placement` (4x4 matrices in cm: the point `p` of the primitive's own frame is at `frame * placement * p`; the box's width along its x, its length along y, its height along z; the cylinder's, sphere's and torus' base or centre at the origin, the axis z), `operation`, `participantBodies`, a torus' `torusPosition`; the matrices are expressed in the frame MitCad gives the plane (a box whose edges run along it and whose base lies in it, an axis along its normal), a face the replay has not (the history state lacks it) by the replay's planar face in the same plane |
| `SweepFeature` | `sweep` | `profile` → `profiles` (as for extrude), `path` → `path`, `guideRail` → `guide_rail` with `rail_point` `plane`, `orientation` (Perpendicular/ParallelOrientationType), `twistAngle` → `twist_angle`, `taperAngle` → `taper_angle`, `profileScaling` (SweepProfileScale/Stretch/NoScalingOption) → `profile_scaling`, `distanceOne`/`distanceTwo` → `extent` `partial` unless both 1, `isDirectionFlipped` → `flip` (with a guide rail the other way first; then the other direction where a partial extent or a rail makes it differ), `operation`, `participantBodies`; `guideSurfaces` → `guide_surfaces` (each face found by its fingerprint, as other face inputs, with every piece of it the replay splits; a `guideRail` given with them is not used; perpendicular only; faces without geometry → fallback); a path or guide surface on another component's body → `body_links`, the sweep in its profile's component; a path edge the replay splits → its pieces in order; `extent` FullExtents and `isSolid` false → fallback. From the stream decoder, which gives a profile's sketch only and neither `orientation`, `profileScaling` nor `isDirectionFlipped`, the history picks among the sketch's regions, `distanceTwo` 0 as none or as given, both directions, perpendicular then parallel (scale, then stretch and none with a rail) |
| `LoftFeature` | `loft` | `loftSections[]` by `index`: `entity` a profile → `profile`, a face → `face`, a path of a body's edges (`PathEntity` items of `BRepEdge`s, or one edge; the section of tangent and smooth conditions) → `face`, the face of that body the edges go round (each of them borders it and it has no others), a sketch point, a construction point or a vertex → `point`; first and last `endCondition`: `LoftFreeEndCondition` → none, `LoftPointSharpEndCondition` → `point_sharp`, `LoftDirectionEndCondition` → `direction` (`angle`, `weight`, `"fit": "quarters"`), `LoftTangentEndCondition` → `tangent`, `LoftSmoothEndCondition` → `smooth`, `LoftPointTangentEndCondition` → `point_tangent` (`weight`); `centerLineOrRails` with `isCenterLine` → `centerline`, else `rails`; `isClosed` → `closed`, `isSolid` false → `surface`; `operation`, `participantBodies` (the IR has no ruled loft). A loft with end conditions or rails is kept when it matches the history within 0.5 % (see [loft](sweeps-surfaces.md#loft)). A profile without its area (the stream decoder gives its sketch only) is each of the sketch's regions in turn, the history picking, at most twelve choices of all sections |
| `PipeFeature` | `pipe` | `path`, `sectionType` (Circular/Square/TriangularPipeSectionType) → `section`, `sectionSize` → `size`, `isHollow` with `sectionThickness` → `thickness`, `distanceOne`/`distanceTwo` → `extent`, `operation`, `participantBodies`. Without `sectionType` and `isHollow` (the stream decoder): a solid circle first, then hollow with `sectionThickness`, square and triangular, the history picking |
| `CoilFeature` | `coil` | the sizes (`parameters.model` by `role`), `coilType` (`PitchAndRevolution`, `RevolutionAndHeight`, `PitchAndHeight`, `SpiralCoilType`) → `helix`, `sectionType` → `section`, `sectionPosition` → `section_position`, `isClockwise` (the default is true: a right-handed helix) → `clockwise` (inverted), `angle` → `angle`, `plane`, `frame` and `placement` as for the primitives (the coil must rise along the plane's normal and start on its x axis), `operation`, `participantBodies` |
| `RibFeature`, `WebFeature` | | not translated (fallback): no inputs are recorded besides thickness and depth |
| `RibFeature` of the `.ipt` and `.sldprt` decoders | `rib` | `ribCurves` (`PathEntity` items of sketch curves in order along the chain) → `curves`, `thickness`, `thicknessLocation` → `thickness_location`, `extent` (`to_next` or `depth`), `_ipt_flip` (the decoder's flip that grows the rib to the side the file's does) → `flip`, the other side as a guess after it, `extendEnds` → `extend_ends`, `participantBodies` → `participants`; `_ipt_rib_error` (what the decoder could not settle) → fallback |
| `BoundaryPatchFeature` of the `.ipt` decoder | `patch` | `profile` (profile references measured by area and centroid, as an extrusion's) → `profiles`, the sketch's regions picked as an extrusion's are; regions alike as guesses |
| `SpurGearFeature` of the `.ipt` decoder | `sketch`, `extrude`, `circular_pattern` | a generated spur gear's teeth: the sketch of the gap between two teeth on `startPlane` (origin or construction plane, by `frame`), its points dimensioned with `numberOfTeeth`, `tipDiameter` and `rootDiameter` so that the teeth follow the parameters, each flank one arc through three points (half a gap of 1/8, 1/4 and 3/8 of the pitch on the root circle, 5/9 of the way out and on the tip circle); its cut by `width` against the plane's normal, `participantBodies` → `participants`; the cut's pattern about `axis`, `numberOfTeeth` → `quantity`, over a full turn. The item is all three features; `_ipt_gear_error` → fallback |
| `ThreadFeature` | `thread` | `inputCylindricalFaces` (resolved through `point_on_face`) → `faces`; `threadInfo`: `threadType` ISO Metric profile and other metric `M` sizes → `iso_metric`, ANSI Unified → `unified`, BSP Pipe Threads → `whitworth` with `G <size>-<tpi>` → `G <size>`, NPT and ANSI Taper Pipe Threads → `npt`, ISO Taper → `iso_taper`, others fallback; `threadDesignation` → `designation`, `threadClass` → `class` when MitCad lists it for the face's side (else left out), `isRightHanded` → `right_handed`; `isModeled` true → `modeled` with `diameters` from `majorDiameter`, `minorDiameter` and `pitchDiameter` and the `angle` the next history state shows on each face (one `thread` per face; Whitworth and ISO 7-1 fall back); a taper pipe thread (`isTapered`, the stream decoder's `_f3d_taper`) takes `diameters` where it starts: the pitch diameter at its small end grown by the taper over its length, the height above and below it, tried first without sizing the faces; `isFullLength` false → `length` (`threadLength`), `offset` (`threadOffset`) and `location` (`threadLocation`, swapped where MitCad's cylinder axis runs against the face's `geometry.axis`). First with an `offset_face` of each face to the thread's major (external) or minor (internal) diameter, as the file sizes threaded faces, and one of each chamfer at the face's ends (a cone about its axis from an end circle, narrowing away from a shaft, widening away from a bore) by the radial step times the cosine of its angle to the axis, so that it moves along the radius with the face as in the file; a rounding at the face's ends (a torus about its axis centred in an end's plane, its tube meeting the face along the end circle, with one other neighbour) keeps its radius and moves with the face, as the file moves the fillet under a screw's head: a `delete_face` of it before the offset and a `fillet` of the edge between the face and that neighbour with its radius after; then with a tube between the two radii (`cylinder`s and `combine`s) cut from or joined to the body, then without |
| `HoleFeature` tapped (`holeTapType` Tapped) | `hole` + `thread` | the hole with its diameter (then `tappedHoleInfo.minorDiameter`), and a `thread` on `hole<i>.wall` with the size of `tappedHoleInfo` (as for `ThreadFeature`; for `thread.isModeled` modelled with its diameters and the angle the thread's state shows on each wall, measured on the hole made alone first, one `thread` per angle), and for `thread.isFullLength` false `length` and `offset` from the hole's start (`low_end`); a taper pipe thread (cosmetic too) with its `diameters` at the start and `low_end` (the hole's start); then the hole without the thread. The stream decoder takes a hole's thread from its sub-items, else the thread that names the hole; a modelled or taper pipe thread's operations end the hole's state |
| `HoleFeature` | `hole` | `position` (the stream decoder: every point of `_f3d_positions`) on the planar face named by `holePositionDefinition` or through the point, `holeType` Simple/Counterbore/Countersink with `counterboreDiameter`/`Depth` or `countersinkDiameter`/`Angle`, `holeDiameter`, `tipAngle` (180° → `flat`), `extentDefinition` `DistanceExtentDefinition` → `distance`, `ThroughAllExtentDefinition` or `AllExtentDefinition` → `through_all` (others fall back; with the stream decoder's `_f3d_through_all` through all first, checked by the history), `isDefaultDirection` false → `flip`; one hole whose `holePositionDefinition` (`PlaneAndOffsetsHolePositionDefinition`) gives two edges and their distances → `face_offsets` first, on a cylindrical face one face and a distance from it → `cylinder_offset` first, unless the hole they give does not lie where the item's state has its hole (points round the inside of its wall in the state's material) while the point's does: then after the point; a tapped hole's modelled thread is checked against the thread's own state (the hole's last); without a position, the holes the history shows (tried after the decoded definitions) |
| `Joint` | `joint` | in the component its occurrence paths start in (`_f3d.context_component`); `occurrenceOne` → `a`, `occurrenceTwo` → `b` (`_f3d.path` of occurrence objects → occurrence uids, occurrences of components of other documents included: they are occurrences of empty components; a level inside one leaves the joint out); each side's stored frame (`_f3d.frames`, else `geometryOrOrigin*`) on geometry of the side's component that gives it (a joint origin, construction geometry, a circular edge, a planar face or a face of revolution, with a `frame_override` for the rest; on a component of another document its `"origin"`), else a fixed plane; `jointMotion` → `kind` (`slide_axis` by the motion's slot), the values the motions have where the file places the occurrences (from the frames: a joint that cannot hold there is not added), `rotationLimits` → `rz`'s and `slideLimits` → the slide's `limits` where they hold those values (else left out), the values → `position` where the rest value is another; `_f3d.opposed` → `flip`, `angle` → `angle`, `offset` → `offset` (an offset the file stores rounded takes the placements' value), `offsetX`/`offsetY` move `b`'s origin. Kept only where every occurrence stays where it was or goes where the file places it after the item or at the end of its timeline (the occurrences' `_f3d.placements`, else its last captured position, else its stored transform); else an `as_built_joint` of the placements with a warning ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#joints)) |
| `AsBuiltJoint` | `as_built_joint` | `occurrenceOne`/`Two` → `a`/`b`, `relative` from the placements at its point of the timeline (`_f3d.placements` checked against them, a warning where they differ), `jointMotion` → `kind`, its motion frame `origin` the recorded frame (on geometry of `b`'s component, else of `a`'s, else fixed on `b`), its limits where the recorded placement is the file's and they hold 0 (a rest value other than 0 → `position` 0) |
| `RigidGroup` (an as-built joint of motion type 11) | `rigid_group` | `occurrences` → the occurrences of its component they are or are in (members below the top level and inside components of other documents move with them); with the component's own geometry among them, rigid `as_built_joint`s of each to it |
| `JointOrigin` | `joint_origin` | in the owning component: `geometry` → geometry that gives the frame before `angle` and `offsetZ` (`"origin"` for the component's origin point, a face or edge, else a fixed plane), `angle` → `angle`, `offsetZ` → `offset`; checked against the file's frame, else that frame fixed |
| `GroundOccurrence` | | `occurrence` → the occurrence is grounded; with `isGrounded` false (an unground item) it is freed again: an occurrence ends grounded where its last ground item grounds it |
| `Snapshot` (captured position) | `capture_position` | one per component whose occurrences it places: `positions[]` (`occurrence` paths from the item's component, `transform` there; for a captured position of joints' values, the occurrences whose `_f3d.placements` name it) → each occurrence at its placement in its parent; positions inside components of other documents and of grounded occurrences are left out (`partial`) |
| `GeometricRelationship` | `constraint_set` | in the component its rows' paths start in, a row per decoded constraint (`rows[]`): side two → `a`, side one → `b` (a point or an axis on a plane: it → `a`, the plane → `b`); each frame (`_f3d.frames`) on geometry of the component the path ends in that gives its plane, axis, circle or point (nearest the picked point first), else fixed geometry with the frame; on a component of another document fixed geometry there; two planes, a plane and a circle, a point or an axis on a plane, two axes → `align`, two circles → `insert`, a centring → `center` (`a`, `a2`, `b`, `b2`), an angle → `angle`; `flip` and the sign of `offset` (the parameter, negated where MitCad's normal is the other way) from the references where the file places the occurrences; a side inside a component of another document whose document is not linked goes on that component's occurrence in this design, its frame moved by where the file places the side's own occurrence inside it (the placement kept with its faces and edges, `_f3d.context`); rows that do not hold there, sides inside components of other documents without that placement and circles on components of other documents are left out with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#assembly-relationships)) |
| `TangentRelationship` | `constraint_set` | one `tangent` row between the planar, cylindrical or spherical faces the file's points lie on (`flip` where they touch inside); else left out with the reason |
| Items the stream decoder names by their class only (`ComponentInsert`, `Group`, `FlangeFeature`, ...) | | those without geometry are skipped with what they are, the others are not translated (fallback) with the reason ([core/import/docs/f3d-components.md](../../../import/docs/f3d-components.md#items-without-a-translation)) |

#### Import and export > .solidcraft import > Offset outlines in SolidCraft sketches

A sketch's offsets come in as `offsets` records of the sketch
definition, their distance the file's parameter. An offset outline whose
corner roles the file lists (`topology`, none retired) is read as an
offset like any other, so a closed outline of lines and arcs offset
around a shape is an `offsets` record whose `results` are the roles'
curves; an outline that lost a corner arc at its distance stays left out
with the reason. A feature's profile selected by an offset's outline
(`offset_boundaries`) is the sketch region that outline bounds (the
smallest region whose outer loop holds all its curves). A sketch that
the solver refuses with its offset records is made again with the
offsets left out and the rest of its relations kept, the reason in its
record. What maps to what: `core/import-solidcraft/docs/solidcraft.md`
(Sketch offsets). Code: `core/import-solidcraft/src/sketch_offsets.rs`,
`sketch.rs` (`profiles`, the retry in `sketch`).

### Point clouds > Survey point clouds

| Command | Fields | Result |
|---|---|---|
| `extract_contours` | `name` (the cloud), `interval` (mm, more than zero), `cell` (mm, more than zero), `base` (mm, 0), `tolerance` (mm; a quarter of the cell), `boundary` (a polygon of `[x, y]` in the design's XY plane, mm) or `profiles` (`[{"sketch", "region"}]`, [sketch profiles](#boundaries-of-sketch-profiles)); the whole cloud without either | `sketches` (`sketch`, `elevation_mm`), `lines`, `segments`, `low_mm`, `high_mm`, `points` (read in the grid), `cells`, `filled`. One undo step `Extract Contours` for all |

| Query | Fields | Result |
|---|---|---|
| `terrain_volume` | `name` (the cloud), `cell` (mm), `datum` (mm, 0), `boundary` or `profiles` (as `extract_contours`'s) | `above_mm3` (cut: heights above the datum times the cell's area), `below_mm3` (fill), `net_mm3`, `area_mm2`, `cells`, `empty_cells` (inside the boundary without a height, left out), `filled_cells`, `low_mm`, `high_mm`, `points`, `name` |

### CAM: turning on a lathe > Lathe setups

- **`lathe`** (cleared by null; `changes.lathe` of `cam_setup_edit`
  replaces the lathe values as a whole):
  - `stock_bore`: a diameter, a tube or a drilled hole;
  - `stock_diameter` and `stock_length` (with `around_bodies` only): a
    bar of that size, the diameter in place of `side`, the length from the
    stock's face, `top` in front of the part's face, towards the chuck in
    place of `bottom`; each the margin when left out. A bar thinner than
    the part, or shorter than the part and `top`, is refused in words;
  - `change_diameter`, `change_z`: the tool change position (50 mm clear
    of the stock when left out);
  - `origin_z`: the Z of the work zero's place (above);
  - `program_number` (O1000);
  - `chuck_gap`: how far the jaws are behind the stock's back, for the
    lathe check;
  - `spun_target` (true: the turned profile is the bodies spun about the
    axis, [The spun target](#the-spun-target));
  - `reverse_z` (true: [CAM: Reverse Z on a lathe setup](#cam-reverse-z-on-a-lathe-setup));
  - `profiles`: points profiles ([CAM: points profiles for turning](#cam-points-profiles-for-turning));
  - `manual_code`: blocks of G-code of the user's own
    ([CAM: manual G-code](#cam-manual-g-code));
  - `hand_over`: the hand-over to the sub-spindle
    ([Handing the part over to the sub-spindle](#handing-the-part-over-to-the-sub-spindle)).

### CAM: points profiles for turning > Editing points profiles

- **Deleting** a profile is a `cam_setup_edit` whose `lathe` leaves it out
  of `profiles`. A profile in use stays: when operations of the setup
  follow it (`turning.profile`), the edit is refused before anything
  changes, naming the profile and every such operation: "Turn Roughing 1
  and Turn Finishing 1 follow the points profile Pin: change their
  Geometry first."; with one operation "Turn Finishing 1 follows the
  points profile Pin: change its Geometry first." Any edit that drops the
  profile is checked so, also one that clears `lathe`. Once no operation
  follows it (their Geometry changed, or the operations deleted first),
  the profile goes.

## Cell Grid

- **The field**: `profiles`, regions of one sketch (a planar one: a sketch
  on a curved face is refused as in Revolve). Their distinct loops nest: a
  point is in the field when an odd number of them encloses it, so an
  outer loop is a field, a loop inside it a keep-out (a region's hole, a
  boss, a screw hole, a label) and a loop inside that a field again. A
  region and the region filling its hole picked together are the same
  field as the first alone (the hole's loop and the filling region's
  outline are one loop). Lines are exact; arcs, circles, ellipses and
  splines are followed within 0.0001 mm, every clearance measured with
  the curve's bulge past its chord, so that a cell never comes closer
  than asked.

## Living Hinge

| Field | |
|---|---|
| `profiles` | The area: regions of one planar sketch, read as [Cell Grid](#cell-grid)'s field: a loop inside a profile is kept clear, profiles side by side are one area. |
| `slit_length`, `slit_width` | A slit from tip to tip, and its width, > 0; its ends are round. |
| `gap` | The material between two slits of a row, > 0. |
| `pitch` | Between the centre lines of two rows, more than `slit_width`. |
| `through_all`, `depth` | Through every target, both ways from the sketch, or a depth > 0. |
| `direction` | Which way a depth goes: `negative` (default, into the face a sketch lies on), `positive` (along the sketch's normal) or `symmetric` (the depth to each side). |
| `angle` | The slits' direction from the sketch's x axis; default 0. The plate bends about lines along the slits. (The panel gives the direction of the area's longer side.) |
| `anchor` | A point (as Cell Grid's `anchor`) a slit's middle sits on, projected onto the sketch's plane; none: the slits are centred on the area. |
| `edge_slits` | What happens at the plate's own edge, below: `run_out` (default), `shorten`, `whole`. |
| `margin` | The least material between a slit and the area's edges, the loops kept clear and the plate's edge where no slit runs out, mm, from 0 (default). |
| `targets` | The bodies cut; none: every body the slits reach. A target they do not reach is a warning. |

## Deleting Build operations

- `delete`: what goes, in the order it is deleted; `kind` is `component`,
  `member` (a Build part), `body`, `feature` or `operation`, and a frame along
  sketch lines has `profiles`, how many. `with` is the
  place in this list of another that takes it along: it is not deleted a
  second time.
