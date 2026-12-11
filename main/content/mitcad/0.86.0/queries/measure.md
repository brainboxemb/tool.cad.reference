{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "measure",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/measure.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/measure.json)

Queries \> Analysis queries

## Native reference text

Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `measure` | `a`, `b` (optional) selections | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `axis` {`origin`, `direction`} (*Measure with axes*), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material; mitcad#714) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, *Measure in the design*), `axis_distance`, `axis_points`, `center_distance` (*Measure with axes*) |

### Queries > Analysis queries

  ```json
  {"query": "measure", "a": {"body": "F2.b0", "face": "F2:end(r{c1})"}, "b": {"datum": "xy"}}
  ```

- `Document::analysis(query, json)` (C++ `analysis`) answers
  `properties`, `measure`, `interference`, `section`, `compare_step` and
  `datums` as text (`mitcad-cli`) or pretty JSON.

## Exploded views

**Measure** (mitcad#2328). The `measure` query takes `"explode": {"name":
<view>, "time": <seconds>}` (no `time`: every step done): each pick is
measured where the view shows it, a body by its occurrence's explode
motion (or its own, a body of the view's component), a datum with its
occurrence; distances, angles, axes, planes and points are in the design's
coordinates as shown. What the view does not move is measured where the
design has it. A view that is not there is refused (`there is no explode
view Gone`). The application's Measure and selection card send the view
shown (app/COMMANDS.md "Exploded views").

## Weld symbols on drawing views

**The symbol** (`weld`, `WeldSymbol` in `core/model/src/drawing/annotate_def.rs`):

- `arrow_side`, `other_side`: each side's weld, at least one: `symbol`
  (`fillet`, `square` (I), `v`, `bevel` (half V), `y`, `u`, `j`,
  `flare_v`, `flare_bevel`, `plug` (plug or slot), `spot`, `seam`,
  `back_weld`, `backing`, `surfacing`), `size` (a fillet's throat or leg,
  a groove's depth of preparation, a spot's or plug's diameter, a seam's
  width, a surfacing's thickness), `measure` (a fillet's only: `throat`,
  the default, or `leg`), `penetration`, `count` (welds of an
  intermittent weld, spots, plugs: 1 to 10000), `length`, `pitch` (from
  one weld's middle to the next, more than `length`, given with it),
  `contour` (`flush`, `convex`, `concave`), `finish` (`chip`, `grind`,
  `hammer`, `machine`, `roll`, `unspecified`: its letter C, G, H, M, R,
  U), `toes_blended`. Sizes are more than 0 and at most 100000, in the
  drawing's length unit as given.

- Refused: no weld on either side, a size not more than 0, a `measure` of
  a symbol that is no fillet, a pitch not more than the length or without
  it, staggered with one side, an empty tail, `weld` on another type
  (`only a weld symbol has welds`), on a text note.

## Minimum distance

A minimum distance is kept with `"type": "minimum_distance"` (default
names `MinDistance1`, `MinDistance2`, …):

| Field | Value |
|---|---|
| `first`, `second` | each at least one pick, as the `measure` query's selections given as fields: `{"body"}` a body, `{"body", "face" \| "edge" \| "vertex"}` a face, edge or vertex of it, each with an optional `"occurrence"` (a path from the root, `"O1/O3"`, for a body of a component placed more than once); or `{"occurrence"}` alone, a component as placed there: every body in that occurrence and in the components inside it (`""` the root: every body of the design). Datums are refused. Faces, edges and vertices follow the model by their topological names |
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
key of the measurement objects, mitcad#716), at most 1024 pairs, so a
shown analysis asked again after a change elsewhere measures nothing. Run
inside a model job, the query stops when the job is cancelled.

## Curvature comb

An item is one of:

- an edge, as `measure` takes a selection (`{"body": "F2.b0", "edge":
  "E{…}", "occurrence": "O1"}`): each curve the edge's name gives
  (`Kernel::curves_of`: lines, circles and ellipses, B-splines, helices),
  combed in its body's coordinates and moved by its occurrence's
  placement;

## Interference where the design places the bodies

The `interference` query, a kept interference check and the
`analysis_shape` request `interference` check each body where the design
places it, as `measure` and `assembly_path` do: a body of a component is
moved by its occurrence's transform (nested occurrences' translations and
rotations, a flexed joint's position) before the pairs are checked, so
moving an occurrence moves its bodies in the check. A component placed
twice is two bodies to check, also against each other: two placements of
one body can overlap, also in a design with a single body definition.

What the check takes:

- `{"body": "F2.b0", "occurrence": "O1/O4"}`: that one placement (the path
  by ids or names, as `measure` takes it); an occurrence that does not
  place the body's component is refused, naming where it is placed.

## Measure: a toroidal face's ring

The `measure` query (*Analysis queries*, *Measure with axes*) answers a
toroidal face with `torus` besides its area and its `axis`:

```json
"torus": {"major_radius": 25, "tube_radius": 5, "outer_diameter": 60,
          "inner_diameter": 40}
```

- The values describe the face's supporting torus (`Kernel::face_geometry`,
  its `Torus { major_radius, minor_radius }`), in mm in the design's
  sizes: `outer_diameter` is twice the sum of the major and the tube
  radius, `inner_diameter` twice their difference, as a drawing's
  silhouette circles of a torus seen along its axis are. A trimmed face (a
  fillet's or a rounding's part of a ring) or an imported one gives its
  whole ring; `tube_radius` is then the rounding's radius.

- A ring without an opening (its major radius not larger than its tube
  radius by more than 1e-7 mm) has no `inner_diameter`.

- A face placed by an occurrence keeps its sizes (a rigid motion or a
  mirror); a scaled placement is measured on the placed shape.

- Other picks (cylindrical faces, circular edges, spheres) have no
  `torus`; their `circle` and `axis` are as before. The text form adds
  `inner diameter`, `outer diameter` and `tube radius` to the face's line.

## Measure's live readout: boundary length and the click

The `measure` query's answer for a single face also has
`boundary_length`, in mm: the face's outer boundary and every hole's
boundary added together, each edge once; a seam (where a closed surface
such as a cylinder's meets itself) and a degenerated edge (a cone's apex)
bound nothing and are left out (`analysis::boundary_length`). Measure
shows it as **Total boundary length**. The circle's `sweep` (2π for a
full circle) tells a trimmed arc from a full circle; its chord is
`2 · radius · sin(sweep / 2)`.

```json
{"query": "measure", "a": {"body": "F4.b0", "face": "F4:end(r{c1})", "occurrence": "O1/O2"},
 "a_at": [10, 5, 20]}
→ {"a": {"kind": "face", "area": 400, "boundary_length": 80, "at": [88, 35, 61], …}}
```

Tests: `geometry_analysis` (`test_boundary_lengths`: a box face, the
same face with a hole, a cylinder's wall without its seam, a cone's side
without its apex), `core/model-tests/analysis/src/measure_click_3551_tests.rs`
(a click through two nested occurrences, a root body's, none without a
click, two numbers refused).

## Tangent distance from a line that cuts the circle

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

## A full circle keeps its cap past the radius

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

## Measure in the design

The `measure` query (*Analysis queries*) measures every selection where
the design shows it (mitcad#646), as Section Analysis cuts each
occurrence (`world`):

- **Occurrence.** A selection given as fields takes an optional
  `occurrence`: the path of occurrences from the root that places its body
  or datum (`"O1/O4"`; `""` or none for the root). The body is placed by
  that path's transform (the body is not changed): a selection alone,
  and two of one placement, are measured on the body as it is and their
  points, circles and closest points moved by the transform when it is a
  rigid motion (mitcad#981: a moved copy of a body with modelled threads
  took seconds, each time the selection card measured a face of it);
  otherwise, and for two placed apart, on a moved copy. A datum is placed
  likewise (a construction feature's datum is in its component's
  coordinates; an origin datum with an occurrence is that occurrence's
  origin). The path can also name the occurrences (`"Arm:1/Pin:2"`,
  *Selections by names and as entities*). Without `occurrence`, a body
  or construction feature of a component placed exactly once is placed
  there; one placed more than once is refused with the paths that place
  it (`body F4.b0 is in a component placed 2 times: O1/O2
  (Assembly:1/Block:1), O3/O2 (Assembly:2/Block:1); give one as
  occurrence`), and an occurrence that does not place it as well
  (`occurrence O1 does not place body F4.b0; body F4.b0 is placed at
  O1/O2 (Assembly:1/Block:1), …`). Text selections
  (`"Body1/…"`, `"F5"`) take the only placement the same way. The root's bodies
  and datums are measured as before, without a copy.

- **Design coordinates.** `point`, `circle.center` and `circle.axis` of
  each selection and `between`'s `on_a`, `on_b`, `main_points`, `distance` and `angle`
  are in the design's coordinates; lengths, areas and volumes do not
  change with the placement.

- **Offset.** When both selections are planes — planar faces (the face's
  plane as the kernel gives it, `Kernel::face_plane`) or datum planes —
  and their normals are parallel or opposite within 1e-6 rad (the
  assembly constraints' tolerance), `between` also has `offset`: the
  distance between the two planes along the normal, in mm and never
  negative. The closest `distance` stays: it is longer than the offset
  when the faces do not overlap across the normal. Planes that are not
  parallel, and bodies, edges and vertices, have no `offset`.

- **Main result (mitcad#1161).** `between.main` is `"offset"` for these
  parallel planar pairs, otherwise `"distance"`. The original `distance`
  and `on_a`/`on_b` remain the finite shapes' closest-point measurement;
  existing callers do not lose the minimum. `main_points: [[x,y,z],
  [x,y,z]]` gives the main dimension's endpoints in design coordinates.
  For a plane gap they are perpendicular to the planes: the closest
  common projection when minimum and gap agree within 1e-6 mm, otherwise
  the first face's middle (or datum origin) and its foot on the second
  plane. `mitcad-cli measure` and text analysis label the selected value
  `Distance: … mm (main: offset|distance)` and add `Minimum distance`
  only when it differs by more than 1e-6 mm; the raw Offset remains in
  the text output for callers that read that field.

- **The app.** Measure sends each pick's occurrence, labels the main
  value **Distance**, adds **Minimum distance** immediately below only
  when distinct, and draws the line between `main_points`. The selection
  card sends the occurrence too.

## Selections by names and as entities

The `measure` query's selections (*Analysis queries*, *Measure in the
design*) also take what an agent has at hand without looking up ids
first, and every refusal names the values that would be taken
(mitcad#985; `api::analysis` `resolve_selection`, `occurrence_path`,
`selection_transform`):

- **Occurrence paths by names.** `occurrence` is a path from the root by
  occurrence ids (`"O1/O4"`), by the occurrences' names as the
  `components` query gives them (`"Arm:1/Pin:2"`), or
  both mixed (`"O1/Pin:2"`); spaces around the `/` do not
  matter. A name matches in any case, and a component's name alone
  (`"Arm/Pin:2"`) matches its occurrence where that
  component is placed only once. The answer gives the path resolved, by
  ids: `a.occurrence` and `b.occurrence` (`"O1/O4"`) for each selection
  that gave one. A name that matches nothing where the path has got to is
  refused with the occurrences there (`invalid occurrence path “…”:
  there is no occurrence Block:9 in Assembly; its occurrences are
  O1/O2 (Assembly:1/Block:1), O1/O3 (Assembly:1/Block:2)`), and one that
  matches several likewise (`'Block' in Assembly is any of …`).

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

## Bounded face separation

The `measure` query accepts optional `"face_range": true` with two face
selections `a` and `b` (mitcad#661). Without it the existing result is
unchanged. With it, `between.maximum_distance` is either the exact
**symmetric Hausdorff distance**, in mm, or `null` when that maximum is
unavailable. This is the largest nearest-face gap in either direction:
`max(max(p in A) min(q in B) |p-q|, max(q in B) min(p in A) |p-q|)`.
It is not the largest distance between an arbitrary pair of points.
Matching parallel plates therefore have the same minimum and maximum,
without including a plate's diagonal.

## Measure with axes

The `measure` query (*Analysis queries*) also works with axes
(mitcad#647). The model takes each pick's geometry from the kernel's
descriptions (`Kernel::face_geometry`, `Kernel::edge_geometry`,
`Kernel::vertex_point`, `Kernel::face_plane`), places it by its
occurrence (*Measure in the design*) and works out the rest itself
(`api::measure_axes`):

- **Axis.** A selection with an axis gets `axis`: `{"origin": [x, y, z],
  "direction": [dx, dy, dz]}` in the design's coordinates, the direction
  a unit vector. A cylindrical or conical face: its axis through the
  `origin` the kernel gives (the axis point nearest to the face's centre
  on the OCCT kernel, the direction along its largest component); a
  toroidal face: through its centre; a circle or an arc: through its
  centre along its normal; a construction or origin axis: through its
  origin. Planar faces, straight edges, vertices, spheres and
  bodies have none.

- **Angle.** `between.angle` is the kernel's where it has one (two planar
  faces' normals 0 to π, straight edges, a straight edge and a planar
  face, as before); otherwise for every pair with a normal (a planar face,
  a datum plane), a direction (a straight edge) or an axis: two axes or
  an axis and an edge 0 to π/2, an axis against a plane 0 to π/2 from the
  plane. Null when either has none (a vertex, a body, a sphere).

- **Axis distance.** With an axis on one side at least, `axis_distance`
  (mm) and `axis_points` (`[on a, on b]`): another axis or a straight
  edge's line — parallel within 1e-6 rad: their distance, from `a`'s
  axis point (or its foot on `a`'s axis) across; skew: the common
  perpendicular's length and ends; meeting: 0 and the point twice; a
  vertex, a construction point or a sphere's centre: the perpendicular
  distance from the axis and the foot; a plane parallel to the axis: the
  offset, from the axis point to its foot on the plane; a plane across
  the axis: no distance (its `angle` tells). The closest `distance` stays
  (between the surfaces of two cylinders, not their axes).

- **Centre distance.** Two circles or arcs: `center_distance`, the
  distance of their centres.

- **Text.** The text form (`mitcad-cli analysis`, `mitcad-cli measure`)
  adds `axis through [..] along [..]` to a selection's line and
  `Axis distance: <d> mm, from [..] to [..]` and `Centre distance: <d>
  mm`.

## Measurement objects

Measurements kept in the design (mitcad#649; since mitcad#702 they are
[Annotations](#annotations), and these commands are their short forms;
`core/model/src/document/annotations.rs`, `api/measurements.rs`): the
application's Annotations window. Each has a `name` (`Distance1`, `Angle1`,
…), a `color` (`#rrggbb`, or `auto`: [Annotations' look](#annotations-look-text-height-auto-colour-and-placement)), a light bulb (`visible`), the `kind` of value
it shows and one or two picks `a` and `b`, given as the `measure` query's
selections as fields (*Analysis queries*: `{"body", "face" | "edge" |
"vertex", "occurrence"}` or `{"datum", "occurrence"}`). The picks refer to
geometry by topological names, so a measurement follows the model: it is
measured at the timeline marker whenever it is asked for, as the `measure`
query measures its picks (in the design's coordinates, *Measure in the
design*, *Measure with axes*).

When the values are worked out (mitcad#716):

- Two planar faces in parallel planes are measured from a few points of
  each (a point inside it, its vertices) whose foot on the other's plane
  lies in the other face: the gap of the planes, with that point and its
  foot as the closest points, instead of the general distance of every
  edge and vertex of the two faces (seconds for two walls with rows of
  holes); when no such point is found, the general distance. The
  `measure` query's two faces take the same way.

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
| `{"parameter": "width"}` | a parameter, by its name: a rename (`rename_parameter`, or a value slot's `name = expression`) rewrites the target in its own undo step, so the comment follows it and is not orphaned (mitcad#1305) | its name | null |
| `{"at": [x, y, z], "component": "C3", "occurrence": "O1/O4"}` | a free point in its component's coordinates (`component` empty or left out: the root), following the occurrence as an annotation's `at` does | `Point` | the point placed |
| `{"design": true}` | the whole design (mitcad#2010): a request about the design as a whole, also in an empty design before any geometry; alone (no other field, no `occurrence`); always found, so never orphaned; `false` is no target | `Design` | null |

`occurrence` is optional as in `measure`: left out, the root's, or the
owner's only placement (a component placed more than once needs one).
`place` is mm in the design's (root's) coordinates at the marker, where a
pin goes. A target is refused when it is added or retargeted unless it is
found at the marker (`the comment's target: the face F2:end(…) is gone
from Body1`, `the feature F9 is gone`, `c99 is gone from Sketch1`,
`Extrude1 is no sketch`, `the parameter depth is gone`, `the component C5
is gone`), or when its fields are no target (`a target is {"feature"}, …,
or {"design": true}`).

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

## Narrow gaps between bodies printed in place

mitcad#1519: parts printed in place (a hinge and its pin, a captive part)
fuse when the gap between them is under about 0.3 mm. `interference` finds
bodies that overlap; `print_min_gap` finds those that lie too close where
they do not touch. It is an analysis only: no body, feature or export
changes. The logic is Rust (`print_analysis::gap_candidates`, `gap_kind`,
`face_gap`, the query in `api/print.rs`); the distances are the kernel's
exact ones (`Kernel::measure_between` of the two whole bodies, the same
minimum distance `measure` gives, and for bodies that touch
`Kernel::face_separations`, the same distance between pairs of their
faces, mitcad#1672).

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

- **Bodies where they are placed.** Each body is taken where the design
  places it (an occurrence's body moved by that occurrence, like
  `measure`), and the path is in the design's coordinates. An axis or a
  direction given by a reference resolves as references do at the marker
  (in the coordinates of the component it belongs to); for an
  occurrence's own axis give `{"origin", "direction"}`.
