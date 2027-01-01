{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "construction_plane",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/construction_plane.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/construction_plane.json)

Feature definitions \> construction\_plane, construction\_axis, construction\_point

## Native reference text

### construction_plane, construction_axis, construction_point

```json
{"type": "construction_plane", "definition": {"type": "offset", "plane": "xy", "distance": 10}}
```

An axis where two planes meet, here the origin planes XY and XZ (the X
axis):

```json
{"type": "construction_axis", "definition": {"type": "two_planes", "plane1": "xy", "plane2": "xz"}}
```

Named `Plane1`, `Axis1`, `Point1`; they make no bodies. Their result is a
datum, which follows parameter edits and is cached like a body. The
`preview` of a construction feature adds its `datum` (the `datum` query's
form). Inputs that do not fit (parallel lines, collinear points, lines that
pass each other) fail the feature with a message.

| Feature | `definition.type` | Fields | Result |
|---|---|---|---|
| plane | `offset` | `plane`, `distance` | the plane moved along its normal |
| plane | `angle` | `line`, `angle`, `plane` | through the line, the plane turned about the line (right-handed) |
| plane | `tangent` | `face` (cylinder or cone), `angle`, `plane`, `offset` (optional) | touching the face where the plane's normal, turned about the axis, leaves it; `offset` (mm, slot `definition.offset`; missing is 0) moves it along its normal: positive away from the face, negative into it |
| plane | `midplane` | `plane1`, `plane2` | halfway (parallel: the first's normal) or the bisector with normal n1 - n2 |
| plane | `two_edges` | `line1`, `line2` | lines in one plane; normal d1 × d2 |
| plane | `three_points` | `point1`, `point2`, `point3` | normal (p2 - p1) × (p3 - p1), x along p2 - p1 |
| plane | `edge_and_point` | `line`, `point` | normal d × (p - o) |
| plane | `tangent_at_point` | `face` (a face, or a plane: an origin plane, a construction plane or a fixed plane, which stands for a planar face), `point`, `offset` (optional) | tangent where the face is nearest to the point; `offset` as for `tangent`, along the face's outward normal (on a plane: that plane through the point's projection onto it, its normal the plane's normal, and `offset` along that normal) |
| plane | `along_path` | `path`, `distance`, `physical` | normal to the path at a fraction (slot `definition.fraction`, unitless) or with `physical` at a length in mm (slot `definition.distance`); the path as [Paths](#paths) says; a corner takes the tangent of the curve before it |
| plane | `lying_along_path` | `path`, `distance`, `physical` | through the path's point there, its `x_axis` the path's tangent, square to the plane the path turns in ([Plane Lying Along Path and Plane Normal to Line](#plane-lying-along-path-and-plane-normal-to-line)) |
| plane | `normal_at_point` | `path`, `point` | normal to the path where it is nearest to the point |
| plane | `normal_to_line` | `line`, `point` | through the point, its normal along the line's direction ([Plane Lying Along Path and Plane Normal to Line](#plane-lying-along-path-and-plane-normal-to-line)) |
| plane | `fixed` | `origin`, `x_axis`, `y_axis` (numbers) | a non-parametric plane (`setByPlane` in .f3d designs, the importer's fallback) |
| plane | `offset_through_point` | `plane`, `point` | parallel to the plane through the point (the plane's frame moved along its normal) |
| plane | `flange_wall` | `origin`, `x_axis`, `y_axis` (numbers) | the wall of the sheet-metal flange whose profile sketch lies on it, worked out again at every recompute ("A flange's profile sketch"); the numbers until a flange names such a sketch |
| plane | `perpendicular_at_point` | `face` (a face or a plane, as for `tangent_at_point`; on a plane: through the point's projection onto it, containing its normal), `point`, `angle` (optional), `reference` (optional) | square to the face where it is nearest to the point: through that face point, containing the face's outward normal there (its `y_axis`), its `x_axis` along the reference direction projected onto the face's tangent plane at the point and turned about the normal by `angle` (radians, right-handed; slot `definition.angle`, missing is 0); the normal is x × y. `reference` is an axis, a straight or circular edge, a sketch line or a face of revolution (its line's direction) or a plane or planar face (its normal); without one, the first of the origin axes X, Y, Z that is not along the normal. A reference along the normal is refused. Planar, cylindrical, conical, spherical, toroidal and free-form faces |
| axis | `circular_face` | `face` (cylinder, cone, torus) | its axis (along its largest component) |
| axis | `perpendicular_at_point` | `face` (a face or a plane, as for `normal_to_face_at_point`), `point` | the face normal at the face point nearest to the point (on a plane: through the point's projection onto it, along its normal) |
| axis | `normal_to_face_at_point` | `face` (a face, or a plane: an origin plane, a construction plane or a fixed plane, which stands for a planar face), `point` | through the point, along that normal |
| axis | `two_planes` | `plane1`, `plane2` | their intersection, along n1 × n2 |
| axis | `two_points` | `point1`, `point2` | from the first to the second |
| axis | `edge` | `edge` (a line) | along the edge |
| axis | `parallel_through_point` | `line` (an origin or construction axis, a straight edge, a sketch line, a fixed axis), `point` | through the point, along the line's direction; a point on the line gives the same axis as `edge` |
| axis | `fixed` | `origin`, `direction` | a non-parametric axis |
| point | `point` | `point` | a vertex or another point |
| point | `two_edges` | `line1`, `line2` | where the lines (extended) meet |
| point | `three_planes` | `plane1`, `plane2`, `plane3` | their common point |
| point | `center` | `entity` (circle edge, sphere or torus face) | its centre |
| point | `edge_and_plane` | `line`, `plane` | where the line meets the plane |
| point | `along_path` | `path`, `distance`, `physical` | as the plane along a path |
| point | `average` | `points` (two or more) | the mean of the points ([Point at the Average of Points](#point-at-the-average-of-points)) |
| point | `body_center` | `body` | a body's volume centroid ([Point at Body Center of Mass](#point-at-body-center-of-mass)) |
| point | `fixed` | `point` | a non-parametric point |
| point | `face_offset` | `at` (a placement's face form) or `face` with `near`, `offset` | a base on a plane or a face moved `offset` along the normal there ([Points offset from a face and at coordinates](#points-offset-from-a-face-and-at-coordinates)) |
| point | `coordinates` | `frame`, `x`, `y`, `z` | along the axes of the component's origin or a frame ([Points offset from a face and at coordinates](#points-offset-from-a-face-and-at-coordinates)) |

A plane's frame (`x_axis`, `y_axis`) is what a sketch on it uses: offsets
and angles move the reference frame; other planes take the model X axis
projected onto them (Y when X is along the normal).

#### Geometry of other components

A construction plane, axis or point may take the faces, edges, vertices
and bodies its definition names from bodies of other components: `"links":
{"F2.b0": {"source": "O1", "target": ""}}` (an `OccurrenceLink` per body,
as an extrusion's `object_links`, [Geometry of other
components](sketch-projections.md#geometry-of-other-components)) reads the body in its
component and moves it into the datum's coordinates by the occurrences'
placements at the datum's point of the timeline, so that a midplane
between faces of two components, an axis through an edge of another
component, a point at its vertex, an axis or point on its face lie where
the design places them and follow when they move. Without a link another
component's body is out of reach and the feature fails. The application's
Construct commands send a link for each face, edge or vertex picked in an
occurrence of another component than the one the datum is made in (the
active one, or an edited datum's own), with `target` the occurrence the
view shows that component at, so the other component does not have to be
activated.

A construction plane, axis or point of another component is made in
that component's coordinates, so without a link a construction feature
that names one in its definition (`"plane": "F5"`) is refused, as any
feature using another component's sketch or construction geometry (F6:
"Plane1 is in Motor; a feature of Frame cannot use it"). `"datum_links":
{"F5": {"source": "O1", "target": "O2"}}` (an `OccurrenceLink` per datum
feature) lets it through and moves the datum into the plane's, axis's or
point's coordinates by the placements, as `links` moves a body, so that an
offset plane from another component's plane or an axis through its axis
lies where the design shows it and follows when its occurrence moves. A
link whose source occurrence shows another component than the datum's is
refused ("Plane1 is in Motor, not in Frame, where the link O2 leads"; at
recompute, after later edits, the feature fails). The application's
Construct commands send a link for each construction datum of another
component than the one the new datum is made in.

A sketch of another component named in the definition (a sketch line,
point or path, `{"sketch": "F3", "curve": "c1"}`) is likewise made in
its own component's coordinates and refused without a link (F6).
`datum_links` takes a link keyed by the sketch too (`"datum_links":
{"F3": {"source": "O1", "target": "O2"}}`): it lets the sketch through,
and the sketch's frame is moved by the placements, its curves and points
with it, so an axis along another component's sketch line, a point at its
sketch point or a plane along its sketch curve lies where the design shows
that sketch. A link whose source shows another component than the
sketch's is refused as for a datum. The Construct commands send a link
for each sketch of another component.

A derived part's own mount frame (`{"mount": "F7:mount(end_b)"}`) is in
the coordinates of the part's component, and `datum_links` takes a link
keyed by the part (`"datum_links": {"F7": {"source": "O1", "target":
"O2"}}`): the frame is moved by the placements, so a plane, axis or point
on it lies where the design shows the frame and follows when the part's
occurrence moves. When a feature is made, edited or moved to another
component, such a frame of another component is refused without a link
("the mount frame is in another component and has no link to where the
design shows it: pick the frame again"), and so is a link whose source
shows another component than the part's ("the link of the mount frame
leads to another component than the one with the frame: pick the frame
again"; at recompute the feature fails). A design saved with an unlinked
one opens, the frame read as if the two components were placed alike,
until the feature is edited. A joint origin of another component, linked by
its own uid, gives the same plane, line and point.

`datum_links` follow reparenting, copies and moves as `links` do, and count
as references for the design policy.

#### How the references read edges and faces

An edge is a line where it runs straight, whatever curve the kernel
stores it as: a B-spline or Bezier edge whose poles lie within 1e-6 mm of
the segment between its ends is a line to `line`, `line1`, `line2` and
`edge` (the kernel's `edge_geometry`), as a planar spline face is a plane
to `plane`. The straight edges and planar walls of a sheet body with a
bend (a Fold, a Convert to Sheet Metal with bends) are such splines, so
datums on them work as on a solid's and follow the sheet when it changes
(`tools/cli/tests/sheet_datums.json`: each datum on a converted plate, a
converted channel and a folded sheet, within 1e-6 mm, after the plate's
length and the fold's angle change too).

Every reference that takes a plane reads a flat face alike, whatever
surface the kernel stores: a face within 1e-6 mm of a plane is that plane
(its normal out of the material) as Mirror's `plane`, a construction
feature's plane, a sketch plane (with the face's edges as the sketch's
references), Split Body's and Split Face's `tool` (extended along its
plane), Draft's fixed plane, Align's `plane`, an extrusion's `start` or
`to_object` face, a hole's end face and the faces whose middle
`Kernel::face_plane` gives (holes and joints on a face) (`face_geometry`,
and `detail::reference_plane` in `geometry/src/face_select.cpp`). A face
that is not flat (a bend's surfaces, the side of a bend whose boundary is
not square to the bend line) is refused: `face … is not planar (bspline)`.
`tools/cli/tests/sheet_face_planes.json` mirrors a block about the flat
faces of a converted plate, a converted channel and a folded sheet (its
B-spline walls among them), splits, aligns, sketches and extrudes on a
wall, and checks that the images follow the sheets when the channel's
height and the fold's angle change, within 1e-6 mm.

A face is round where it is round, whatever surface the kernel stores it
as: a face whose stored surface (an extrusion of a circle, a revolution, a
B-spline or Bezier surface) lies within 1e-6 mm of a cylinder, cone,
sphere or torus all over the face is that one to every reference that
reads a face's surface through `Kernel::face_geometry` (Axis Through
Cylinder/Cone/Torus' `face`, a point's `center` on a sphere or torus,
joint and mount frames, section picks, helix and coordinate system
references) and to `Kernel::face_cylinder` (Bearing, thread fits, hole
callouts); an edge within 1e-6 mm of a circle is that circle to
`Kernel::edge_geometry` (a point's `center`, joint frames on a circular
edge). The walls of holes in a sheet body with a bend are such B-spline
cylinders and their rims B-spline circles once a sheet feature (a Hole, a
Flange) has rebuilt the body, also where the hole was cut by Sketch +
Extrude Cut. The recognition is OCCT's (`GeomConvert_SurfToAnaSurf`,
`GeomConvert_CurveToAnaCurve`), checked again over the face or edge
(`geometry::analytic_surface` and `geometry::is_circular` in
`geometry/src/datum.cpp`). The `faces` and `edges` queries read such items
the same way ([Faces and edges with
geometry](core.md#faces-and-edges-with-geometry)); `Kernel::face_geometries`
and `Kernel::edge_geometries`, which the imports and sheet features read
large bodies with in one pass, give them their stored type.
`tools/cli/tests/round_faces_recognised.json` takes the walls of a cut and
a Hole in a plate and in a sheet's flange as axes, the flange wall's rim
as a centre point, and a cut wall in each as a Cylindrical joint's origin.

#### Paths

The `path` of `along_path` (plane and point), `lying_along_path` and
`normal_at_point` is one of:

- edges of a body (`{"body": "F2.b0", "edges": [...]}`); also free edges
  picked by their `openings` (the rim an Unstitch or a deleted face
  leaves, a trimmed surface's cut edge): such a path is joined end to end
  as a sweep's path of edges is and measured along its pieces as an
  Intersection Curve's is (a fraction, a length, or the point nearest to
  another). References resolved at the
  timeline marker outside a recompute (`DocResolver`) have no free edges:
  there such a path says that the open edges are not available;
- a sketch curve (`{"sketch", "curve"}`), or `{"sketch": "F1", "curves":
  ["c1", "c2"]}`, two or more curves of a sketch joined end to end,
  running from the free end of the first listed curve (the first curve's
  own direction round a closed chain). The curves may be lines, arcs,
  circles, ellipses, elliptical arcs and splines (control-point and
  fit-point ones); lines, arcs and circles alone are measured exactly,
  a path with ellipses or splines along them as a 3D sketch's path is
  (`sketch_spline_run`, `core/model/src/features/geom_ref.rs`);
- a fixed line; a 3D sketch's route or an Intersection Curve.

Fractions and lengths beyond a path's ends continue straight along the
end tangent.

Free edges on paths are tested by
`core/model-tests/features-profile/src/free_edge_axis_tests.rs` (a
construction point and plane along a free edge); the app's side:
`app/COMMANDS-2.md`, "Free edges as axes and along paths".

#### Plane Lying Along Path and Plane Normal to Line

- **Plane Lying Along Path**: `{"type": "lying_along_path", "path":
  <path>, "distance": <fraction>}` (with `"physical": true` the distance
  is a length in mm), the slots as `along_path`'s. The plane goes through
  the path's point there, its `x_axis` the path's tangent, and stands
  square to the plane the path turns in, facing out of the way the path
  turns in all: the path's directions are read at 16 even steps along it
  (a step that turns a right angle or more is halved), the turns between
  neighbouring ones, each counted the same way round as the widest, give
  the path's plane, and their sum which way it turns (on a loop out of
  the loop; an open path that turns as much each way faces out of its
  first bend). On a path of a body's edges, a face beside the edge at the
  point whose outward normal lies within 60 degrees of that normal decides
  the side instead: the plane faces out of the material, on a hole's rim
  too. It is worked out again on every recompute, so it follows the path.
  A straight path is refused ("a straight path turns in no plane for the
  plane to lie in"), and so is a point where the path runs square to its
  plane. The path is any path `along_path` takes.
- **Plane Normal to Line**: `{"type": "normal_to_line", "line": <line>,
  "point": <point>}`: through the point, its normal along the line's
  direction, with the default x axis. The line is an axis reference: a
  construction or origin axis, a straight edge or sketch line, a circular
  edge or a face of revolution (its axis), a fixed axis.

```json
{"type": "construction_plane", "definition": {"type": "lying_along_path",
 "path": {"body": "F2.b0", "edges": ["E{F2:end(r{c1})|F2:side(c1)}"]},
 "distance": 0.25}}
{"type": "construction_plane", "definition": {"type": "normal_to_line",
 "line": "F4", "point": {"point": [3, 4, 6]}}}
```

The `.solidcraft` import maps SolidCraft's plane lying along its path and
its plane square to a construction axis, a round face's or a round edge's
axis (formats 80 and 64) onto them (`core/import-solidcraft/docs/solidcraft.md`);
the Construct menu has no tool for them.

Code: `PlaneDefinition::LyingAlongPath`, `PlaneDefinition::NormalToLine`,
`lying_along`, `path_directions`
(`core/model/src/features/construction/plane.rs`), `sketch_spline_run`
(`core/model/src/features/geom_ref.rs`).
Test: `a_plane_lying_along_a_path_faces_out_of_its_turn`
(`core/model-tests/features-construction/src/construction_tests.rs`).

#### Point at the Average of Points

A `construction_point` may stand at the average (the centroid) of two or
more points: `{"type": "construction_point", "definition": {"type":
"average", "points": [<point>, <point>, …]}}`. Each point is a point
reference as the other definitions take one: a vertex, a construction
point, the origin point, a sketch point, a circular edge (its centre), a
straight one (its middle) or a fixed point. The point is the mean of their
positions, whatever their order, found again on every recompute, so it
follows them as they move. Fewer than two points are refused ("a point at
the average of points needs two or more points"), and a point listed twice
is refused as for the other definitions.

```json
{"type": "construction_point", "definition": {"type": "average",
 "points": [{"sketch": "F1", "point": "p2"}, "origin", "F4"]}}
```

The `.solidcraft` import maps SolidCraft's point at the average of points
(format 67) onto it (`core/import-solidcraft/docs/solidcraft.md`); the
Construct menu has no tool for it.

Code: `PointDefinition::Average`
(`core/model/src/features/construction/point.rs`).
Test: `a_point_at_the_average_of_points_follows_them`
(`core/model-tests/features-construction/src/construction_tests.rs`).

#### Point at Body Center of Mass

A `construction_point` may stand at the center of mass of one body:
`{"type": "construction_point", "definition": {"type": "body_center",
"body": {"body": "<body>"}}}`. The point is the body's volume centroid as
the kernel measures it (`Kernel::mass_properties`' `center`), at uniform
density: the body's material is not used, so the point is the same with
and without one. It is found again on every recompute, so it follows
upstream edits of the body and Moves before it. A body of another
component is read through the point's `links`, as a face of another
component is ([Geometry of other components](#geometry-of-other-components)):
`"links": {"<body>": {"source": "<occurrence>"}}`, and the point follows
that occurrence's placement. The point is a point like the others:
`sketch.project` takes it (`{"datum": "<uid>"}`) and the planes and axes
through points take it.

```json
{"type": "construction_point", "definition": {"type": "body_center", "body": {"body": "F1.b0"}}}
{"type": "construction_point", "definition": {"type": "body_center", "body": {"body": "F2.b0"}},
 "links": {"F2.b0": {"source": "O1"}}}
```

- `body` is a body reference (`Want::Body`, `core/model/src/features/geom_ref.rs`);
  anything else is refused before the feature is added (`origin is not a
  solid body`, `Point1 (F4) is a construction point, not a solid body`);
  whether the body is a solid is known when the point is evaluated.
- When it is evaluated, a surface body, a mesh body or a body without
  volume makes the point fail: `a point at a body's center of mass needs a
  solid body; the body picked is a surface body` (`… a mesh body`, `… has
  no volume`). A body gone at the point's place in the timeline marks it
  failed as for the other point forms.

Code: `PointDefinition::BodyCenter` and `body_center`
(`core/model/src/features/construction/point.rs`); the UI command is
`construct.point_body_center` (`app/COMMANDS.md`).
Tests: `core/model-tests/features-construction/src/body_center_4148_tests.rs`
(the mock kernel: at the box's center and Physical Properties' center of
mass, the same with a material, following an upstream edit, a Move and
its component's occurrence, saved and reopened, undo and redo, projected
into a sketch, an axis and a plane through it, a surface body and a body
gone upstream) and the real kernel's `cli.point_body_center`
(`tools/cli/tests/point_body_center.json`: a box, a revolved triangle
and an L-shaped plate of another component within 1e-6 mm of their
centers of mass, the plate's following its occurrence and an upstream
edit, a surface body refused).

#### Points offset from a face and at coordinates

Two definitions of `construction_point` give the points a cable or a pipe
is routed through. Both are construction points as the others are: Flex
items attach nodes to them (`on`), Hole and the parts placed by a pick
take them as points, and a 3D sketch links its points to them (below).

**`face_offset`** (Construct › Point Offset from Plane or Face): a base
point on an origin plane, a construction plane or a face, moved `offset`
(mm, either sign; `definition.offset`) along the normal there.

- On a plane or a planar face the base is `at`, a placement's face form
  ([Placement by picked geometry](holes-machine-elements.md#placement-by-picked-geometry)): `face`
  at `offset1` and `offset2` (`definition.at.offset1`, `…offset2`) from
  the lines `edge1` and `edge2`, on an origin plane from its own axes;
  `near` gives the lines' sides on a plane. The base is where a hole's
  By Pick of the same `at` puts the hole (the `place_frame` query's
  `origin`), the normal its `axis`; `flip` turns the normal round, `align`
  turns nothing on a point, and `at` takes no `offset` of its own (the
  point's `offset` is the distance from the plane).
- On a curved face (or any face or plane) `face` with `near`, the point
  picked in the feature's component's coordinates: the base is the face's
  point nearest to `near` and the normal the face's outward normal there
  (`Kernel::face_point_normal`; a plane stands for its whole plane, as
  everywhere). The base follows the face as long as `near` finds it.
- Exactly one of `at` and `face` with `near`: anything else is refused, as
  is an `at` that is not a point on a plane or a planar face.

```json
{"type": "construction_point", "definition": {"type": "face_offset", "offset": 5,
  "at": {"face": {"body": "F1.b0", "face": "F1:top"},
         "edge1": {"body": "F1.b0", "edge": "E{F1:side0|F1:top}"}, "offset1": 10,
         "edge2": {"body": "F1.b0", "edge": "E{F1:side3|F1:top}"}, "offset2": 15}}}
{"type": "construction_point", "definition": {"type": "face_offset", "offset": -10,
  "face": {"body": "F1.b0", "face": "F1:side(c2)"}, "near": [60, 20, 40]}}
```

**`coordinates`** (Construct › Points from Coordinates): `x`, `y` and `z`
(mm; `definition.x`, `…y`, `…z`) from the origin of `frame` along its axes.
`frame` is `"origin"`, the component's own origin and axes, or a frame of a
plane datum: a Coordinate System, a joint origin, an origin or construction
plane, a planar face (its origin, its x and y axes, its normal as z). An
axis or anything else is refused. Each point is a feature of its own with
its own `frame` and values; the panel's OK adds its rows as one undo step
(`merge_undo`). Reorient Design turns the values of points in the
component's own frame with its axes, as a Move's X, Y and Z.

```json
{"type": "construction_point", "definition": {"type": "coordinates", "frame": "origin",
  "x": 10, "y": -5, "z": 0}}
{"type": "construction_point", "definition": {"type": "coordinates", "frame": "F4",
  "x": "run_x", "y": 0, "z": 7.5}}
```

A 3D sketch's point linked to a construction point (the source
`{"datum": "F7"}`): [Sources of linked
references](sketch-3d.md#sources-of-linked-references). Converted to a
planar sketch, it becomes the projection of the point ([Construction
planes, axes and points as sketch
references](#construction-planes-axes-and-points-as-sketch-references)).

Code: `PointDefinition::FaceOffset` and `PointDefinition::Coordinates`
(`core/model/src/features/construction/point.rs`), `SpatialSource::Datum`
(`core/sketch/src/spatial.rs`, `source_geometry` in
`core/model/src/features/spatial_sketch.rs`), the commands
`pointOffset` and `pointsFromCoordinates`
(`app/commands/ConstructCommands.cpp`), the 3D sketch's linked-point snap
(`Sketch3dController::addPickedCandidates`).
Tests: `core/model-tests/features-construction/src/point_offset_tests.rs`
(the base on XY, an offset plane and a block's top against the
`place_frame` of the same placement with offsets 0, 5 and -5, Flip; a
taller block, the offset and a distance edited; a sphere face along its
normal at the pick; refusals; rows in the component's frame and in a
Coordinate System turned a quarter, the frame and a value edited, saved and
opened again, one undo for the batch; refused frames; a Flex item routed
through both kinds; a 3D sketch line linked to both, its Pipe made again
when they move), `core/sketch/src/spatial_tests.rs`
(`linked_sources_round_trip_and_keep_their_kind`) and
`app/tests/sketch3d_model.cpp` (the source in words).

#### Path limits in the preview

The preview of a `construction_plane` of type `along_path` and of a
`construction_point` of type `along_path` (`add_feature` and
`edit_feature`) reports, beside its `datum`, where its path begins and
ends and where the datum stands on it, for the panel's markers at
Distance 0 and 1 and its Distance handle (an arrow for a point) that drags
the datum along the path:

```json
"datum": {"type": "point", "point": [25, 0, 0]},
"path_limits": {"start": [0, 0, 0], "end": [60, 40, 0], "length": 100, "closed": false,
                "at": 25, "tangent": [1, 0, 0]}
```

- `start`, `end`: the path's points at the fractions 0 and 1 (with
  `physical`, at the lengths 0 and `length`), through the same path
  evaluation as the datum (`EvalContext::path_point`): the chain's order,
  `reversed` (its stored direction), the occurrences the path is linked
  from; in the datum's coordinates, as `datum.origin` is.
- `length`: the path's length in mm, as its fractions measure it
  (`resolve_path_length`, `core/model/src/features/geom_ref.rs`): the sum of
  a sketch chain's pieces, a 3D sketch's route or an Intersection Curve
  measured along it; for a path of body edges how far the fraction 2 lies
  past the fraction 1 along the end tangent, as the kernel's chain goes on
  straight past its end.
- `closed`: the two points one, within the join tolerance of where they
  lie (`join_tolerance_of`): a closed sketch chain, a circle, a closed
  route.
- `at`: how far along the path the datum stands, in mm from its start:
  the `distance` times `length`, or with `physical` the `distance` itself.
  The value the preview was made with, so that the handle starts from the
  place the preview shows (not from a value typed since).
- `tangent`: the path's unit tangent there, the way the distance grows,
  in the datum's coordinates (for a plane its normal before `flip`; with
  `flip` the `datum`'s normal points against it).

Left out for the other construction planes and points and for coordinate
systems, and when the limits cannot be told (the datum is made all the
same). Not kept in the result store (construction features are not
storable). Nothing in the saved definition changes.

Code: `PathLimits`, `path_limits` and `PathLimits::standing_at`
(`core/model/src/features/construction/plane.rs`),
`ConstructionPointDef::evaluate`
(`core/model/src/features/construction/point.rs`),
`Extras::path_limits`, `Document::preview_path_limits`
(`core/model/src/document/datums.rs`), `checked_preview`
(`core/model-api/src/lib.rs`). Tests: `core.model-tests.api`
(`plane_along_path_limits_3529_tests.rs`: a sketch chain listed both ways
and reversed, one curve, a fixed line, a circle, a sketch on XZ, an edit's
preview, other planes without; `plane_along_path_handle_3895_tests.rs`: a
chain's first edge and past its corner, Physical Distance, Reverse Normal
turning the normal and not the tangent, a reversed path, an edit's
preview; `point_along_path_handle_4639_tests.rs`: a chain's first line and
past its corner, Physical Distance, a reversed path, an edit's preview
with the definition's keys unchanged, a point from coordinates and a
coordinate system without limits). The panel:
[app/COMMANDS.md, Drag handles of construction points and Coordinate System](../../../../app/COMMANDS.md#drag-handles-of-construction-points-and-coordinate-system-mitcad4639).

#### Display size and Keep Screen Size

How large the application draws a construction plane or axis is its
display size ([Display size of planes and
axes](app-and-agents.md#display-size-of-planes-and-axes),
`set_datum_display_size`); where it is drawn without one is the `drawn`
of the [datum queries](#datum-queries-datums-and-datum). The size can be
given with the feature, in the same undo step, and a plane or axis can be
drawn at a size on the screen instead of in millimetres.

| Command | Fields | Result |
|---|---|---|
| `set_datum_screen_size` | `uid` (a construction plane or axis), `on` (true: drawn at a size on the screen; false: in millimetres) | undo step `Keep Screen Size Plane1` / `Model Size Plane1` unless nothing changes; nothing recomputed |
| `set_datum_display_offset` | `uid` (a construction plane), `offset` (`[x, y]`, mm along the plane's `x_axis` and `y_axis` from the middle of where it is fitted, each at most 1 000 000 either way; null, left out or `[0, 0]`: back there) | undo step `Move Plane1` unless nothing changes; nothing recomputed; another feature is refused (`Axis1 has no display position: …`) |

- A **display size** is one number (a plane's square's side, an axis's
  length) or, for a plane only, `[width, height]` along the `x_axis` and
  `y_axis` of its `drawn` `rect`. `[40, 40]` is kept as `40`. The type is
  `DisplaySize` (`features/construction/drawn.rs`).
- A plane's **shift** (`display_offset`) moves the drawn rectangle within
  the plane. It counts from the fitted middle, so the drawing keeps its
  distance when what the plane is made from moves. An edit that turns the
  plane's normal round (`flip`) turns the shift's y with the `y_axis`, so
  that the drawing stays where it is.
- `add_feature` and `edit_feature` take `display_offset` and `screen_size`
  as they take `display_size` below, in the same undo step: for a new
  feature left out is none and off, an edit keeps what is left out, and a
  null `display_offset` clears it. `screen_size` true on another feature
  type is refused (`only construction planes and axes keep a screen size`).
- `add_feature` takes `display_size` (mm; a `construction_plane` or
  `construction_axis` only, greater than 0 and at most 1 000 000; left
  out or null: none): the feature and its display size in one undo step
  (the add's label). `edit_feature` takes it too (mm, as above; null
  clears it; left out keeps it as it is): the edit and the size in one
  undo step (the edit's label; `Resize Plane1` when the definition stays
  as it was).
- A `display_size` on another feature type is refused before anything is
  added (`only construction planes and axes have a display size`), so is
  one out of range (`the display size of the plane must be greater than 0
  and at most 1000000 mm, got 0`); an edit refuses them before it changes
  the feature. Code: `DisplayOptions` (`core/model-api/src/lib.rs`),
  `Document::check_datum_display_size`, `check_datum_display_offset`
  (`document/browser.rs`).
- A preview (`preview` of `add_feature` or `edit_feature`) takes the same
  `display_size`: its `datum` `drawn` is at that size (`source`
  `display_size`); null draws it fitted, left out an edited feature's own
  size (`Document::preview_drawn`). `display_offset` likewise;
  `screen_size` is taken and changes nothing in `drawn`.
- The `feature` query lists a construction plane's or axis's
  `display_size` and `display_offset` (left out when none) and
  `"screen_size": true` (left out
  when off): an edit panel reads them while the timeline is rolled back.
  The `datums` and `datum` queries list `"screen_size": true` too.
- `set_datum_screen_size` changes only the drawing: the datum, what
  sketches and features use, and its `display_size` (the size it is drawn
  at when the switch goes off again) stay as they are; the `drawn` extent
  is still the size in millimetres. It is off for every feature until
  set. The design file keeps it on the feature (`"screen_size": true`,
  left out when off; another value is refused, one on another feature type
  reads without it), a copy of the feature keeps it, deleting the feature
  forgets it, a design comparison lists it as a `screen_size` change and
  an exported script sets it with `set_datum_screen_size`. Code:
  `Document::set_datum_screen_size`, `DocState::datum_screen_sizes`.
- How the application draws it: [app/COMMANDS.md](../../../../app/COMMANDS.md),
  "Display Size and Keep Screen Size of construction planes and axes".

Tests: `core/model-tests/api/src/datum_size_panel_4634_tests.rs` (a
plane added at 5 m and an axis at 30 m with undo, redo and the file; sizes
and types refused with nothing added; an edit setting, keeping, clearing
the size and the size alone, one step each; the preview at the pending
size; Keep Screen Size on a plane and an axis with undo, the file, off
again with the size kept, a point refused, deletion);
`tools/ui-construction-display-size-test.sh`.

#### Construction planes, axes and points as sketch references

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

Guide lines are construction geometry whatever `construction` says: they
bound no profile. They and the points are projected entities like any
other (fixed, `reference`), so dimensions and constraints use them. Other
refusals, in words with the names in the detail: a feature that is no
construction plane, axis or point, one after the sketch, one of another
component picked without its occurrence.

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

Code: `core/sketch/src/datum_project.rs`, `ProjectionSource::Datum`
(`core/sketch/src/lib.rs`), `core/model-commands/src/document/datum_projections.rs`
(`Document::project_datum`), `core/model/src/features/sketch.rs`
(`source_curves`, `linked_datum`). Tests: the unit tests in
`datum_project.rs` and `core/model-tests/sketch-refs/src/datum_references_3238_tests.rs`.

#### Construction planes moved into a component placed differently

`move_to_component` with an existing `destination` ([Choosing an
existing or new destination](assemblies.md#choosing-an-existing-or-new-destination)) also
takes construction planes when the destination is placed differently from
the source: the plane is made again in the destination's coordinates and
keeps its place and orientation in the design, its definition (an Offset
Plane's distance, a plane through points or lines) and its parameters. Its
origin datums (`"xy"`, `"x"`, `"origin"`, …) and fixed planes, axes and
points become fixed ones where they were (`{"origin", "normal",
"x_axis"}`, `{"origin", "direction"}`, `{"point"}`), a fixed plane's frame
is moved along; construction features, faces, edges and sketches it is
made from go with it (the move's dependency plan) or, held by other
components, are read through its links. A sketch on such a plane moves
with it and keeps its frame on the plane.

What each definition keeps:

- `offset`, `offset_through_point`, `angle`, `midplane`, `two_edges`,
  `three_points`, `edge_and_point`, `fixed`: the place, the normal and the
  axes in the plane, so sketches and planes made on it may go along;
- `tangent_at_point`, `along_path`, `normal_at_point`, and the planes above
  made from a planar face: the place and the normal; the axes in the plane
  follow the destination's (as when the plane is made there), so the move
  is refused while a feature uses the plane ("its axes in the plane follow
  the component's, and Sketch3 is made on them");
- refused with the reason: `tangent` (it turns about a curved face's axis,
  whose sense the component's axes set), `perpendicular_at_point`,
  `flange_wall`, a plane along a fixed path, one that takes a line from a
  face's axis or is made on a mount frame.

The refusal is the picker's `reason` for that destination (the Browser's
drag shows it before the release) and the command's error, ending with
"choose Create New or a destination with the same placement". After the
recompute and before the move is kept, every moved plane is compared with
where it was in the design (its place and normal, and its axes when
something is made on it): a plane that would turn (a circular edge read
as its line, whose sense follows the axes) refuses the move, which changes
nothing. Coincident placements change no definition. Construction axes and
points are refused for differing placements.

Code: `document/move_destination.rs` (`check_plane_rebase`,
`rebase_planes`, `same_plane`), `features/construction/plane.rs`
(`rebase_kind`, `rebase`). Tests:
`core/model-tests/assembly/src/move_planes_3413_tests.rs`.
