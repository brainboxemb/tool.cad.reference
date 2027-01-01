{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "section",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/section.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/section.json)

Section Analysis \> The section query and the shapes

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "plane": "xz",
  "query": "section"
}
```

## Native reference text

Section Analysis > The section query and the shapes

| Query | Fields | Result |
|---|---|---|
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `holes` (the faces' inner loops: one for each opening or passage the plane passes through, so a ring is 1 face with 1 hole), `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body)) |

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

### Sketch-wide behaviour > A sketch's curves in an IGES file

A wire path through a whole body, for wire EDM, laser engraving or a
cutting table, is a sketch on the cutting plane with a whole-body section
in it, written to a DXF or an IGES file:

2. The section of the whole body: `sketch.project` with `body` and
   `section` (no `source`; linked by default in the application), the
   application's Create › Project / Intersect › Intersect with the body
   picked in the Browser. Every curve where the plane cuts the body's
   faces goes into the sketch, outlines and the contours of holes alike,
   without picking edge by edge.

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

### Sketch commands > A projection's own point stays

`sketch.remove` of a curve takes its end and centre points that no other
curve uses, except a point a projection made for itself rather than as a
point of its own curves: a projected vertex or sketch point, or the point
where the sketch's plane crosses an edge (`section` of an edge). Curves a
later projection joined to that point (a body's or a face's section
through it) take only their own points when they go; the point stays with
its projection, as reference geometry. Listed in `items` itself, the
point goes.

## Airfoils in a sketch

- **`sketch` query**: `airfoils`, each with the ids above, `section` (the
  definition, each value its parameter's name), `values` (the same in mm,
  radians and shares), `parameters` (by field: `parameter`, `value`,
  `expression`) and `designation` (null for a profile that is no code's).
  The inner control points are marked `fitted`.

### Projections > Projecting a whole body

`sketch.project` with a `body` and neither `source` nor `section` gives the
outline of the whole body as it is seen along the sketch's normal, wherever
the sketch's plane lies (`Kernel::body_outline`,
`geometry/src/body_outline.cpp`):

```json
{"cmd": "sketch.project", "sketch": "F5", "body": "F2.b0", "linked": true}
```

- The curves are closed loops round what the body covers, and one round each
  opening that a line along the normal passes through without meeting the
  body. Steps, blind pockets, seams and edges between two covered places
  give no curve. A line, circle or ellipse that other edges cut into pieces
  is one curve, and no curve comes twice.

- Lines, circles and ellipses are exact, also of a round edge seen edge on
  (the line it covers) or at an angle. The outline of a curved face is the
  one [Projecting a curved face](#projecting-a-curved-face) gives.

- `linked`, `keep_source`, `construction`, `occurrence`, `context`,
  `position` and `unlink_if_moved` as for a face. Link to Assembly
  (`assembly_link`) is refused: it takes faces, edges and vertices.

- One record in the sketch's `projections` (without a link and with
  `keep_source`, `unlinked_projections`): `"source": {"whole_body": true}`
  with the projection's `"body"`. Every evaluation works out the outline
  again from the body where it is then, and each entity follows the curve
  most like it. A curve that the outline gains later is not added: Project
  Again adds it.

- A surface body is taken too. Refused in words: a body that covers nothing
  because it is a surface seen edge on, a mesh body, and an outline that does
  not close.

- A 3D sketch's Convert does not keep such a projection linked.

### Projections > Section curves in sketches

`sketch.project` with `"section": true` adds the curves where the sketch's
plane cuts a face (`source`, a face name; every face of a name without
`#k`) instead of the face's projected boundary:

- Refused: a vertex (`a section's source is a face, an edge or a body`); a
  face or edge that is not before the sketch or that the plane does not cut
  (`the sketch's plane does not cut it (or nothing named so is before the
  sketch)`); a body the plane does not cut (`the sketch's plane does not
  cut the body`); `sketch.project` without `source` and without `body`
  (`needs a source`). A `body` without `source` and without `section` is
  [projected whole](#projecting-a-whole-body).

### Projections > Projections of a part of an edge

- Only with an edge source: not with `section` or `outline`. A projection
  with a part is not followed onto an edge that took its source's place and
  is no curve a 3D sketch keeps linked.

### Projections > Projecting an open edge of a surface body

An open edge of a surface body (an edge of one face only, a free edge) has
no topological name, so a projection keeps it as a Blend Curve end does: by
its opening and a point on it. `source` of `sketch.project` may be the free
edge in the form a Blend Curve end and a Composite Curve pick keep:

- `linked`, `keep_source`, `construction`, `occurrence` and `context` as
  for a named edge. Not as a section (`section`), not in a saved Position
  (`position`) and not with Link to Assembly: refused in words.

### Projections > Projected curves as construction geometry

- Every source takes it: body edges, faces and vertices, curves and points
  of earlier sketches, a whole sketch, an Intersection Curve, and sections
  (`section`). Points stay points (no construction flag); a pick of a point
  alone gives a projected point.

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `plane_geometry` (in the plane, `out_of_plane` and `section`) lists the
  geometry where the design shows it, and its key follows.

#### Feature definitions > construction_plane, construction_axis, construction_point > Construction planes, axes and points as sketch references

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

## Measure

The distance between an extrusion's end face and a datum plane, and the
area of the end face:

- `Document::analysis(query, json)` (C++ `analysis`) answers `measure`,
  `properties`, `interference`, `section`, `compare_step` and `datums` as
  text (`mitcad-cli`) or pretty JSON.

### Measure > Selections by names and as entities

They take what an agent has at hand without looking up ids first, and
every refusal names the values that would be taken (`api::analysis`
`resolve_selection`, `occurrence_path`, `selection_transform`):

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
  query lists them`. [Measurement objects](#measurement-objects)' picks
  are placed by the same code and refused with the same texts, and a
  body of Section Analysis's shapes (`section`, `clip`) given an occurrence
  that does not own it lists the paths that do.

### Physical Properties > How volumes and areas are computed

Every volume, area, centre of mass, mass and inertia a query gives comes
from one integration of the body's faces in the geometry facade (the
analysis library's `volume_properties` and `surface_properties`): the
`bodies` and `instances` queries' `volume`, `area` and `center`,
`properties` (Physical Properties: `volume`, `area`, `mass`,
`center_of_mass`, `inertia`), `measure`'s `volume` and `area`,
`section`'s `area`, `interference`'s `volume`, the BOM's and the reports'
masses and volumes, the print estimates ([Print
analysis](printing.md#print-analysis) and the Make tab's), the design
checks (`"volume"`, `"area"`) and the imports' reports. So the same body
gives the same value everywhere.

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |

## Section Analysis

- The `analyses` query gives each section its `section`: {`origin`,
  `normal`} (the plane in design coordinates at the marker, offset, angle
  and flip applied; the origin is the plane's origin, see [References to
  geometry](core.md#references-to-geometry)), or `error` when the plane
  (or the axis) cannot be found there (a face of a body that is gone or
  rolled back).

### Section Analysis > The section query and the shapes

By default the `section` query and the `section`/`clip` shapes work in
component-local coordinates. With `world:true`, the `section` query
resolves its plane in design coordinates and measures each visible
occurrence separately; entries also include `occurrence` (UID path) and
`component`. Repeated bodies contribute once per visible occurrence.
Resolve an ambiguous plane reference with `section_plane` first and pass
its fixed `origin`/`normal` to this query. A section `plane` is a plane
reference; a section's `area` is integrated as [How volumes and areas are
computed](#how-volumes-and-areas-are-computed) says. `Document::analysis`
answers it as text (`mitcad-cli`) or pretty JSON.

`analysis_shape(request)` returns a shape handle for display, null when
there is none:

| `shape` | Fields | Shape |
|---|---|---|
| `datum` | `uid` (`F3`, `xy`), `size` (default 100) | a square face, an edge or a vertex |
| `section` | `plane`, `body`, `occurrence` (optional), `curves` (default false) | the section faces, or curves |
| `clip` | `plane`, `body`, `occurrence` (optional) | the body without the half-space on the plane's normal side; what is left of its faces, edges and vertices keeps the body's names (picks on the clipped view refer to the body), faces on the plane stay whole, and the caps have no names. A body the plane does not reach is not cut: one behind the plane (touching it at most) is the body's own shape, one wholly on the normal side an empty compound |
| `interference` | `a`, `b` (each a body uid, its component's only placement, or `{"body", "occurrence"}`) | their overlap where the design places them, in the design's coordinates ([Interference](#interference)); with `"threads": true` what is left of it without the overlap of [mating threads](#interference-of-threaded-joints) |

The `section` and `clip` shape requests accept an optional `occurrence`
UID path for the **body**. When supplied, their input plane is in design
coordinates and is transformed into that occurrence's local coordinates.
The returned shape remains local: display it using the body's original
placement. The path must own the body; one that does not is refused with
the paths that do ([Selections by names and as
entities](#selections-by-names-and-as-entities)). This gives every
displayed component the same physical cutting plane without applying
placement twice.

Mesh bodies (triangles without surfaces, from STL, OBJ and the meshes of
imported models) are sectioned and clipped triangle by triangle: the
`section` edges are one straight edge per triangle the plane crosses (an
edge of triangles lying in the plane counts once), and it has faces and
an area only when the mesh is closed. The `clip` shape keeps the
triangles behind the plane, cut along it, with the section faces as
planar caps when the mesh is closed; when the plane removes nothing it is
the body itself. A body that mixes mesh faces with faces on surfaces is
an error.

When the kernel cannot intersect the plane with a face it crosses, the
`section` query and shape fail with `the section could not be computed:
the plane could not be intersected with one of the faces` instead of
giving a section without that face's curve (its faces and area wrong or
missing). A failed intersection with a face the plane only touches, or
does not reach within the face's own boundary, changes nothing. The
`clip` shape tries its next way of cutting then, as when a boolean fails,
and is an error when none works. It does the same when a cut reports
nothing but leaves material beyond the plane (`the cut left material
beyond the plane`): the body is never given back whole as its clip.

### Section Analysis > Section Analysis of many bodies

The bodies' booleans run on all cores (OCCT's thread pool, each body one
operation of `geometry::run_operation`, so a crash inside OCCT is that
body's error), and so do the sections of the `section` query with
`world:true` (`Kernel::clip_all` and `Kernel::section_all`, whose defaults
take one body after another). A body the plane does not reach needs no
boolean: its kept bounding box tells the bridge
(`core/cpp/bridge/analysis.cpp`) that the clip keeps or removes it whole,
or that the plane passes it farther than the body's tolerances, which
gives an empty section.

### Section Analysis > Section Analysis off the UI thread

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

### Section Analysis > Section Analysis past every body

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

### Queries > welds

A row's `status` is `ok`, `error` (with the `error` a person reads),
`suppressed` or `rolled_back`; a weld not built has no joints, length,
volume or mass. `length` is the welds' total length along their joint
edges (mm, spots 0), `section` the bead's section (mm², a spot's nugget's
round section), `volume` the filler metal's (mm³: a solid bead's as the
kernel measures it, a cosmetic one's its section along its length and round
its corners; spot and stake welds lay none), `mass` the filler's (kg) of
the density of the first part's material (steel when it has none),
`all_around` whether the joint edges close a loop, with no gap along them. A
fillet that leaves places of its joint out
([below](#fillet-welds-leaving-a-flat-out)) has them as `gaps`,
each its `length` along the edge (mm) and its middle `at`; they are in no
length, volume or mass. A fillet's row has its
second leg `leg2` and its `penetration` (also where the definition leaves
them out), its `root_gap` where it has one, its `bevel_height` and
`gap_height` where the definition has them and, when built, the `corner` it lies in (degrees between the
parts' faces); a groove's its bevel angles `bevel1` and `bevel2`, their sum
`angle` (degrees), its root gaps `root_gap1` and `root_gap2` on the two
sides of the joint and their sum `root_gap` (mm) and its `cap_overlap` where
the definition has it. Either has `gap_depth`, `contour` and `contour_height`
where the definition has them, and `fill_gap` when it is `false`. An intermittent weld has
its `weld_length`
and `pitch`, a spot weld's its `pitch`.

## Fillet welds round curved faces

A [fillet weld](#weld) whose parts' faces are curved, such as a branch
pipe welded round its seam on a main pipe, follows the faces themselves:

- **Cosmetic and the totals.** A cosmetic bead draws the two toes through
  the laid sections and closes its ends with the section there, but where
  the weld goes on along another such edge of the loop. Its volume is each
  two neighbouring sections' mean area along the way between their
  centroids, and the row's `section` the sections' mean area along the
  edge; a solid bead's volume is the kernel's, as before. `length` is the
  edges' lengths, as before.

### Wing: a solid panel from two airfoils > A wing of several sections

| `op` | Other fields | What it does |
|---|---|---|
| `add` | | a section outside the last one, with its span, chord and angles; its profile follows the last one's, its chord distribution is linear |
| `insert` | `section` | a section before it: its panel is parted in the middle, the shape stays |
| `split` | `section`, `at_ratio` (left out: 50 %) | the panel in two at that share of its span from its inner end; the shape stays. `section` stays the outer part, the new section is the inner one |
| `remove` | `section` | takes it away; the sections outside it move in. The next one takes over the airfoil and the chord it followed |
| `duplicate` | `section` | a copy after it, with values of its own |
| `rename` | `section` (also `root`), `name`, `station_name` | the names; an empty one brings the automatic name back |
| `move` | `section`, `to` | its place in the order, 0 next to the root; every section keeps its airfoil and its chord |
| `copy_profile` | `section`, `from` (a section or `root`) | an airfoil of its own with the values of that station's |
| `reset_profile` | `section`, `profile` (`previous` or `root`) | follows that station's airfoil again |

The answer has `section`, the one to go on with (the new one of `add`,
`insert`, `split` and `duplicate`, the neighbor of a removed one, else the one
edited), and `parameters`, `user_parameters`, `notes` and `warnings` as
`edit_feature` has them. An edit that the wing cannot have (the last section
removed, a split at 0 %, a field the edit does not take) is refused in words,
and the design stays as it was.

| Query | Fields | Answer |
|---|---|---|
| `wing_sections` | `def` (a definition not made yet, with its expressions) or `uid`, and the fields of `edit_wing_sections` | `def`, the definition after the edit, and `section`. What did not change is as it was given. With both, `uid` is the wing that `def` edits. Nothing changes in the design |
| `wing_info` | `uid` or `def`, or both as above | the numbers and lines below; for values that make no wing only `error`, a sentence, with `error_detail` and `places` where there are some |

### Wing Structure: ribs and spars > Spars and their openings

| Field | Meaning |
|---|---|
| `id`, `name` | `s1` to `s499`, each once; the name is its body's, left out: Spar |
| `section` | `rod` (`diameter`), `tube` (`diameter`, `wall`), `rectangle` (`width` along the chord, `height`), `square_tube` (`width`, `wall`), `rectangular_tube` (`width`, `height`, `wall`), `upper_cap` and `lower_cap` (`width`, `thickness`, against the inside of the wing's surface) or `web` (`thickness`, `lower_margin`, `upper_margin`) |
| `start`, `end` | `panel`, with `at_ratio` or `at_distance` from its inner end, and `chord_ratio` or `chord_distance` from the leading edge |
| `vertical` | `reference` (`middle`, left out: halfway between the surfaces; `chord`, `camber`, `upper` or `lower`) and `offset`, upwards |
| `rotation_angle` | the section's, about the axis |
| `path` | `{"type": "straight"}` (left out), `per_panel` (a straight body in every panel), `follow` (one bent at the sections; `follow_sweep`, `follow_dihedral` and `follow_twist` false let go of one) or `custom` with `curves`, a [sweep's path](sweeps-surfaces.md) |
| `clearance` | the opening's, on every side; the spar keeps its size. Left out: 0 |
| `cutout` | `{"type": "hole"}` (left out), `slot_above`, `slot_below`, `recess_upper`, `recess_lower` or `none` |
| `material` | a material's id |

### Wing Structure: ribs and spars > What does not fit

- `spars`: `id`, `name`, `material`, `section` (the nominal sizes), `cutout`,
  `clearance`, `opening` (the sizes with the clearance on both sides) and
  `members`, its bodies: `key`, `name`, `body`, `uid`, `mirrored`, `panel` and
  `axis` (a line);

#### Wing edges, skins, joints > Edge stock

| Field of `edges[]` | Meaning |
|---|---|
| `id`, `name` | `e1` to `e499`, each once; left out: Leading Edge or Trailing Edge |
| `side` | `leading` or `trailing` |
| `section` | `fitted` (`width`, `end_width`: the wing's own front or rear part), `triangular` (the same at the trailing edge), `rectangle` (`width` along the chord, `height`), `round` (`diameter`) or `sketch` (`profile`: a closed profile with its origin at the edge, x into the wing and y up) |
| `start`, `end` | over which part of the span |
| `clearance` | between the stock and the ribs; left out: 0 |
| `machining_allowance` | left on every side of the blank it is cut from; the finished part and the ribs do not change. Left out: 0 |
| `material`, `grain` | a material's id; `span` (left out), `chord` or `diagonal` |

#### Wing edges, skins, joints > Joints

| Field of `joints[]` | Meaning |
|---|---|
| `id`, `name` | `j1` to `j499`; left out: Joiner |
| `at` | `root`, or the section at whose outer end the wing comes apart |
| `form` | `straight` (left out) or `angled`: bent at the joint, along each panel |
| `section` | `rod`, `tube`, `rectangle`, `square_tube` or `rectangular_tube`, as a spar's |
| `chord_ratio` or `chord_distance`, `vertical` | where it is in the wing's section, as a spar's |
| `inner_depth`, `outer_depth` | how far it goes into the side nearer the root and the other one, along itself |
| `minimum_depth` | what it goes in at least; left out: one and a half times its height |
| `clearance` | round it in its sockets |
| `sleeve_wall` | the wall of a tube round it in each side; left out: none |
| `pins` | more pins beside it: `id` (`x1` to `x8`), `chord_ratio` or `chord_distance`, `diameter`, `depth` into each side, `clearance` |
| `material`, `sleeve_material`, `pin_material` | materials' ids |

## Propeller: a hub and equal blades

A **station**:

| Field | Unit | Meaning |
|---|---|---|
| `id` | | `s1`, `s2`, …: what the station's parameters are named after (`stations[s4].chord`). It stays through every edit; a station sent without one gets the next free number |
| `name` | | what messages and the panel call it |
| `radius` or `radius_ratio` | length, or share of the outer radius | from the shaft's axis: one of the two. A share moves with the diameter, a radius stays |
| `section` | | `circle` with `diameter`; `ellipse` with `chord` and `thickness`; `airfoil` with `chord` and optionally a `profile` of its own; `plate` with `chord`, `thickness` and optionally `camber_ratio` (left out: flat) at `camber_position_ratio` of the chord (left out: 0.5) |
| `blade_angle` | angle | without a `pitch`, of every station that is not a circle; less than 90° either way |
| `sweep` | length | how far the section lies behind the blade's straight axis in the plane of rotation, against the way the blade moves; negative: ahead. Left out: 0 |
| `lean` | length | how far it lies along the shaft, the way the propeller pulls; negative: the other way. Left out: 0 |

### Propeller: a hub and equal blades > Station commands

| Command | Fields | Result |
|---|---|---|
| `add_propeller_station` | `station` as in the definition; what it leaves out of `section` (with its `sweep` and `lean`) and `blade_angle` is what the blade has at its radius, or what the station `like` has, as values of its own | `station` (its id), `index`, `parameters` |
| `edit_propeller_station` | `station` (an id), `changes`: `name`, `radius` or `radius_ratio` (one takes the other's place), `section` (its fields that change, or a whole one of another type), `blade_angle`, `sweep`, `lean`; null takes a field away | `parameters` |
| `remove_propeller_stations` | `stations`, ids | `parameters` |

### Feature definitions > pipe

- `section`: `circular` (default), `square` or `triangular`
  (equilateral); `size` is the circle's diameter, the square's side or
  the triangle's height (the volumes of the `.f3d` variant models). The
  section is at right angles to the path at its start; a square's sides
  follow the path's plane, a triangle's corner points along the plane's
  normal (along the normal of a straight path) and the path runs through
  the middle of the triangle's height.

### Feature definitions > coil

- `section`: `circular`, `square`, `triangular_external` (a corner
  pointing out) or `triangular_internal`; `section_size` the diameter of
  the circle, the side of the square or the height of the triangle (its
  radial extent). `section_position`: `inside`, `on_center` (default) or
  `outside` the diameter: the section's radial extent touches the
  diameter from inside, is centred on it, or touches it from outside. The
  section lies in the plane through the axis and moves by a screw motion
  (the helix's; the volumes of the `.f3d` variant models), so the volume
  is the section's area times the path of its centroid.

## Loft sections matched at their corners

Where the kernel's matching fails and a section has no corner to match, the
loft is refused: `the first profile and the second profile could not be
matched with each other; add matching points to say which places on them
meet, or choose profiles of a more similar shape` (`section` for a surface).

### Feature definitions > fillet

- `section` (G2 only): `quintic` (default, the shape above, left out when
  written) or `two_span`, the cross-section of the G2 roundings stored in
  `.f3d` designs ([The two-span G2 cross-section](#the-two-span-g2-cross-section)).
  Without curvature continuity a `section` is refused (`a fillet's
  cross-section shape is taken only with curvature continuity`).

#### Feature definitions > fillet > The two-span G2 cross-section

- A fillet set with `"continuity": "curvature"` takes `"section"`:
  `quintic` (default, MitCad's own shape, left out when written) or
  `two_span`, the cross-section of the G2 roundings stored in `.f3d`
  designs: a B-spline of degree 4 with the knots 0, 0.5 and 1 (two quartic
  spans, C3 where they meet) whose inner poles at each end lie on the
  face's tangent at `f` = weight × turn / 8 and at 1/4 + 5/3 `f` (at most
  0.95) of the way from the contact point to the corner the tangents meet
  in, turn the angle the faces' tangents turn through (a quarter turn at
  a right angle edge), the second moved off the tangent so that the curve
  takes on the face's curvature. At weight 1 on a right angle edge
  between planes it removes 0.1682 r² of the cross-section where the
  quintic removes 0.1365 r² and a circle 0.2146 r² (the stored roundings'
  poles to 1e-15 at weights 1 and 2; other angles and curved faces follow
  the same rule, not measured against stored roundings). A `section`
  without curvature continuity is refused in words. The Fillet panel has
  no input for it and keeps the one a set was loaded with.

#### Assembly poses and positions > Positions of an assembly > Projections in a Position

- **Project in a Position:** `sketch.project` with `position` (Project,
  with the Position picked beside the source) projects an edge, a face or
  a vertex of another component's body, picked with `occurrence` (and
  `context`), or with `section` its section, seen where the Position
  places both occurrences and as it makes the body. Always linked; the
  projection's `link` keeps the Position's id (`{"source", "target",
  "position"}`), so another projection of the same edge in another
  Position is a curve of its own. Refused for another sketch's curves,
  construction planes, axes and points, intersection curves, geometry of
  the sketch's own component and together with `assembly_link`. Its
  Position is picked again with
  [`set_projection_position`](#positions-of-an-assembly).

### Flex items > The Flex feature: flex

- `item`: the item itself, a copy of a [Flex type](#flex-types) or one
  written here; the design keeps it whole, so it opens the same without
  the library:
  - `name`;
  - `section`: `{"type": "round", "diameter": d}`, `{"type":
    "rectangular", "width": w, "height": h, "corner_radius": r}`
    (`corner_radius` 0 when left out, at most half the smaller side) or
    `{"type": "outline", "loops": [[<segment>, …], …]}`: closed loops of
    curves in section coordinates (millimetres; the first loop the
    outside, the others holes; segments as a sketch profile's: `line`,
    `arc`, `circle`, `ellipse`, `ellipse_arc`, `bspline`). **Section
    coordinates:** the origin is on the route, `x` is the section's width
    (it lies along the surface the item rests on), `y` its height, away
    from that surface; the route's direction is `x × y`. A rectangle is
    centred on the route; an outline lies where it is drawn, and rests on
    the surface with its lowest point (its least `y`);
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
    "version": n}` where the copy came from; left out for an item
    written in the design.

- `profile`: `{"sketch": "F4", "region": "r{…}"}`, a closed region of a
  sketch before the feature as the section instead of the item's
  `section`, followed when the sketch changes. The sketch's own
  coordinates are the section coordinates above (its origin on the
  route, its y axis away from the surface); where the sketch lies in the
  model does not matter. Saved as a type, its loops become an `outline`.

## Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `add_drawing` | `component` (uid or name; the root when left out), `name` (the next free `Drawing<n>`); the first sheet's `size`, `orientation`, `projection`, `title_block`, `units`, `annotations` ([A sheet's setup](#a-sheets-setup)) and `template` (its `size`, `projection`, `standard` and `dimension_color` when they are not given, [Drawing templates and revisions](#drawing-templates-and-revisions)); the drawing's `decimals`, `text_height`, `standard` and `dimension_color` ([Drawing settings](#drawing-settings)); `layout` (instead of an empty sheet: `export_drawing`'s fields without `path` and `format`, laid out as the export lays them out, its views placed by the layout's own projection; the root's drawings only; [Exporting drawings](#exporting-drawings)) | `drawing`, `name`, `component`, `sheets` (how many), `warnings`; undo step `Add Drawing1` |
| `edit_drawing` | `drawing`, `name`, and the drawing's settings ([Drawing settings](#drawing-settings)): `decimals`, `text_height`, `standard`, `center_pattern`, `center_reach`, `letter_gap`, `sections_along_line`, `drag_box`, `extension_gap`, `decimal_separator`, `grid`, `snap_grid`, `label_height`, `paper_units`, `line_widths` with `thin_width`, `thick_width` and `extra_thick_width`, `length_display`, `fraction_precision`, `dimension_color`; a cut sheet takes its `name` only | `drawing`; undo step `Rename Drawing1` (a name alone) or `Edit Drawing1` |
| `delete_drawing` | `drawing` (a drawing or a cut sheet) | `drawing`; undo step `Delete Drawing1` |
| `add_drawing_sheet` | `drawing`, `sheet` (where it goes, from 0; the end when left out), `name` (the next free `Sheet<n>`), and the sheet's `size`, `orientation`, `scale` ([The sheet's own scale](#the-sheets-own-scale)), `projection`, `title_block`, `units`, `annotations` and `template`; what is left out is the last sheet's (its template and its title block's values too; not its views, linked views, text notes and what is drawn on it) | `drawing`, `sheet`; undo step `Add Sheet2 to Drawing1` |
| `delete_drawing_sheet` | `drawing`, `sheet`; refused for a drawing's last sheet | `drawing`, and `deleted`: the views on other sheets that came from the sheet's views and go with them, left out when there are none; undo step `Delete Sheet2 of Drawing1` |
| `add_drawing_view` | `drawing`, `sheet` (0), `type` (`base`, `projected`, `section`, `detail`, `auxiliary`) and the fields of its type ([Views](#views)): a base view's `direction`, `camera`, `subject`, `frame`, `explode`; `parent` of the others; a projected view's `side` and `inherit_breaks`; an auxiliary view's `edge`; a section's `line` or `path` with `cut`, `flip`, `bounded`, `section_type`, `placement` and `hatch` ([Section views](#section-views)); a detail's `center` and `radius` ([Detail views](#detail-views)); `letter`; and for every view `at`, `scale`, `style`, `label`, `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols` and `on_grid`. Refused on a cut sheet | `drawing`, `sheet`, `view` (its id); undo step `Add view 3 to Drawing1` |
| `edit_drawing_view` | `drawing`, `view`, and what changes ([Views](#views)): `place` or `move`, `scale`, `style`, `label`, `label_offset`, `label_move`, `rotation`, `aligned`, `hidden`; a base view's `direction`, `camera`, `frame`, `subject`, `explode` and `warn_out_of_date`; a projected view's `side` and `inherit_breaks`; `letter`, `letter_move`, `letter_reset`; a section's `hatch`, `flip`, `bounded`, `depth` ([Section Depth](#section-depth)), `section_type`, `placement`, `line`, `path`, `cut`, `arrow_move` and `arrow_reset` ([Section views](#section-views)); a detail's `center` and `radius`; `breaks`, `add_break`, `edit_break` ([Breaks](#breaks)); `local_sections`, `add_local_section`, `edit_local_section`, `local_section_depth`, `remove_local_section` ([Local sections](#local-sections)); a Flat Pattern view's `bend_notes` and `flipped` ([Flat Pattern views](#flat-pattern-views)); `center_marks`, `retrieved_dimensions`, `model_annotations`, `thread_symbols`; `hide_placements`, `show_placements`, `in_views`, `hidden_placements` ([Bodies and components hidden in a view](#bodies-and-components-hidden-in-a-view)). A cut sheet's part takes `place`, `move` and `rotation` only, a linked drawing view `place`, `move`, `scale` and `hidden` only | `drawing`; undo step `Move view 3 of Drawing1` (a move alone) or `Edit view 3 of Drawing1` (other steps are named where their fields are described) |
| `delete_drawing_view` | `drawing`, `view`; on a cut sheet a part; a linked drawing view alone, its design untouched | `drawing`, `deleted`: the view and the views that come from it; undo step `Delete view 3 of Drawing1` |

## Views

**The view types** (`add_drawing_view`'s `type`, with `drawing`, `sheet`
(0) and the fields of its type):

| `type` | Fields when added | What it shows |
|---|---|---|
| `base` | `direction` (`front` (default, from -Y), `back`, `top` (+Z), `bottom`, `left`, `right` (+X), `iso` (front, right, above), `iso_top_left`, `iso_bottom_right`, `iso_bottom_left`; `{"toward_eye", "x_axis"}`; or `{"toward_eye", "up"}`: the application's camera), `subject`, `frame`, `camera`, `explode`, `at` (where its box's middle goes; the sheet's middle, moved right clear of the other views; a view placed for itself is moved on while it overlaps another, then the other way, never out of the sheet's area for views, and stays where it would go, overlapping, when there is no room), `scale` (`"fit"` or left out: the largest ISO 5455 scale at which it takes two fifths of the sheet at most each way) | the subject from that direction ([Base views](#base-views)) |
| `projected` | `parent`, `side` (`right`, `left`, `above`, `below`, or a corner `above_right`, …; from `at` when left out), `at` (where its box's middle goes; beside its parent, moved away from it clear of the other views, never back past it: with no room that way it stays beside its parent, overlapping), `inherit_breaks` | an orthographic view seen from that side of its parent (third angle) or from the opposite one (first angle); at a corner, the view from that corner (an isometric view of a standard one) ([Projected views](#projected-views)) |
| `auxiliary` | `parent`, `edge`, `at`, `flip`, `letter` | the parent looked at square to a straight edge picked on it, along the parent's plane ([Auxiliary views](#auxiliary-views)) |
| `section` | `parent`, `line` (two sheet points on the parent), `flip` (look the other way), `bounded` (false: the whole plane; true: limited to the line), `depth` (a section view's, model millimetres: only what lies within it behind the cut is shown; everything when left out, [Section Depth](#section-depth)), `section_type` (`view`: what lies in the plane and behind it; `cross_section`: only what lies in the plane), `placement` (`removed`; `revolved`: a cross-section turned onto its line on the parent, its `at` not used), `letter` (the next free: A, B, … without I, O, Q), `hatch` (true), `at` (where its box's middle goes; beside its parent on the side it is seen from in third angle, on the other side in first angle, clear of the other views, moved away from its parent only) | the parent's subject cut by the plane through the line and the parent's direction; what lies on the normal's side (left of the line as drawn, `flip`: right) goes and the view looks at the cut along -normal; the line, its arrows and letters are drawn on the parent ([Section views](#section-views)) |
| `detail` | `parent`, `center` (a sheet point on the parent), `radius` (sheet millimetres on the parent, 10), `letter`, `at` (where its centre goes; right of its parent, clear of the other views, moved away from its parent only) | what the parent shows inside the circle, projected in the detail's own style as its parent looks (a detail of a section cut by the section's plane), at twice the parent's scale unless given; the circle and its letter are drawn on the parent ([Detail views](#detail-views)) |

## Exporting drawings

| Field | Default | What |
|---|---|---|
| `path` | | the file; its extension (`.pdf`, `.svg`, `.dxf`, `.dwg`) gives the format |
| `format` | by the extension | `pdf`, `svg`, `dxf` or `dwg` |
| `bodies` | the shown bodies | uids or names; each where the design shows it (every placement of a component's body) |
| `sheet` | `A4` | `A4` … `A0` (ISO 216), `ANSI_A` … `ANSI_E` |
| `orientation` | `landscape` | or `portrait` |
| `scale` | `fit` | `fit`: the largest ISO 5455 scale (50:1 … 1:1000) at which the views fit ([The scale that fits the sheet](#the-scale-that-fits-the-sheet)); or `"1:2"`, `"2:1"`, a number (paper per model length) |
| `projection` | `third_angle` | or `first_angle` (ISO 5456-2) |
| `views` | `["front","top","right"]` | any of `front` (from -Y), `top` (from +Z), `right` (from +X), `iso` (from the front, right and above); Z is up |
| `section` | none | a section view: `{"analysis": "<Section Analysis>"}` (where it cuts) or `{"origin": [x,y,z], "normal": [x,y,z]}`; what lies on the normal's side goes, the view looks against the normal |
| `hidden_lines` | false | hidden edges dashed (not in the section views; the isometric view is laid out without them, [Hidden edges in isometric views](#hidden-edges-in-isometric-views)) |
| `tangent_edges` | false | edges between faces that meet smoothly, thin |
| `dimensions` | true | the width and height of each orthographic view, and one callout per hole size (`4x Ø6.6 THRU`, `CBORE Ø11 DEPTH 6.8`, a tapped hole by its thread; a thread along part of the wall with its own depth and the drill's size and depth on the line below, `M6x1 10` then `Ø4.92 15`) |
| `sketch_dimensions` | false | the distances, lengths, radii and diameters of the sketches whose plane faces a view square on, in that view; distances from a line and linear diameters only with a tolerance ([which kinds](sketch-constraints.md#tolerances-of-dimensions)) |
| `hole_table` | true | the holes each view shows end on, tagged per view (`A1`, `A2`, … `B1`), with X and Y from the view's lower left corner, size, depth and thread |
| `units` | the design's length unit | the unit of the values (`mm`, `in`, …), and of a DXF file's coordinates: the sheet in that unit of paper ([DXF units](import-export.md)); with `drawing` only the DXF file's unit (each sheet's own, else the design's, when left out) |
| `title` | `Untitled` | the design's name in the title block |
| `date` | today (UTC) | the date in the title block |
| `per_body` | false | a sheet per body: pages of one PDF, or SVG, DXF and DWG files `<name>-2.svg`, … |
| `exact` | true | exact edges; false: from a triangulation (quicker on large bodies). Some bodies are projected from a triangulation either way: [Exact and triangulated views](#exact-and-triangulated-views) |
| `drawing` | none | a drawing kept in the design (`D1` or its name, [Drawings in the design](#drawings-in-the-design)), written as it is: its sheets, views and title blocks; the fields above are then its own and refused, except `title` (where its sheets have none) and `units` (a DXF file's unit) |
| `sheet` | all | with `drawing`: one sheet's index (0 the first) |

## Section Depth

| `depth` | Set by | What it does |
|---|---|---|
| model millimetres | `add_drawing_view` (`section`) | the new section view shows what lies within it behind the cut |
| model millimetres | `edit_drawing_view` | sets it; one undo step, `Edit view 3 of Drawing1` |
| `{"leg": k, "to": [x, y]}` | `edit_drawing_view` | as far as the sheet point on the parent lies behind the plane of the cutting line's leg `k` (0 the first, and a straight line's only one): the depth line dragged |
| `null` | `edit_drawing_view` | removes it |

## Pages of the Notebook on drawings

- **Placed** with `add_drawing_annotation`: `type` `notebook_page`, `sheet`,
  `at` (the frame's upper left corner) and `notebook_page`: `page` (`N1`),
  `section` (a heading's words; left out: the whole page) and `size` (the
  frame's `[width, height]`, 10 to 10000 mm a side; left out: 90 by 60). It
  takes `height`, `style` and `color` as a text does, and no view, picks or
  `text`.

The `drawing` query's entry has `type` `notebook_page`, `label`, `box` (the
frame) and `notebook_page` with `page`, `section`, `size`, `name` and the
page's `headings`. Pasted into another design a page is refused, since that
design has another Notebook; a drawing copied there keeps the frame with a
warning.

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

## CAM: posts, machines and tool libraries

| Query | Fields | Result |
|---|---|---|
| `cam_post` | `setup`, `dialect` (another than the setup's), `units` (`millimetres`, `inches`), `operations` (ids of the setup's operations; all when left out: [CAM: Post Process of chosen operations](#cam-post-process-of-chosen-operations)), `after` (ids: the operations that run before them, when they are not the setup's earlier ones: [CAM: Split output by tool](#cam-split-output-by-tool)), `copies` (only these copies of the setup's toolpath patterns, numbered as Skipped Copies counts them; the others skipped for this post alone, the program named "<setup> - copy 3 only"; refused without a pattern, with none named or a number no pattern has), `check`, `write_anyway`, `resolution`, `max_nodes` ([CAM: the post gate](#cam-the-post-gate)) | `{text, extension, dialect, label, units}`: the setup's G-code, starting (after a tape mark) with four comment lines saying that MitCad CAM is highly experimental and the code is to be checked in a simulator and run with care before cutting, written even when comments are off; with a post of your own also `my_post: {name, version, base}`; `warnings` where a drill is larger than its holes (written anyway); `compare` and `record` ([CAM: a repeat post's changed lines](#cam-a-repeat-posts-changed-lines)); `selection` for some operations. Refused while an operation fails or the setup has no machine, or when MitCad does not write for the dialect (the setup's, else its machine's controller): "MitCad does not write G-code for that controller." ("lathe G-code" on a lathe); the refusals of a post of your own: [CAM: posts of your own](#cam-posts-of-your-own) |
| `cam_dialects` | | `dialects`: `[{id, label, extension}]`: the built-in milling dialects (`probes_work_zero: true` on one that probes the work zero when the setup asks: MillenniumOS), the turning dialects with `lathe: true`, then the design's posts of your own: `{id: "my:<id>", label (its name), extension, my_post: true, version}`, a turning post with `lathe: true`, one with `probe` lines with `probes_work_zero: true`, one that cannot be read with its `problem` in words |
| `cam_machines` | | `machines`: each with its `tools` and `used_by` (setup ids) |
| `cam_library` | `project` | `machines`: `[{library, id, name, controller, version, tools, path, in_design}]` of the user's library, the project's, then MitCad's example machines (`library` `examples`, `path` null, `in_design` the design's copy, if any); `posts`: `[{library, id, controller, name, version, lathe, path, in_design}]`; `folders`; `problems` |
| `cam_library_machine` | `library` (`user`, `project`, `examples`), `id`, `project` | `{library, id, version, path, machine: {id, machine, tools}}`: a library's machine whole (`path` null for an example) |
| `cam_tool_uses` | `machine` (the design's machine) | `{machine, uses: [{setup, setup_name, operation, name, tool, role (tool, rest_from), has_tool}], missing}`: the operations of the setups on it with the tool numbers they use; `missing` the numbers they use that no tool of the machine has (none for a machine the design does not keep) |
| `cam_tool_libraries` | `project` | `{libraries: [{library, id, name, version, path, tools: [{id, version, tool}]}], problems}`: the standard tool libraries of the user's folder and the project's |
| `cam_crib_changes` | `library`, `machine`, `project` | `{machine, version, tools: [{number, name, status (crib_only, up_to_date, library_changed, library_tool_gone), source, library_version, changes: [{field, now, then, own}]}]}` |
| `cam_default_tools` | `library`, `project`, `file` | `{tools: [{id, version, tool, changes, edited}]}`: what MitCad's default library `file` (`mitcad-turning-metric`, …) has that the copy in the library folder has not: tools added since it was copied, or deleted from it (`changes` null), and tools of a later version than the copy's (`changes` the fields that differ, `{field, now, then, own}`; `edited` whether the user changed the copy's tool: it is none that MitCad ever gave); none for any other library |
| `cam_crib_groups` | `library`, `project` | `{groups: [{tool, members: [{machine, machine_name, number, name, own}]}]}`: the library's cribs' tools not from a standard library (lathe tools left out) grouped by the same tool (kind and its values, diameter, shank, flute length, flutes and neck to a thousandth) of the same name (case and spaces aside), never two tools of one machine in a group; `tool` the library tool the group would make, `own` the fields a member would keep as its own |
| `cam_design_tool_changes` | `machine` (the design's), `project` | `{machine, crib: {library, id, version} or null, tools: [{number, name, status (same, crib_changed, not_in_crib), changes, used_by: [{operation, name, setup}]}]}` |
| `cam_cutting_calculate` | a tool's row: `tool` (as `cam_tool_put` takes it), `material`, `machine` (a design machine's id, or `{min_rpm, max_rpm, max_feed, max_feed_z, power_kw, rigidity}`); an operation's values: `setup`, `operation` (a new one when left out), `changes` (as `cam_operation_auto` takes them), `material` (the setup's `stock_material` when left out); a `material` is `{"material": "<id>"}`, an id, or a cutting group's word | `{spindle_rpm, feed, plunge_feed, stepdown, stepover, vc, chip_load, power_kw, notes, shop (true when a shop number was used), own_numbers (true when a number of the material's own was used, in `shop`'s place), material (its cutting group), material_id, material_name, cut}`, and for a tool `row: {material, spindle_rpm, feed, plunge_feed}` (its `material` the cutting group, or with `design_row: true` the id of a material with numbers of its own: a row of `design_cutting_data`; worked out with flood coolant for a full-width cut, so safe in every operation using the tool: the table's chip load, never raised for a light stepover), for an operation `changes` (`cutting`, and where it has them `stepover` and the whole `depths` with `step_down`, as `cam_operation_edit` takes them). The shop's numbers from the cutting data (`cam_cutting_data`'s `used`) replace the table's; an operation's own `coolant` slows steel and stainless (Mist 0.9, Air or Off 0.8, said in `notes`). Nothing is changed. Refused in words: a tool kind or operation it does not work out (slot, dovetail and lollipop mills, thread mills, counterbores, boring heads, probes, lathe tools and turning), no material, no machine |
| `cam_cutting_data` | `library` and `project` ([CNC library items](#cnc-library-items-and-their-places)) | The shop's cutting data, the user CAM library's `cam/cutting-data.json`: `{folder, path, version (0: no file yet), mill_materials, router_materials, shop: {<material>: {carbide_vc, carbide_fz10, hss_vc, hss_fz10, carbide_drill_vc, carbide_drill_f10, hss_drill_vc, hss_drill_f10, tap_vc}}, materials: [{material, label, design_material (the built-in material shown for the group), wood, defaults: {the same keys: MitCad's own numbers}}]}`. No file: 8 mill and 6 router materials, no shop numbers; no user library folder: the same with `folder` null. A damaged file is refused in words |
| `cam_tools_place` | `machine` (whole, as it is now), `tools` (as the machines keep them), `reserved` (numbers not to give) | `{machine, placed: [{from, to, name}], left_out: [{number, name, reason}]}`: the tools added as they would be: a tool keeps its number when it is free, within the machine's slots (a lathe's turret stations, else 1 to 999) and not `reserved`, else takes the next free one above it; a lathe tool is left out on a milling machine ("it is a lathe tool and this machine takes milling tools only"), a milling tool on a lathe without live tools; a live tool's `mount` is dropped on a milling machine. Nothing is kept |
| `cam_tools_read` | `path` (a tools file, a machine file, a tool library's JSON or `.tools` file; at most 64 MB) | `{kind (tools, machine, library), machine, tools, skipped: [{number, name, reason}], to_check: [{number, name, reason}]}` (`to_check`: tools read whose record does not say all of them, a thread mill's hand): a tools file's tools (`{"format": "mitcad-cam-tools", "version": 1, …, "tools"}`), a machine file's machine (as a library keeps it, under the `id` it names, else the file's name) with its tools, or a tool library's milling tools in millimetres numbered as the records number them (0: none): flat, face and slot mills as flat end mills, ball and lollipop mills, bull nose and radius mills (`RE`), chamfer and engraving mills (twice `TA`, the `tip-diameter`), drills, spot and center drills (`SIG`); the sizes `DC`, `SFDM`, `LCF`, `LB` (else `OAL`), `NOF`, the holder's description and the first preset's `n`, `v_f`, `v_f_plunge`, converted from inches. Skipped with the reason: holders, lathe tools, tapered mills with a corner radius, a record without a cutting diameter. Refused: "The file cannot be read.", "The file is neither a tools file, a machine file nor a tool library." |
| `cam_tools_export` | `machine` (whole), `numbers` (the tools in this order; all when left out), `format` (`csv`, `tsv`, `tools`, `machine`), `version` (a machine file's) | `{text}`: a CSV table (CR LF lines, fields with a comma, a quote or a line break quoted) or a tab-separated one, their headings with the units (`Diameter (mm)`, `Point Angle (deg)`, `Spindle Speed (rpm)`, `Feed (mm/min)`; a lathe's `Station`, `Kind`, `Holder Size (mm)` and its insert columns after), the values as the machine keeps them; a tools file; or the machine file with its `id` |
| `cam_my_post_template` | `dialect` (a built-in dialect's id, or `my:<id>`), `name` (the copy's name; `My <label>` when left out) | `{id, controller, lathe, post}`: a built-in dialect copied as it writes, with an id made of its name that the design does not use; `generic` the plain post *Generic G-code* that is no controller's own; a post of your own as the design keeps it, one of revision 1 with the lines it writes its cycles by (put again unchanged, it stays as it was). Every milling dialect is copied but `haas_pre_ngc` ("MitCad cannot yet copy the post for Haas pre-NGC into a post of your own: it writes more of its program than a post of your own holds."). Refused: an unknown dialect ("MitCad does not write G-code for that controller.") |
| `cam_my_post_read` | `path` (a post file, at most 4 MB), `lathe` (the kind of machine it is for; either when left out), `project` (the project's folder) | `{id, controller, lathe, post}` for `cam_my_post_put`: the file's post, with the file's name as its id, or the next free one (`-2`, …) where the design, the user's library or the project's has another post of that id. The design is unchanged. Refused in words: no post of your own, one a newer MitCad saved, one with settings this MitCad does not know, one of the other kind (`lathe`) |
| `cam_my_post_export` | `dialect` (`my:<id>`) | `{text, file}`: the design's post as a library's file has it, and a name for the file. Refused for a built-in dialect ("Only a post of your own is exported: save the controller's post as My Post first.") |
| `cam_post_split` | `setup`, `copies` (as `cam_post`) | `{setup, files: [{number, tool, operations, names, after}]}`: a program for each tool of a milling setup, in the order they run ([CAM: Split output by tool](#cam-split-output-by-tool)) |
| `cam_timeline` | `setup`; `operations` (ids; the whole setup when left out, as `cam_post` takes them) | `{setup, work_offset ("G54"…), machine_origin ([x, y, z] or null: machine = work + it), rapid_feed, total (s), tool_changes, operator_stops, operations: [{id, name, tool: {number, name}, spindle_rpm, start, link, duration, moves: [[start, duration, kind, feed, x, y, z]]}], events: [{kind: retract (z) / tool_change (tool, name, previous, change: manual/controller/program) / spin_up (rpm) / park, start, duration}], tools: [{number, name, duration, operations}]}`, with `earlier_left_out` for a selection of operations. Seconds to the µs; move kinds `rapid`, `line`, `plunge`, `arc`; work coordinates. An operation's `duration` (its moves after the first) is `cam_generate`'s, its `link` the first rapid from where the tool was (after a tool change: from above its first point at the safe height); no acceleration, tool changes 0 s (docs/cam.md "Simulation timeline"). A lathe setup (two axes; live tools and the sub-spindle refused in words): `turning: true`, `machine_origin` null, moves at `[x radius, 0, z]` with kinds `rapid`, `line`, `arc`, `thread` and two more columns `rpm`, `per_rev` (null for a rapid), feeds per revolution timed at the spindle's speed of the move, events `reposition` (`to`, the tool change position) before each tool change and at the end, the turret's change `controller`. Refused without a machine or while an operation fails |
| `cam_playback` | `setup`; `at` (`{done, fraction}`: the moves of the program cut and the share of the next; the end when left out); `session` (the one the caller has); `operations` (ids: some of the setup's, as `cam_post` takes them; a session of their own) and `start` (`earlier`, the default: from the stock the operations left out before the last one chosen leave, as Post takes them as cut; `raw`: from the raw stock), `after` (ids, as `cam_post`), the first answer's `selection` `{operations, start, earlier, earlier_cut}`; `resolution`, `max_nodes`, `tolerance` as `cam_simulate` takes them; `per_mm` (a milling setup: the units a millimetre `heights` and `runs` are given in, 1 to 1000000; 1000, micrometres, when left out; `initial` is always in micrometres) | A new session (`session` left out, not the model's, or the design changed): `{session, full: true, setup, work, grid, moves, operations: [{id, name, first, moves}], initial, heights, part, remaining, rapid_cuts (with `index`, the move's in the program), loose_pieces (as `cam_simulate`'s, with `index`, the last move of the operation that frees the piece; not among `problems`, they hold no post), removed, keyframes: {count, interval, bytes}, at, tip}`; within it `{session, full: false, runs, at, tip}`, `runs` the nodes changed since its last answer (`0, -n` for unchanged). The stock is what a straight run to the place cuts, bit for bit; the session is built once (keyframes every 32 moves within 256 MB), reports progress and stops on cancel (docs/cam.md "Simulation playback"). A lathe setup (two axes, as `cam_timeline`): `turning: true`, `section` (the nodes' Z), `initial` and `heights` as `{inner, outer}` radii runs, `runs` the same way, `left`, `left_at`, `gouges`, `rapid_cuts` (`{message, operation, at}`), `zones` and `turret` per operation as `cam_simulate` gives them; the end is `cam_simulate`'s turned stock to the bit. Its `problems` are what the post gate checks ([CAM: the post gate](#cam-the-post-gate)) |

### BUILD: profile assemblies > Queries

| Query | Fields | Result |
|---|---|---|
| `build_preview` | `build_place`'s, `build_panel`'s or `build_connect`'s fields; a frame's with `frame` | what the command would do, without changing anything. A placing: `frame` (the new part's own axes at its end A, z running from A to B), `axis`, `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge`, `lines` or `parallel`, as `auto` decided), `length` (`value`: the length given, else what the part's ray gives in `mode`, else the source's default; `default`; `target`: what the ray meets first, `{occurrence, geometry}` with a frame of another BUILD part facing it, or the `bind` given, null when nothing; and `mode`), `ends` (`a`, `b`: `{angle, tilt}` or null; `target`: the target's end cut), `tilt` (radians), `snaps` (on a side: `{kind, offset, point}` for each place a click snaps to: `kind` `end_a`, `end_b`, `middle`, `gap`, `grid`, `inline` or `flush_face` (with `with`: `{component, occurrence, name}`, the profile it lines up with), `offset` the new part's near face from end A, `point` where its middle then stands on the slot, in the design), `side` (on a side: `{kind, from, offset, point, width, gap, with, across}`: the snap the click took (`end_a`, `end_b`, `middle`, `gap`, `grid`, `inline`, `flush_face`; `with` the profile of a line-up, else null), null between snaps, or `clamped` when the placement was kept within the target; the reference and the offset from it the click resolved to, or the typed ones, as `at.from` and `at.offset` take them; where the part stands; its width along the slot; `across`, how it stands across a side with several slots (`middle`, `slot`; null on a side with one slot); `foot`, where the part's frame meets the slot, a tilted part's foot long point, in the design; null elsewhere), `end` (on an end: `{zone, direction, turns, offset, mitre}`: `zone` `straight` or `edge` (what the click chose) or `given` (`at.direction`); `direction` the new part's axis in the host's coordinates; `turns` the four unit vectors square to the target in the host's coordinates, +x, +y, -x, -y of its end frame; `offset` a corner's offset, null when straight; `mitre` `{cut, angle}` the placement will use, the default resolved (`cut` `none`, `new`, `existing` or `shared`, `angle` in radians or null); null elsewhere), `closing` ([Frames of members](#frames-of-members)), `points` ([Members by two points](#members-by-two-points)), `spacing` ([Spacing sets](#spacing-sets)), `lines` ([Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `host` (as `build_host` answers), `designation`, `warnings`. A panel: `frame`, `fits`, `reason`, `width`, `height`, `bound`. A connector: `frame`, `junction`, `fasteners` (`{frame, at}`), `fastener_parts`, `machining` (`{component, at, point, diameter, depth, thread}`), and a slot connector's `flip`, `flipped`, `flips`, `slot`, `slots`, `slot_frame`, `leans` and `frames` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); wood fasteners' `size` ([Wood fasteners](#wood-fasteners)); joinery's `cuts` ([Joinery](#joinery)). A frame: [BUILD: timber frames](#build-timber-frames), *Preview*. All: `body` (`"see analysis_shape"`) and `problems` (the refusal the command would give, then nothing else) |
| `build_parts` | | `parts`: for each BUILD component, `component`, `name`, `role`, `source`, `part`, `joint`, `designation`, `supplier`, `part_number`, `config`, `length`, `ends`, `bound` (`{feature, parameter, to: {occurrence, geometry}, mode, add}`, `add` the value in mm, a length to a face's offset; or null), `flip`, `rotate`, `tilt` (radians, 0 square), `machining` (its own, as `build_edit` takes it), `added_by`, `adds`, `junction`, `from` (a part on a side or a rail: `a`, `b`, `middle` or `gap`, else null), `gap` (from `gap`: the two profiles it is centred between, `[a, b]`, null for an end; else null), `offset` (a part on a side or a rail: its offset from `from` in mm, as `build_edit`'s `at.offset` takes it; a part that slides with no `from` recorded, a bearing on a shaft: from end A; a part on a plane or a face: its offset along the normal; else null), `from_ends` (a part whose `from` is set: `{a, b}`, where the axis of the part it is on meets its end A and its end B, in the design, `b` null when that has no length; else null), `ground` (true for a part on a plane or a face), `slides` (true for a part that slides on another by its joint, a carriage on its rail), `limits` (such a part on a part cut to length: `{min, max, default_min, default_max}` in mm from the target's end A to the part's frame, `min` and `max` the joint's, null when its joint has none; else null); and by what the part is: `along` ([Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `parallel` ([Profiles in parallel](#profiles-in-parallel)), `kind`, `grade`, `set`, `spacing`, `cuts` and `board` ([Lists](#lists)), `seating` ([Wood fasteners](#wood-fasteners)), `frame`, `member`, `framing` and `frame_component` ([BUILD: timber frames](#build-timber-frames)), `frame_name` and `frame_kind` ([A frame along sketch lines](#a-frame-along-sketch-lines)), `end_cap`, `end_caps`, `cut_back` and `slotted` ([End caps](#end-caps)), `trims` ([Ends trimmed to a face](#ends-trimmed-to-a-face)), `grain` ([Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` ([A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)), `section` (`{sketch, region}` for a profile whose section is a sketch's region, else null, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section)) |
| `build_junctions` | `components` (optional: only the junctions of these) | `junctions`: `id` (`<a's component>:<a's at>\|<b's component>:<b's at>`, stable while the two parts and their meeting stay), `kind` (`L`, `T`, `cross`, `inline`), `a` and `b` (`component`, `occurrence`, `at` (`end_a`, `end_b`, the slot frame, or `side` on a closed side), `frame` (the part's own axes at its end A), `at_frame` (the `at` frame)), `angle` (between the axes), `systems` (`B8/30`), `space` (the free room in the inner corner: `{"x", "y", "z"}`: along a, along b to its farther end, across), `connectors` (components already there), `connection` (what connects them, or null) and `alike` ([Connections](#connections)), `wood` (two timber members, [Lists](#lists)); *How junctions are found* below |
| `build_end_meets` | `component` (optional: the ends it meets of this part only), `meets` (false: where the ends are only, none met; default true) | `ends`: each end of a profile cut to length: `component`, `occurrence`, `end` (`a`, `b`), `point` (where its axis ends), `out` (its axis out of the part), `leans` (`x`, `-x`, `y`, `-y`: where each tilt leans the cut's outward normal), `meets` (null, or the end it meets in a corner: `component`, `occurrence`, `end`, `angle` (each end's cut, half the corner), `lengthen` and `other_lengthen` (how far each end moves out for the outer corners to meet, negative in), `tilt` and `other_tilt` (the shared miter's, each leaning towards the other part), `away`, `across` (this end's other tilts: away from the other part, across the corner one way and the other), `problem` (why `shared_mitre` would be refused, in words, else null)), `why` (why it meets none, in words), `joint` (null, or the joint it is in: `kind` (`L` or `T`), `component` (the other profile), `end` (an L's other end, a T's null), `condition` (`mitre`, `butt`, `square`, `near_side`, `far_side`), `through` (a butt's profile that runs through, else null), `problem` (why the condition cannot be kept and changed, in words, else null), `warning` (stored member sections that are out of date, in words, else null); *Joint conditions*); `near` (the gap still taken, mm). *Ends that meet* |
| `build_cut_list` | `kerf` (optional, default 3 mm), `allowance`, `prices` and `welds` ([The cut list](#the-cut-list)) | `rows`, one per group of identical results (source, row, length, ends, machining and own features the same): `source`, `designation`, `supplier`, `part_number`, `config`, `length` (the part's length, its long point: the body's length on the long side of its angled ends), `ends` (`a`, `b`: `{angle, tilt}` or null), `machining` (`{at, diameter, depth, thread, connector}`: holes from connectors, and the part's own, `connector` null; a hole's `place` and `own`, [Connections](#connections)), `codes` (how the ends are ordered with their holes, [Connections](#connections)), `features` (how many own features the part has: holes, cuts), `quantity`, `mass` (each, kg; a section of a typed size: the value of its build block's `area_parameter`, the source's parameter of its area in the part's combination, times the density and the length), `components`, and for a section of a typed size, or a part of a source with text options ([Text options of a placed part](#text-options-of-a-placed-part)), `size` (its options' values but the length, `B 76.2, T 4.8`: its rows and stock apart from its source's other sizes). `stock`: per source and row (and typed size, whose `designation` is the source's name with its `size` in parentheses), cut from its longest stock length, `{"source", "designation", "stock_length", "pieces": [lengths in cutting order], "bars" (where each stock piece's cuts end in `pieces`), "needed", "offcut", "too_long"}`, longest pieces first into the first stock piece they fit (a kerf after each). `kerf`. `sheets` and `sheet_totals` (the panels), `plates` (end caps' plates), and with timber, profiled boards, `allowance`, `prices` or `welds` the fields of [The cut list](#the-cut-list). `other`: the parts list's rows of everything not in `rows`, `sheets` or `plates`. `left_out`: each profile or panel it cannot list, empty when it lists them all, `{component, reason}`, the reason in words ([The source of a Build part](#the-source-of-a-build-part)) |
| `build_host` | | the BUILD host (*Where parts go*): `component` (its uid), `name`, `path` (its first occurrence path from the root, uids joined by `/`, `""` for the root) and `active` (the active component); the app gives paths from it and points in its coordinates |

### BUILD: profile assemblies > The cut list

- **Timber.** With timber the answer adds `timber: true` and `totals`
  (`{running_metres, volume, mass}` over the timber rows), and every row
  adds `kind` (`timber` or null), `material` (`{species, finish, grade,
  density}`, the grade the part's own), `nominal` and `section`
  (`{width, height}`, mm; `nominal` adds `name`, the nominal size the
  member is sold by, when its part's `nominal` has one: lumber's `2x4`),
  `availability`, `running_metres` (length × quantity / 1000) and
  `volume` (m³, the section's area × length × quantity; the area W × T, a
  profiled board's `board.area`). A timber row's `mass` (each) is the
  density × the area × length.

### BUILD: timber construction > Library metadata the model reads

The library's format is in [docs/libraries.md](../../../../docs/libraries.md#build-components)
(*Timber*). The model reads these fields of a source's `build` block,
leniently (unknown fields are ignored, a value is a number in mm, kg,
kg/m³ or % or a text with its unit):

- **A timber member**: `role: "profile"`, `kind: "timber"`. `section`
  `{width, height}` is the actual size: the section lies on XY centred at
  the origin, `width` (W) along X and `height` (T, the thickness) along Y;
  `L` runs along +Z. `nominal` `{width, height}` is the nominal size (at
  20 % moisture), with an optional `name`, the nominal size it is sold by
  (`2x4`), which the cut list carries. `material` `{species, finish, grade, density, moisture,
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

- Along a sketch line, `start_meets` and `end_meets` ([Joint
  conditions](#joint-conditions)) keep the joint the member's end A (at `start`) or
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

## BUILD: timber frames

`build_frame` ([Classes](#classes)) takes `kind` (`wall`, `floor` or `roof`),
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

## A sketch's region as a profile's section

- **The section.** One closed region of a sketch on a plane, with its
  holes (a hollow section stays hollow), as it is now: a key the sketch
  does not have (an open outline has no region), a region bounded by a
  face's edges, a sketch on a curved face and a 3D sketch are refused in
  words; `section` beside `library`, `component`, `source`, `config` or
  `parameters` is refused. Its bounding box is centred on the member's
  axis and the sketch's own x and y axes are the member's X and Y: zero
  rotation is the sketch's. `rotate`, `flip`, the offsets, Along sketch
  lines' `align` and every other placement field work from there as for
  a library's profile.

- **Its source.** The first placement adds a source of the design for
  the region (`library_sources`, kept in the design file with
  `section`), named after the sketch (`Sketch1 profile`, then `Sketch1
  profile (2)` for another region); each later one of the same region
  uses it again, so the members of one region share it and two regions
  never do, even at equal lengths. Its design is made by MitCad: the
  sketch's curves and points where the sketch solved them, fixed, the
  region extruded along +Z by its length parameter `L` (1000 mm by
  default), the frames `end_a` and `end_b` of a library profile. Its
  `build` says `role: profile`, the length parameter and the section's
  box (`section.width`, `section.height`); no system, no slots, no
  supplier, no material, so the cut list gives no mass. Its designation
  is `<name> L=<length>`. It is not a library's part: `library_parts`
  leaves it out, `update_library_parts` refuses it, and `build_parts`
  names it in each member's row (`section`: `{sketch, region}`, null
  for a library's part).

- **Everything else as for a profile.** Preview (`build_preview`) and
  `build_place` use the same section and placement; Along sketch lines
  puts it on each line; `build_edit` changes its Length, Placement and
  Ends, and `part` with `section` gives a member along a line or an edge,
  or every member of a frame along sketch lines (`set`), that section
  (a sketch drawn after the member moves to just before it in the
  timeline, before the member's timeline group, with the later sketches
  and construction geometry it lies on, in the same undo step; refused,
  in words, when it needs anything else made after the member or follows
  a later change of a body);
  the cut list groups members by section, length and ends. A copy of a
  member brought from another design (Insert Component as a copy) keeps
  the shape its section had there, no longer following a sketch. Discard
  History and its Flatten keep the sketch, as they keep the members.

### Visibility and display > Sketches hidden while features use them

A planar sketch is hidden by default while a feature uses it (a profile,
curves or points; suppressed features and those after the marker count
too) and shown while none does. A sketch or a 3D sketch that projects or
intersects another sketch's curves or points (`sketch.project`, also with
`section`, and a 3D sketch's linked projections) does not use that
sketch: the source stays shown while more of its curves are picked. 3D
sketches stay shown with their consumers.

## Line art of the design: model_render's SVG

`model_render` with `format: "svg"` (an MCP tool, not a command:
`docs/mcp.md`, "Line art as SVG") answers the camera's view as black
vector lines for figures in manuals, instead of a shaded PNG. The model
draws it with `Document::render_lines` (`core/model/src/preview/lines.rs`):

- `section`, `overlay`, `print_colors` and `edges: false` are refused:
  they are the PNG's.

## Simulation: sliding contacts, bolt preload

- **Bolts** (`bolts` of a study, left out when there are none): `name`,
  `bolt` and its fields, `preload` and its value, `suppressed`.
  `bolt: "body"`: a bolt body of the study (`body`, its uid) and its
  pretension `section` (`origin` on the plane, `direction` along the
  shank); left out, the section is the middle of the body's longest outer
  cylindrical face (its shank), across its axis (a body without one:
  `bolt Bolt1: its body has no round shank to place the pretension section
  on; give the section`). The section must cross the free shank: one
  through nodes a support holds along the shank, or a bonded contact, is
  refused. `bolt: "connector"`: a bolt between two holes with no
  modelled bolt: `ends` (the faces of each end by their topological names).
  A hole's wall stands for the head or the nut over it: the force presses
  the ring of the part's flat face around the hole's outer end that a head
  1.5 diameters across covers, and the bolt reaches from the one ring to
  the other; one hole cut through every part has one name and is given at
  both ends. In a countersink the head presses on the countersink, two
  diameters across at most, and where a hole comes out on a round or
  slanted face on that face under the head; where those are too steep, the
  bolt is refused (`…; pick the face under the head or the nut instead of
  the hole's wall`). A blind hole takes the force on its wall. The
  mesh is finer round the hole's open ends (two elements across the ring), and on
  picked faces no larger than a washer, unless the study gives those faces a
  local size. Other faces are pressed evenly all over, the
  bolt reaching from their middle: `simulation_check` notes flat faces of a
  larger area than a washer three diameters across (`bolt Bolt1 presses
  evenly on a whole face much larger than its head, …; pick its hole's wall
  instead`), and two connectors with an end on the same faces are refused
  (both would act in their middle). Then
  `diameter` (the stressed diameter, mm) and `material` (a material id of
  the design, its Young's modulus needed, in a thermal stress study its
  thermal expansion too; left out: steel, 210000 MPa and 12e-6 per °C,
  whatever the bolted parts are made of). In a thermal stress study a
  connector grows by `α (T − T_ref) L` in every load case, T the mean of its
  two ends, so a joint of one material warmed evenly keeps its preload. The preload: `"preload": "force"` with `force`
  (the bolt's tension after the preload, N) or `"preload": "shortening"`
  with `shortening` (across the section, or of the connector's free
  length, mm). A study with a bolt needs no load: the preload loads it.

## Simulation: bolts found on the design

- **The section** (`section` of the bolt, given): across the shank, in the
  middle of the clamped body nearest the head (the part under the head,
  away from the nut or the tapped body), its `direction` along the axis
  toward the head; a bolt without a head (a stud) in the middle of
  everything it passes through.

## Simulation: beams, shells and mixed models

Beams, shells and mixed models (`core/model/src/simulation/structural.rs`,
the solver's `beam`, `shell`, `section` and `structure` modules in
`core/fea`). A static study may model some of its bodies as **beams** or
**shells** instead of solids; they are solved with its solid bodies as one
mixed model.

## Simulation: glyphs, probes, sections and mesh sizes

- **Sections:** `simulation_field` takes `section`: `{"normal": [x, y,
  z]}` with either `"origin": [x, y, z]` (mm) or `"share": s` (0 to 1:
  where the plane lies across the drawn bodies along the normal; 0.5 when
  neither is given). The side the normal points to is taken away: the
  outside's triangles behind the plane are kept, those it crosses clipped
  to it, and the cut face is added where the plane crosses the elements
  (each tet10 split into its eight linear sub-tetrahedra, the values
  interpolated linearly), all at the places the shape is drawn. The
  answer's `section` gives `origin`, the unit `normal` and `cut_triangles`
  (the last triangles of `triangles` are the cut face); `min`, `max`,
  `min_at` and `max_at` are the section's. Refused in words: a zero normal
  (`the section needs a direction across it (its normal)`), a share
  outside 0 to 1, both an origin and a share, and contact results
  (`a section shows displacements, stresses, plastic strain and
  temperatures, not contact results`). `section` is null without one.

## Simulation: propeller performance

`rotation` is seen from behind, looking the way the propeller pulls. `chord`
is in mm, `twist` in degrees to the plane of rotation, `thickness` and
`camber` are shares of the chord, `zero_lift` the angle of attack without
lift (degrees), `outline` the section with its chord from 0 to 1 and
`section` the same points where they lie on the first blade (mm, the
design's coordinates). The edge nearer a section's thickest part leads; a bent
plate, as thick all along, pulls to the side it is bent to, and its edge on that
side leads. A flat plate leads with its round edge where the other one is cut off
square.
`notes` say in words what to check: a rear edge over half as thick as the front
one among them. What is no
propeller is refused in words: no separate blades around the axis (`pick the
axis the propeller turns about`), blades that are not alike or not evenly
spaced, a ring that closes their tips, a body that is not closed.

## Simulation: airflow

**Pictures.** `simulation_field` takes the quantities `pressure` (Pa, the
default), `pressure_coefficient` and `air_speed` (m/s): the bodies' surface,
each point valued by the flow one cell off it (`unresolved` counts the points in
gaps the cells do not see, valued by those around them). `section` adds a plane
through the flow after the surface, from the triangle `section.from_triangle`
on. `probes` lie in the fluid. `moment` is `mean` (the default) or `last`, the
solve's last moment.

## Simulation: what is drawn over results

  The lines' own vertices come after the surface's in `points` and `values`, in the same
  order at every `scale`, so that a view that moves the vertices moves the
  lines. `min` and `max` stay those of the surface. Behind a `section` the lines
  are cut with the bodies, and the cut face has none. A result `beside` has
  its own lines and glyphs. A place more than 2 % of the bodies' box off the
  mesh (a remote load's point) stays where it is. A grid of more than 600
  planes is refused: "the grid size is too small for these bodies: give a
  larger one". Diagrams of members have no `mesh_edges`, and their `grid` is on
  the bodies. Flow studies (propeller, wind turbine, pump, airflow, aerodynamics) take none of
  the three and leave them out. Where a drop study's elements broke, the lines
  are on the surface that is left.

## Simulation: cooling

**Pictures.** `simulation_field` takes `temperature` (°C, the default),
`air_speed` and `pressure`; `section` adds a plane, for the temperature through
the bodies too. `simulation_flow_lines` gives each line's `temperatures` beside
its `speeds`. Both show the mean of the last window; `moment` `last` is refused.

## Linked wings

**The shape.** The stations are the wing's own: the root, every section with
its chord, its place by sweep and dihedral, its twist and its airfoil, and
places between them where a chord distribution bends the edges. An open rib
structure has the outer shape of the wing it is made in. `forward` and `up` are
the wing's when the study does not give them. `stations`, `section` and
`section_source` of the surface go on top as for any other.

## Simulation: curves around a section and along a path

`simulation_section_curve` `{study, section, moment}` gives the pressure
coefficient around each body that a plane cuts, of an external flow study.
`section` is the plane as `simulation_field` takes it (`normal` with `share` or
`origin`), `moment` is `mean` (the default) or `last`.

## Simulation: averaged, unaveraged and one element's nodes

A solve keeps each element's own stress and strain at its ten nodes. Several
elements meet at a node, and there they disagree by as much as the mesh is too
coarse for the stress. `simulation_field` and `simulation_path_curve` take
`averaging`:

- `unaveraged`: each element's own. In `points` an element has a vertex of its
  own at each of its nodes, so that `values` may jump from one triangle to the
  next. `min`, `max`, `min_at`, `max_at`, `hidden`, `probes`, `iso` and the
  `section`'s cut face are of the same values. `hidden` also tells of a value that
  only an element inside has at a node of the outside. A probe reads the element
  it lies in.

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- `projected`, `auxiliary` and `section` views of a model space viewport or
  of its detail are refused, and nothing is added: "A view of the drafting
  cannot be the parent of this view: use Plot to Sheet for another area or
  scale."
