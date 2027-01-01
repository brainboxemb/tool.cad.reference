{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "measure",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/measure.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/measure.json)

Measure

## Native reference text

Measure

| Query | Fields | Result |
|---|---|---|
| `measure` | `a`, `b` (optional) selections ([Selections by names and as entities](#selections-by-names-and-as-entities)); `a_at`, `b_at` (optional, where a click hit each pick, [Where a pick was clicked](#where-a-pick-was-clicked)); `face_range` (optional, two faces, [Bounded face separation](#bounded-face-separation)); `explode` (optional, [Measure in an exploded view](#measure-in-an-exploded-view)) | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `wall` {`diameter`, `radius`} of the cylindrical face a closed edge that is no circle goes round ([Measure in the design](#measure-in-the-design)), `axis` {`origin`, `direction`} ([Measure with axes](#measure-with-axes)), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material), `line` {`origin`, `direction`} of a straight edge or sketch line (its start and the unit direction to its end), a face's `boundary_length`, `outer_boundary_length`, `inner_boundary_length` ([Boundary lengths of a face](#boundary-lengths-of-a-face)), a sheet body's `flat_pattern` ([A sheet body's Flat Pattern boundary](#a-sheet-bodys-flat-pattern-boundary)), a toroidal face's `torus` ([A toroidal face's ring](#a-toroidal-faces-ring)), `occurrence` (the path resolved, by ids, for a selection that gave one), `at` (for a pick with a click) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, [Measure in the design](#measure-in-the-design)), `axis_distance`, `axis_points`, `center_distance`, `max_distance`, `max_points` (two round picks with parallel axes, their farthest points across the axes) ([Measure with axes](#measure-with-axes)), `maximum_distance` (with `face_range`) |

### Sketch commands > Sketch dimensions from midpoints

Code: `core/sketch/src/lib.rs` (`DimensionKind`, `positions_mut`,
`holds_middle_of`), `solve.rs` (`planar_dimension`, `measure`, the
stand-in points), `def.rs`, `modify.rs`, `modify/breaks.rs`,
`modify/meet.rs`, `spatial_convert.rs`, `spatial_clipboard.rs`,
`core/model-api/src/drawing.rs`. Tests: `cargo test -p mitcad-sketch
midpoint_dimensions_4587`
(`core/sketch/src/midpoint_dimensions_4587_tests.rs`: the ids read and
written; horizontal, vertical and slanted slots' middle and full span;
driving the middle and the span; the dimension following the curve;
removed and split curves; copies; the 3D refusal) and the UI test
`tools/ui-sketch-midpoint-dimensions-test.sh` (a free slot positioned and
sized from its middle and tips, undo and redo; a reported design's slot,
driven, when the private test files have it).

### Kinds of sketch dimensions > Tangent distance from a cutting line

Code: `SketchEdit::tangent_across_when_driving`
(`core/sketch/src/modify.rs`), `measure` (`core/sketch/src/solve.rs`),
`System::arc_middle` (`core/solver/src/system.rs`),
`DimensionTool::decide` (`app/sketch/EditTools.cpp`) and `linearOf`
(`app/sketch/SketchOverlay.cpp`).
Tests: `core/solver/tests/planar/tangent_inside_3901.rs` (the reported
layout above and below the line, depths past the radius, a system set up
again from its positions, a circle),
`core/model-tests/sketch-constraints/src/sketch_tangent_inside_3901_tests.rs`
(the 3-Point Arc over a chord: 36.25 and no freedom, edits, undo, redo,
recompute, saved and opened again, mirrored; from a linked projected edge
that then moves; Make Driving and a value for a driven one, with and
without a parameter that uses it; a line clear of the circle unchanged)
and step 6 of `tools/ui-scripts/sketch-tangent-dimension.mitcad-ui`.

### Kinds of sketch dimensions > A full circle's cap past the radius

Code: `LineSide` and `DimensionKind::TangentDistance` (`core/sketch/src/lib.rs`),
`circle_cap` and `measure` (`core/sketch/src/solve.rs`),
`SketchEdit::place_circle_cap` (`core/sketch/src/modify.rs`),
`reverse_angle_ray` (`core/sketch/src/cleanup.rs`), the solver's
`Constraint::TangentDistance { left }` (`core/solver/src/types.rs`).
Tests: `core/solver/tests/planar/tangent_inside_circle_3971.rs`,
`core/sketch/src/tangent_circle_cap_3971_tests.rs` and
`core/model-tests/sketch-constraints/src/sketch_tangent_inside_circle_3971_tests.rs`
(above and below the line: past the radius, edits, undo, redo,
recompute, saved and opened again; one stored without `cap`).

### Feature definitions > measured_parameter

- **`value`**: `length` (one edge), `total_length` (the edges' lengths
  added), `area` (one face, or a body's surface area), `total_area` (the
  faces' areas added), `volume` (one body), `diameter` and `radius` (a
  round edge or face), and between `picks` and `second`: `distance`
  (across two parallel planes, planar faces or construction planes;
  between anything else the closest distance, as Measure's main
  Distance), `minimum_distance`, `angle` (of two planes' normals, 0 to
  π; of two lines or axes, or a line and a plane, the acute one; kept in
  radians as every angle of the model, shown in the angle unit), and
  Measure's Main Distance's other two ([Measure with
  axes](#measure-with-axes)): `axis_distance` (an axis on one side at
  least: a cylindrical, conical or toroidal face, a circle or an arc, a
  construction or origin axis; its distance from the other side's axis,
  straight edge, point or parallel plane, the `measure` query's
  `axis_distance`) and `maximum_distance` (two cylindrical faces or
  circular edges with parallel axes: their farthest points across the
  axes, the query's `max_distance`, only where both points lie on the
  picks). Of one face or several (Measure's rows of Selection 1's
  faces): `boundary_length` (their boundary: the edges that
  bound one face of the picks alone, an edge two picked faces share, a
  bend's tangent line between them and a seam left out), `outer_boundary`
  (its outer loop: the longest of the loops on the faces' outer wires)
  and `inner_boundary` (the other loops, the holes', added); faces of
  several bodies or placements each body placement's boundary, added. Of
  one face (Measure's Total boundary length, Outer and Inner
  of the face) the same three as the `measure` query gives them for it
  ([Boundary lengths of a face](#boundary-lengths-of-a-face):
  `boundary_length`, `outer_boundary_length`, `inner_boundary_length`; on
  a curved face the rims that run all the way round are outer); a face
  without holes is all outer, its `inner_boundary` 0. Of one point:
  `x`, `y` and `z`, the X, Y or Z of a vertex, a
  construction point or the origin in the feature's component's
  coordinates (the design's for the root), signed, the `measure` query's
  `point`. Between `picks` and `second`: `dx`, `dy` and
  `dz`, the second point's X, Y or Z minus the first's, of the points the
  distance is measured between, as Measure's Δx, Δy and Δz: by default the
  `measure` query's `main_points` (across two parallel planes their gap's
  points, else the closest ones); with **`along`** `"axis_distance"` the
  axis distance's points (`axis_points`), with `"maximum_distance"` the
  farthest points (`max_points`), as Measure's Main Distance chose them.
  `along` is refused on any other value (`along: … is measured without the
  points of a distance; …`). Of
  one sheet-metal body ([A sheet body's Flat Pattern
  boundary](#a-sheet-bodys-flat-pattern-boundary)): `flat_total`,
  `flat_outer` and `flat_inner`, its Flat Pattern's boundary length, outer
  and inner, the `measure` query's `boundary_length`,
  `outer_boundary_length` and `inner_boundary_length`. Every one of these
  is a length. Of a wing, with `wing` in place of picks, the values under [A
  wing's values](#a-wings-values).

- **Measuring.** As the `measure` query measures (the kernel's `measure`
  and `measure_between`): a pick's sizes on its body's own shape when a
  rigid motion places it, two picks in one frame. A face or edge a sketch
  change renamed is found as other features find theirs. The axis
  distance and the maximum distance are worked out as the `measure` query
  works them out (`mitcad_model::measure_axes`: the same axes, points and
  checks), each pick placed in the feature's coordinates. A pick whose
  body is gone, or that does not give the value (`the face has no
  length`; `the picks have no axis distance: …`, `the picks have no
  maximum distance: …`), fails the feature; the parameter keeps its last
  value and the features that use it keep using that value, as a bound
  length's. A boundary of faces is worked out from the kernel's
  `face_set_edges` (the faces' edges, the faces each lies between, its
  vertices, its length and whether it lies on a face's outer wire), the
  edges joined into loops where they share a vertex, as Measure's rows
  work it out. A Flat Pattern's boundary is the body's sheet at this point
  of the timeline developed with the settings a new Flat Pattern item
  gets (the blank's sizes are the same with any fixed panel, x axis or
  side), its loops measured as the Flat Pattern DXF cuts them; a body that
  is no sheet there (`the body is not a sheet-metal body at this point of
  the timeline: …`) or whose Flat Pattern cannot be developed (`the Flat
  Pattern of the body cannot be developed: <the Flat Pattern's reason>`)
  fails the feature and the parameter keeps its last value.

Tests: `core.model.analysis` (`measured_parameter_4708_tests.rs`, mock
kernel, whose `measures_edge_lengths` gives an edge's length: a total
length driving a later Extrude and following the box, a gone pick,
the order refusal;
`measured_parameter_4787_tests.rs`: with a sub-component active, its own
box's total length and a held component's edge through that occurrence,
holding and following their boxes;
`measured_parameter_5597_tests.rs`: two holes' walls, their axis and
maximum distances as the `measure` query gives them, following the second
hole moved;
`measured_parameter_5629_tests.rs`: two faces of a box, their boundary,
outer and inner following the box, a sheet plate's Flat
Pattern boundary following its width; the boundary's rules in
`core/model-leaves/src/features/measured_parameter/boundary_tests.rs`;
`measured_parameter_6005_tests.rs`: one face's boundary, outer and inner
equal to the `measure` query's with and without holes, following the
box; a corner's, a construction point's and the origin's X, Y and Z;
Δx, Δy and Δz between the box and a construction point, signed both
ways, equal to the query's `main_points`; a gone corner),
`cli.measured_parameter_6005` (`tools/cli/tests/measured_parameter_6005.json`,
real kernel: a box top with a hole and a cylinder's wall with a cross
hole, their boundary, outer and inner as the query gives them; a hole's
wall without holes; a corner's X, Y and Z and two corners' signed Δx, Δy
and Δz following the box; two hole walls' Δx along the axis distance and
the farthest points following the moved hole; the box suppressed),
`cli.measured_parameter` (`tools/cli/tests/measured_parameter.json`, real
kernel: a block's 8 edges, the Extrude following its sketch, an area, a
volume, an angle, a distance, the suppressed block; a plate's two holes'
axis, maximum and minimum distances following the second hole moved),
`cli.measured_parameter_boundary`
(`tools/cli/tests/measured_parameter_boundary.json`, real kernel: a
bracket's Flat Pattern outer, inner and total following the plate's
width; a box's top and side with a hole, their boundary, outer and inner
following the box, the box suppressed; a body that is no sheet) and the
UI tests `ui-measured-parameter` (Make Parameter… in Measure's panel),
`ui-measure-main-distance` (the Axis and Maximum distance rows).

## Measure

The distance between an extrusion's end face and a datum plane, and the
area of the end face:

```json
{"query": "measure", "a": {"body": "F2.b0", "face": "F2:end(r{c1})"}, "b": {"datum": "xy"}}
```

- `Document::analysis(query, json)` (C++ `analysis`) answers `measure`,
  `properties`, `interference`, `section`, `compare_step` and `datums` as
  text (`mitcad-cli`) or pretty JSON.

### Measure > Measure in the design

The `measure` query measures every selection where the design shows it,
as Section Analysis cuts each occurrence (`world`):

- **Occurrence.** A selection given as fields takes an optional
  `occurrence`: the path of occurrences from the root that places its body
  or datum (`"O1/O4"`; `""` or none for the root). The body is placed by
  that path's transform (the body is not changed): a selection alone,
  and two of one placement, are measured on the body as it is and their
  points, circles and closest points moved by the transform when it is a
  rigid motion; otherwise, and for two placed apart, on a moved copy. A
  datum is placed likewise (a construction feature's datum is in its
  component's coordinates; an origin datum with an occurrence is that
  occurrence's origin). The path can also name the occurrences
  (`"Arm:1/Pin:2"`, [Selections by names and as
  entities](#selections-by-names-and-as-entities)). Without `occurrence`,
  a body or construction feature of a component placed exactly once is
  placed there; one placed more than once is refused with the paths that
  place it (`body F4.b0 is in a component placed 2 times: O1/O2
  (Assembly:1/Block:1), O3/O2 (Assembly:2/Block:1); give one as
  occurrence`), and an occurrence that does not place it as well
  (`occurrence O1 does not place body F4.b0; body F4.b0 is placed at
  O1/O2 (Assembly:1/Block:1), …`). Text selections (`"Body1/…"`, `"F5"`)
  take the only placement the same way. The root's bodies and datums are
  measured without a copy.

- **Design coordinates.** `point`, `circle.center` and `circle.axis` of
  each selection and `between`'s `on_a`, `on_b`, `main_points`, `distance`
  and `angle` are in the design's coordinates; lengths, areas and volumes
  do not change with the placement.

- **Round items stored as splines.** An edge within 1e-6 mm
  of a circle and a face within 1e-6 mm of a cylinder or a sphere have the
  `circle` of the exact one, whatever curve or surface the kernel stores
  them as (`geometry::edge_circle`, `geometry::analytic_surface`: the walls
  and rims of holes in a rebuilt sheet body, some imported ones); a spline
  edge's `sweep` is the angle between its ends, 2π where they meet. So a
  measurement's `diameter` and `radius` and a Measured Parameter's take
  them too. A curve farther from a circle has no `circle`: the line
  where a hole leaves a curved face or a slanted plane is in general none.
  Tests: `core.measure_round_splines`, `cli.measure_round_splines`.

- **A rim that is no circle.** A closed edge that is neither straight nor a
  circle and goes once all the way round the only cylindrical face beside it
  has that face's size as `wall` {`diameter`, `radius`}, beside its `length`:
  how wide the hole is (`geometry::rim_cylinder`; a face stored as a spline
  counts within 1e-6 mm of a cylinder). The values are the face's own,
  nothing is fitted to the edge. They are not in `circle`, so that no reader
  takes the edge for a circle: it has no centre, no axis, no
  `center_distance` or `axis_distance`, and no Measurement or Measured
  Parameter of a diameter. An edge between two cylindrical faces (crossing
  holes) has its `length` alone, as which diameter is meant is not known; so
  has one that closes beside the axis or is one of several pieces of a rim.
  Tests: `core.measure_rim_wall`, `cli.measure_rim_wall`.

- **Offset.** When both selections are planes — planar faces (the face's
  plane as the kernel gives it, `Kernel::face_plane`) or datum planes —
  and their normals are parallel or opposite within 1e-6 rad (the
  assembly constraints' tolerance), `between` also has `offset`: the
  distance between the two planes along the normal, in mm and never
  negative. The closest `distance` stays: it is longer than the offset
  when the faces do not overlap across the normal. Planes that are not
  parallel, and bodies, edges and vertices, have no `offset`.

- **Main result.** `between.main` is `"offset"` for these parallel planar
  pairs, otherwise `"distance"`. `distance` and `on_a`/`on_b` are always
  the finite shapes' closest-point measurement. `main_points: [[x,y,z],
  [x,y,z]]` gives the main dimension's endpoints in design coordinates.
  For a plane gap they are perpendicular to the planes: the closest
  common projection when minimum and gap agree within 1e-6 mm, otherwise
  the first face's middle (or datum origin) and its foot on the second
  plane. `mitcad-cli measure` and text analysis label the selected value
  `Distance: … mm (main: offset|distance)` and add `Minimum distance`
  only when it differs by more than 1e-6 mm; the text output keeps the
  Offset line.

- **The app.** Measure sends each pick's occurrence, labels the main
  value **Distance**, adds **Minimum distance** immediately below only
  when distinct, and draws the line between `main_points`. The selection
  card sends the occurrence too.

### Measure > Measure in an exploded view

The `measure` query takes `"explode": {"name": <view>, "time": <seconds>}`
(no `time`: every step done; [Exploded views](assemblies.md#exploded-views)):
each pick is measured where the view shows it, a body by its occurrence's
explode motion (or its own, a body of the view's component), a datum with
its occurrence; distances, angles, axes, planes and points are in the
design's coordinates as shown. What the view does not move is measured
where the design has it. A view that is not there is refused (`there is
no explode view Gone`). The application's Measure and selection card send
the view shown (app/COMMANDS.md "Exploded views").

### Measure > Boundary lengths of a face

```json
{"query": "measure", "a": {"body": "F1.b0", "face": "F1:top"}}
→ {"a": {"kind": "face", "area": 537.168…, "boundary_length": 137.699…,
         "outer_boundary_length": 100, "inner_boundary_length": 37.699…, …}}
{"query": "measure", "a": {"body": "F1.b0", "face": "F1:side0"}}
→ {"a": {"kind": "face", "boundary_length": 316.104…,
         "outer_boundary_length": 237.079…, "inner_boundary_length": 79.025…, …}}
```

Code: `geometry/analysis/src/measure.cpp` (`boundary_length`,
`boundary_split`, `boundary_loops`, `outline_loop`),
`core/cpp/bridge/analysis.cpp` (`analysis_measure`),
`core/model-api/src/analysis.rs` (`measurement_json`,
`measurement_text`). Tests: `geometry_analysis` (`test_boundary_lengths`:
a box face, the same face with a hole, a cylinder's wall without its seam,
a cone's side without its apex; `test_boundary_split`: a 30 × 20 mm
plate's top face with holes of radius 2 and 4 mm, outer 100 mm and inner
12π mm adding up to the total, the same face as a flat spline, none for a
face without holes or a cylinder's wall, a band without holes;
`test_curved_boundary_split`: a perforated trimmed cylindrical wall, its
outline 20π + 80 mm and its holes the drilled rims by an independent
integral; the same wall as a spline face; a full band drilled across,
the holes off and across the seam, both rims outer; a drilled conical
frustum; a drilled ball, outer 0 and its holes 12π mm; a drilled ring,
the holes off and across its seam, outer 0),
`core/model-api/src/analysis.rs` (`boundary_split_tests`: the two fields
and the CLI's text, none without holes, a curved face's fields and text,
outer 0 kept), `cli.measure_boundary_split_text`
(`tools/cli/tests/measure_boundary_split.json`: the plate made by the CLI,
its top and bottom faces' three lengths),
`cli.measure_boundary_split_curved_text`
(`tools/cli/tests/measure_boundary_split_curved.json`: a quarter tube's
outer wall with two round holes, alone and as the second pick beside a
drilled plate's top face).

### Measure > A sheet body's Flat Pattern boundary

```json
{"query": "measure", "a": {"body": "F3.b0"}}
→ {"a": {"kind": "body", "volume": …, "area": …,
         "flat_pattern": {"outer_boundary_length": 382.619…,
                          "inner_boundary_length": 31.415…,
                          "boundary_length": 414.035…}}}
```

Measure shows them under Bodies as the group **Body 1: Flat Pattern**
with **Total boundary length**, **Outer** and **Inner** (`app/COMMANDS.md`,
*Measure: face sets with Tangent Chain and a sheet's Flat Pattern*).

### Measure > Where a pick was clicked

```json
{"query": "measure", "a": {"body": "F4.b0", "face": "F4:end(r{c1})", "occurrence": "O1/O2"},
 "a_at": [10, 5, 20]}
→ {"a": {"kind": "face", "area": 400, "boundary_length": 80, "at": [88, 35, 61], …}}
```

Tests: `core/model-tests/analysis/src/measure_click_3551_tests.rs` (a
click through two nested occurrences, a root body's, none without a
click).

## Measurement objects

Measurements kept in the design are [Annotations](drawing-annotations.md#annotations),
and these commands are their short forms
(`core/model/src/document/annotations.rs`, `api/measurements.rs`): the
application's Annotations window. Each has a `name` (`Distance1`, `Angle1`,
…), a `color` (`#rrggbb`, or `auto`: [Annotations' look](drawing-annotations.md#annotations-height-colour-and-placement)), a light bulb (`visible`), the `kind` of value
it shows and one or two picks `a` and `b`, given as the `measure` query's
selections as fields (`{"body", "face" | "edge" | "vertex",
"occurrence"}` or `{"datum", "occurrence"}`). The picks refer to
geometry by topological names, so a measurement follows the model: it is
measured at the timeline marker whenever it is asked for, as the `measure`
query measures its picks (in the design's coordinates, [Measure in the
design](#measure-in-the-design), [Measure with axes](#measure-with-axes)).

The kinds (`kind`) and the picks they take:

- **Kept.** `add_measurement` measures the picks first and refuses those
  that are not there (`the measurement's picks: …`) and a kind they do not
  have (`the picks have no offset; they have distance, angle`). Without a
  `kind` it takes the first the picks have of: a circle's `diameter` (an
  arc's `radius`); of two picks `offset`, then `axis_distance`, then
  `center_distance`, then `distance` (each when longer than 1e-6 mm), then
  `angle` (two picks that touch), else `distance`. One pick without a
  circle has nothing to keep. Names are the measurements' own (an
  analysis or a body may have the same). `set_measurement_kind` refuses a
  kind the picks do not have now. The picks are placed and refused as the
  `measure` query's ([Selections by names and as
  entities](#selections-by-names-and-as-entities)).

When the values are worked out:

- Two planar faces in parallel planes are measured as the `measure`
  query measures them (a few points of each whose foot lies in the other
  face, else the general distance).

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

## Minimum distance

A minimum distance is kept with `"type": "minimum_distance"` (default
names `MinDistance1`, `MinDistance2`, …):

| Field | Value |
|---|---|
| `first`, `second` | each at least one pick, as the `measure` query's selections given as fields: `{"body"}` a body, `{"body", "face" \| "edge" \| "vertex"}` a face, edge or vertex of it, each with an optional `"occurrence"` (a path from the root, `"O1/O3"`, for a body of a component placed more than once); or `{"occurrence"}` alone, a component as placed there: every body in that occurrence and in the components inside it (`""` the root: every body of the design), without a [reference wing](solid-features.md#wing-structure-ribs-and-spars) where there is another body. Datums are refused. Faces, edges and vertices follow the model by their topological names |
| `clearance` | mm, greater than zero; left out (the default): no clearance checked |

Every pair of a pick of the first selection and one of the second is
measured as the `measure` query measures two selections (each placed in
the design by its occurrence, then `Kernel::measure_between`, the exact
distance), the pairs nearest by their placed boxes (`Kernel::enclosing_box`)
first: a pair whose boxes are farther apart than the smallest distance
found so far cannot be nearer and is not measured, so two components of
many bodies cost a few measurements. A pick paired with itself (a body in
both selections) is left out; when nothing else is left the answer is
`{"error": "the two selections are the same"}`. A body or component that
is gone, a face, edge or vertex not found, or an occurrence that does not
place its body answers `{"error": ...}`; a query with both a name and
picks, with neither, a name that is no minimum distance, or a clearance of
zero or less is refused. What a pair gave is kept, in memory only, by the
picks as named, their bodies' shape versions and their placements (the
key of the measurement objects), at most 1024 pairs, so a shown analysis
asked again after a change elsewhere measures nothing. Run inside a model
job, the query stops when the job is cancelled; one distance measurement
(`Kernel::measure_between`, the geometry's `analysis::min_distance`) stops
inside its extrema on the job's cancel (`geometry::CancelRange` in the
bridge's `analysis_between`); outside a job nothing stops it.

## Curvature comb

An item is one of:

- an edge, as `measure` takes a selection (`{"body": "F2.b0", "edge":
  "E{…}", "occurrence": "O1"}`): each curve the edge's name gives
  (`Kernel::curves_of`: lines, circles and ellipses, B-splines, helices),
  combed in its body's coordinates and moved by its occurrence's
  placement;

## Interference

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations and
rotations, a flexed joint's position) before the pairs are checked, so
moving an occurrence moves its bodies in the check. A component placed
twice is two bodies to check, also against each other: two placements of
one body can overlap, also in a design with a single body definition.
Overlap volumes are integrated as [How volumes and areas are
computed](#how-volumes-and-areas-are-computed) says.

What the check takes:

- `{"body": "F2.b0", "occurrence": "O1/O4"}`: that one placement (the path
  by ids or names, as `measure` takes it); an occurrence that does not
  place the body's component is refused, naming where it is placed.

## Tolerance stack

| Field | Value |
|---|---|
| `direction`, `occurrence` | a plane's normal or a line's direction, as a draft analysis' `pull`; left out: between the gap's two picks, else between the first and the last pick of the rows (the normal of a planar one) |
| `gap` | `a` and `b`, the gap's two sides in the model: picks as `measure` takes them (a face, edge or vertex of a body, or a datum) |
| `rows` | the chain, 1 to 200 rows |
| `general` | the tolerance of the rows that have none: `{"type": "iso2768", "class": "f"\|"m"\|"c"\|"v"}` or `{"type": "value", "value": "0.1"}` |
| `least`, `largest` | the gap allowed, either or both |
| `cpk` | the process capability, over 0 up to 10, default 1 |
| `tries` | the simulation's random assemblies, 1000 to 1000000, default 100000 |

## Manufacturing check

The answer: `problems` and `warnings` (their numbers over all components),
`components` (those with the most problems first, then warnings) and
`left_out` (`component` or `body`, `name` and `why`: `purchased`, also for
a reference component, or `not_solid`). While a listed body or the pull is
not there at the marker the answer is `{"error": …}`, in words. A
component has:

| Field | Meaning |
|---|---|
| `component`, `name`, `bodies` | Which one, and its bodies checked. |
| `method`, `method_from`, `method_text` | The method; `query`, `chosen` (its property), `automatic` or `none`; and as the interface shows it (`Milling (automatic)`). |
| `status` | `findings`, `no_problems`, `choose_method` (none is worked out), `not_checked` (there is no check for the method), `waiting`, or `failed` with `error`. |
| `limits` | Each limit of the method: `key`, `label`, `unit` (`length`, `angle`, `number`, `count`), `value` (null: not checked), `source`, `from` (the rules', printer's or machine's name), and what it is without the caller's own: `default`, `default_source`. |
| `findings` | What is wrong, each with `kind`, `title`, `level`, `message`, `advice`, `measured`, `needed`, `measure` (what the two are: `length`, `angle`, `area`, `count`), `body`, `places` (faces by their [topological names](core.md#references-to-geometry), or the body) and the box round the place in the design, `min` and `max`. |
| `problems`, `warnings`, `notes` | Their numbers, and what else is worth saying in words. |
| `pull` | A molded component's `direction` and `from` (`given`, `automatic`). |
| `unchanged` | True when nothing it depends on changed since it was checked last: the answer is the kept one. |

## Linear and radial dimension of a body's faces

- The size a body has is `measure`'s `between.offset` of two faces and
  `a.circle.radius` of one ([Measure in the
  design](construction-measure.md#measure-in-the-design)). The draft of the
  edited faces along a pull direction is the `draft_analysis` query.

## Radius of a body's rounding

- The radius a rounding has is `measure`'s `a.circle.radius` where it is a
  cylinder ([Measure in the
  design](construction-measure.md#measure-in-the-design)).

### Insert Sheet Parts > sheet_jog

| Field | Meaning |
|---|---|
| `body`, `panel` | the sheet and the flat face to step |
| `line` | one straight sketch line on the face's front or back: the first bend's |
| `stationary_side` | `left` or `right` of the directed line: the side that stays |
| `offset` | how far the moved part steps, more than 0, measured as `measure` says |
| `measure` | `outside` (the default), `inside` or `overall`, see below |
| `angle` | both bends' angle, more than 0 and at most 90 degrees; 90 when left out |
| `position` | where the first bend lies against the line, as a Fold's (`bend_line`, `inside`, `outside`, `edge`, `bend_end`) |
| `flip` | true: the step rises towards the sheet's front instead of its back |
| `radius`, `relief`, `allowance` | of both bends, in place of the rules', as a Fold's |
| `keep_length` | true (the default): the sheet keeps its length along the fixed face; false: it is folded from the blank as it is |

**The offset** is a distance between two parallel faces. With `h` from a
surface of the fixed face to the same surface of the moved one and the
thickness `t`:

| `measure` | From, to | `offset` |
|---|---|---|
| `outside` | the fixed face's outer side, the one the step rises from, to the moved face's outer side | `h` |
| `inside` | the clear step: the fixed face's outer side to the moved face's side towards it | `h - t` |
| `overall` | the whole height, both thicknesses with it | `h + t` |

**The preview** lists `flange_sizes` as [a flange's](#flange-sizes-in-the-view):
`angle` on the first bend's axis (turning from the fixed face onto the wall,
the other way round about its `axis` with `flip`), `offset`
(`{origin, direction}`: from the surface it is measured from, where the
second bend ends), and in place of `offset`, when it is too small,
`least_offset`: the least one that fits, in mm as `measure` measures it,
rounded up to 0.001 mm.

### Exploded views > Exploded views in drawings and export

- **Measure.** The `measure` query takes `"explode": {"name": <view>,
  "time": <seconds>}` (no `time`: every step done): each pick is
  measured where the view shows it, a body by its occurrence's explode
  motion (or its own, a body of the view's component), a datum with its
  occurrence; distances, angles, axes, planes and points are in the
  design's coordinates as shown. What the view does not move is measured
  where the design has it. A view that is not there is refused (`there
  is no explode view Gone`). The application's Measure and selection
  card send the view shown (app/COMMANDS.md "Exploded views").

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; zero or more, default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

- **Bodies where they are placed.** Each body is taken where the design
  places it (an occurrence's body moved by that occurrence, like
  `measure`), and the path is in the design's coordinates. An axis or a
  direction given by a reference resolves as references do at the marker
  (in the coordinates of the component it belongs to); for an
  occurrence's own axis give `{"origin", "direction"}`.

### Interference checks > Interference at the design's places

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations
and rotations, a flexed joint's position) before the pairs are checked,
so moving an occurrence moves its bodies in the check. A component
placed twice is two bodies to check, also against each other: two
placements of one body can overlap, also in a design with a single body
definition.

What the check takes:

- `{"body": "F2.b0", "occurrence": "O1/O4"}`: that one placement (the
  path by ids or names, as `measure` takes it); an occurrence that does
  not place the body's component is refused, naming where it is placed.

## Weld symbols on drawing views

**The symbol** (`weld`, `WeldSymbol` in `core/model/src/drawing/annotate_def.rs`):

- `arrow_side`, `other_side`: each side's weld, at least one: `symbol`
  (`fillet`, `square` (I), `v`, `bevel` (half V), `y`, `u`, `j`,
  `flare_v`, `flare_bevel`, `plug` (plug or slot), `spot`, `seam`,
  `back_weld`, `backing`, `surfacing`, `bevel_root_face_left` and
  `bevel_root_face_right` (a bevel with a broad root face, its chamfer on
  the left or on the right)), `size` (a fillet's throat or leg, a groove's
  depth of preparation, a spot's or plug's diameter, a seam's width, a
  surfacing's thickness), `measure` (a fillet's only: `throat`, the
  default, or `leg`), `leg2` (a fillet's second leg where the two differ,
  beside a `size` that measures its `leg`), `penetration`, `count` (welds of an intermittent
  weld, spots, plugs: 1 to 10000), `length`, `pitch` (from one weld's
  middle to the next, more than `length`, given with it), `contour`
  (`flush`, `convex`, `concave`), `finish` (`chip`, `grind`, `hammer`,
  `machine`, `roll`, `unspecified`: its letter C, G, H, M, R, U),
  `toes_blended`. Sizes are more than 0 and at most 100000, in the
  drawing's length unit as given.

- Refused: no weld on either side, a size not more than 0, a `measure` of
  a symbol that is no fillet, a pitch not more than the length or without
  it, staggered with one side, an empty tail, `weld` on another type
  (`only a weld symbol has welds`), on a text note.

## Narrow print-in-place gaps

Parts printed in place (a hinge and its pin, a captive part)
fuse when the gap between them is under about 0.3 mm. `interference` finds
bodies that overlap; `print_min_gap` finds those that lie too close where
they do not touch. It is an analysis only: no body, feature or export
changes. The logic is Rust (`print_analysis::gap_candidates`, `gap_kind`,
`face_gap`, the query in `api/print.rs`); the distances are the kernel's
exact ones (`Kernel::measure_between` of the two whole bodies, the same
minimum distance `measure` gives, and for bodies that touch
`Kernel::face_separations`, the same distance between pairs of their
faces).

## Comments

**Targets** take the field names of the `measure` query's picks:

| `target` | Pinned to | `label` | `place` |
|---|---|---|---|
| `{"feature": "F7"}` | a timeline feature, while it is in the timeline (also rolled back or suppressed) | its name, `Hole1` | its first body's (`F7.b0`) box centre; null without one |
| `{"body": "F2.b0", "occurrence": "O1/O4"}` | a body | its name, `Body1` | its box centre |
| `{"body": …, "face": "F2:side(…)", "occurrence": …}` | a face by topological name, or its pieces after splits | `Body1 › Extrude1 side face` (the feature that made the face and its role) | a planar face's middle on its plane (as `measure` gives it), else its box's middle |
| `{"body": …, "edge": "E{…}", "occurrence": …}` | an edge | `Body1 › edge` | its middle, else a straight edge's ends' middle or a circle's centre |
| `{"body": …, "vertex": "V{…}", "occurrence": …}` | a vertex | `Body1 › vertex` | its point |
| `{"sketch": "F1", "curve": "c4"}`, `"point": "p3"`, `"constraint": "k2"`, `"dimension": "k5"` | a sketch's curve, point, constraint or dimension (constraints and dimensions share the `k` numbers) | `Sketch1 › line c4`, `Sketch1 › point p3`, `Sketch1 › horizontal k2`, `Sketch1 › dimension k5` | the middle of the points it uses as the sketch last solved |
| `{"parameter": "width"}` | a parameter, by its name: a rename (`rename_parameter`, or a value slot's `name = expression`) rewrites the target in its own undo step, so the comment follows it and is not orphaned | its name | null |
| `{"at": [x, y, z], "component": "C3", "occurrence": "O1/O4"}` | a free point in its component's coordinates (`component` empty or left out: the root), following the occurrence as an annotation's `at` does | `Point` | the point placed |
| `{"design": true}` | the whole design: a request about the design as a whole, also in an empty design before any geometry; alone (no other field, no `occurrence`); always found, so never orphaned; `false` is no target | `Design` | null |
| `{"cam_setup": 1}`, `{"cam_operation": 4}` | a CAM setup or an operation, by its `id` in `cam_setups`; alone. Ids are not given again, so a renamed or moved one keeps its comments, and a copy of an operation has none | its name, `Pocket 1` | null |
| `{"cam_pattern": 4}` | the toolpath pattern an operation is in, by that operation's id (a pattern has no id); alone. When the operation leaves the pattern, the target names another of its operations in the same undo step | its name, `Pattern 1` | null |

`occurrence` is optional as in `measure`: left out, the root's, or the
owner's only placement. In a component placed more than once, a target
without one is on every copy: `places` lists them all, `place` is the first.
`place` is mm in the design's (root's) coordinates at the marker, where a
pin goes. A target is refused when it is added or retargeted unless it is
found at the marker (`the comment's target: the face F2:end(…) is gone
from Body1`, `the feature F9 is gone`, `c99 is gone from Sketch1`,
`Extrude1 is no sketch`, `the parameter depth is gone`, `the component C5
is gone`, `the operation 9 is gone`), or when its fields are no target (`a
target is {"feature"}, …, or {"design": true}`).
