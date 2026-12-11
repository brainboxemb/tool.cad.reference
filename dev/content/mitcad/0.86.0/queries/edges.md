{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "edges",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/edges.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/edges.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `edges` | `body`; `geometry`, filters `curve`, `min_length`, `max_length`, `radius`, `between`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per edge: `name`, `curve` (`line`, `circle`, …), `length`; with `"geometry": true` also its curve's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `edges` (each also with `index`) |

### References to geometry > Paths

A path (of a sweep, a pipe or a path pattern, a sweep's guide rail, a
loft's centre line or rails, a rib's or web's curves, a construction
plane or point along a path) is a `PathRef`:

| JSON | Meaning |
|---|---|
| `{"sketch": "F1", "curves": ["c1", "c4"]}` | curves of a sketch (any order), joined end to end |
| `{"sketch": "F1", "curves": ["c1"], "chain": true}` | also every curve joined to them end to end (construction curves only when listed) |
| `{"sketch": "F1", "curve": "c1"}` | one curve; a circle starts at its `start_angle` (the sketch x axis by default) and runs counter-clockwise |
| `"reversed": true` (with `curves` or `curve`) | the same curves, the other way (mitcad#1550: a 3D sketch turned back into 2D keeps its paths' direction this way) |
| `{"body": "F2.b0", "edges": ["E{…}", …]}` | connected edges of a body, in order; each name must name one edge |
| `{"body": "F2.b0", "openings": [{"opening": {…}, "at": [[x, y, z]]}]}` | free edges of a surface body, with or without named `edges` (mitcad#2820, [Free edges as paths](#free-edges-as-paths-mitcad2820)): sweeps, pipes, loft rails, path patterns, and construction planes and points along a path (mitcad#2889) |
| `{"start": [x, y, z], "end": [x, y, z]}` | a fixed line |
| `{"helix": {"center": [x, y, z], "axis": [x, y, z], "x_axis": [x, y, z], "radius": r, "pitch": p, "start_angle": a, "end_angle": b}}` | a fixed helix (mitcad#385): the points `center + r (cos t x + sin t (axis × x)) + p t / 2π axis` (`x` is `x_axis` made square to the axis) for `t` from `start_angle` to `end_angle` (radians, either way round: the path runs from the first to the second); `p`, the rise per turn counter-clockwise about the axis, is negative for a left-handed helix |
| `{"fixed_curves": [{"type": "line", "start": [x, y, z], "end": [x, y, z]}, {"type": "conic", "center", "normal", "x_axis", "major", "minor", "start", "end", "closed"}, {"type": "spline", "degree": d, "poles": [[x, y, z], …], "weights": [w, …], "knots": [k, …]}]}` | fixed curves in model space, joined end to end (mitcad#548): lines, circle or ellipse arcs (`center + major cos t x_axis + minor sin t (normal × x_axis)` for `t` from `start` to `end`), B-splines (`weights` left out: not rational; the full knot vector, `poles + degree + 1` knots, never decreasing); the FreeCAD import's edges that lie in no plane, a conical helix as its file stores it. Not a construction plane's or point's path, nor a path pattern's |
| `{"feature": "F5"}` | the curve of an Intersection Curve before the feature, in its component, or with a construction feature's `datum_links` in another (mitcad#1417) ([Intersection Curve](commands-2.md#intersection-curve-mitcad1405)); every path takes it, and ribs' and webs' curves when it lies in one plane |

### Feature definitions > extrude

- `thin` (optional): `{"location": "side1" | "center" | "side2" | "both",
  "thickness": t, "thickness2": t2, "side2": {"location": …, "thickness": …,
  "thickness2": …}, "curves": <curves>}`: walls along the profile curves
  instead of the regions. Side 1 lies away from the region's material
  (outside the outer boundary, into a hole), side 2 towards it; `both`
  puts `thickness` on side 1 and `thickness2` (only there, and needed
  there) on side 2 (mitcad#463). `side2` is the wall of side two of a
  two-sided or symmetric extent when it differs.
  - `curves` (mitcad#463): walls along these sketch curves instead,
    `{"sketch": "F1", "curves": ["c1", "c4"], "chain": false}` (a
    [path](#paths)'s curves, any order; `chain` adds the curves joined to
    them end to end); the extrusion then has no `profiles` (refused with
    them). The curves make chains: runs joined end to end through points
    where exactly two of them meet, open or closed; walls that meet or
    cross (a T, a cross) make one solid. A closed chain walls like a
    region's boundary: side 1 outside the area it encloses, side 2 inside.
    An open chain runs so that it bends to its left (with its chord it
    encloses an area counter-clockwise about the sketch normal), a
    straight one the way its first listed curve was drawn; side 1 lies to
    its right, side 2 to its left (towards where it bends), and its ends
    are square to it; corners are mitred. A wall thicker than a curve's
    radius on its inside, or one that folds over itself, fails.
  - `edges` (mitcad#3535): walls along edges of one body instead,
    `{"body": "F2.b0", "edges": ["E{…|…}", …]}`, as along sketch curves;
    with `profile_face`, walls around that face's boundary loops. See
    [Thin Extrude of a body face or body
    edges](#thin-extrude-of-a-body-face-or-body-edges-mitcad3535).

### Feature definitions > fillet

The short form is one set of edges with a constant radius. The general
form lists edge sets:

- A set rounds its `edges` and every edge of its `faces`; an edge may be
  in one set only. Any number of fillets per body.

- `all_edges` (default false, mitcad#793): the set rounds every edge of
  the body as it is when the fillet is computed (the FreeCAD import's
  "use all edges"), so that the edges an edit upstream adds are rounded
  too and those it takes away are no error. Such a set lists no `edges`
  or `faces`, has no `start_vertex` and is the fillet's only set:
  `{"type": "fillet", "body": "F2.b0", "sets": [{"all_edges": true,
  "size": {"type": "constant", "radius": 1}}]}`. Patterns that copy
  fillets onto their copies leave such a set out.

### Feature definitions > chamfer

`size` is `{"type": "equal_distance", "distance": d}`, `{"type":
"two_distances", "distance1": d1, "distance2": d2}` or `{"type":
"distance_angle", "distance": d, "angle": a}` (0 < a < π/2). The first
distance and the angle (from that face) are measured on the first face of
the name (`E{<first>|<second>}`) of the first edge the set lists in a
tangent chain, or on its second face with `flip`; the chain's other edges
measure on the same side (the geometry kernel carries it along the chain),
whatever order their own names list their faces in.
The general form has edge sets with a reference face:

- `all_edges` (default false, mitcad#793): every edge of the body as it is
  when the chamfer is computed, as for fillets (no `edges` or `faces`,
  the only set).

### Feature definitions > loft

- `surface`: the loft as a surface, a sheet body of the side faces only (no
  caps; `isSolid` false in .f3d designs). A new body or a new component,
  never joined or cut; a sheet has no volume.
  Sections of sketch curves (`{"type": "curves", "sketch": "F1", "curves":
  ["c1", "c2"]}`, one chain each) loft a surface only ([Surface
  modelling](commands-2.md#surface-modelling), mitcad#455). Since mitcad#2345 they
  take end conditions (`direction` at curves in a plane, `perpendicular`)
  but still no `centerline`; rails since mitcad#3051 ([Surface Loft of
  curves through rails](#surface-loft-of-curves-through-rails-mitcad3051));
  with an end condition the chains,
  open or closed, are lofted by MitCad's own surface interpolation as
  sections of the loft (an open chain has no corner at its ends), the
  faces named as without one (`side(<curve>)` after the first section's
  curves). A loose chain of a body's or surface body's edges is such a
  section too (mitcad#2377): `{"type": "edges", "body": "F2.b0",
  "edges": ["E{…}", "E{…}"]}`, named edges (each must name one edge)
  joined end to end, open or closed, in any order as a path's
  ([Paths](#paths)); they need not be a whole face's boundary (three of a
  box's top edges, an edge round a cylinder's top and one down its
  side). Its curves are the edges' own; the faces they make are
  `side(<edge name>)`; it mixes with sketch-curve sections. `perpendicular`
  at it leaves the face its edges all bound (`face` left out), or the
  condition's `face`; edges that bound no one face, or that all lie
  between the same two faces (a single edge), need `face` (`the start
  section's edges lie between the same two faces: give the one to leave at
  right angles as the start condition's face`). `direction` does not fit
  it (`the start condition direction does not fit a chain of a body's edges`).
  Free edges of a surface body, which have no names, join the chain as
  `openings` (mitcad#2395), picked as the surface features pick them
  ([Free edges](commands-2.md#free-edges): an opening, the faces they bound, points
  that pick single edges): `{"type": "edges", "body": "F5.b0",
  "openings": [{"opening": {"faces": ["F5:side(c1)"]}, "at": [[10, 0,
  5], [10, 5, 5]]}]}`, with `edges` or without. The kernel gives their
  curves (`Kernel::opening_curves`); each is named after the face it
  bounds, so the loft's faces from them are `side(<face>)` (`#k` where
  several), and `perpendicular` without a `face` leaves the face they
  bound (with named edges, the face they all bound). Refused in words: an
  opening the body does not have (`body F5.b0 (from Extrude2) has no
  opening along the faces …`), openings that pick no free edges (`the
  section's openings pick no free edges of body F5.b0`), a free edge of a
  face without a name. The Surface Loft panel's Sections input takes such
  chains as picks: an edge, a free edge or an opening that meets the
  chain of edges picked just before it, of the same body, joins that
  section (app/COMMANDS.md, Surface Loft).

### Feature definitions > construction_plane, construction_axis, construction_point

A face is round where it is round, whatever surface the kernel stores it
as (mitcad#1855): a face whose stored surface (an extrusion of a circle, a
revolution, a B-spline or Bezier surface) lies within 1e-6 mm of a
cylinder, cone, sphere or torus all over the face is that one to every
reference that reads a face's surface through `Kernel::face_geometry`
(Axis Through Cylinder/Cone/Torus' `face`, a point's `center` on a sphere
or torus, joint and mount frames, section picks, helix and coordinate
system references) and to `Kernel::face_cylinder` (Bearing, thread fits,
hole callouts); an edge within 1e-6 mm of a circle is that circle to
`Kernel::edge_geometry` (a point's `center`, joint frames on a circular
edge). The walls of holes in a sheet body with a bend are such B-spline
cylinders and their rims B-spline circles once a sheet feature (a Hole, a
Flange) has rebuilt the body, also where the hole was cut by Sketch +
Extrude Cut. The recognition is OCCT's (`GeomConvert_SurfToAnaSurf`,
`GeomConvert_CurveToAnaCurve`), checked again over the face or edge
(`geometry::analytic_surface` and `geometry::is_circular` in
`geometry/src/datum.cpp`). The `faces` and `edges` queries read such
items the same way since mitcad#1863 ([Faces and edges with
geometry](#faces-and-edges-with-geometry)); `Kernel::face_geometries` and
`Kernel::edge_geometries`, which the imports and sheet features read large
bodies with in one pass, still give them their stored type.
`tools/cli/tests/round_faces_recognised.json` takes the walls of a cut
and a Hole in a plate and in a sheet's flange as axes, the flange wall's
rim as a centre point, and a cut wall in each as a Cylindrical joint's
origin.

### Queries > Faces and edges with geometry

The `faces` and `edges` queries tell where each face and edge is
(mitcad#714), in the body's component's coordinates, mm and radians:

```json
{"query": "faces", "body": "F2.b0", "geometry": true, "surface": "cylinder",
 "max_area": 500, "offset": 0, "limit": 50}
{"query": "faces", "body": "F2.b0", "normal": [0, 0, 1], "normal_tolerance": 0.001}
{"query": "edges", "body": "F2.b0", "geometry": true, "curve": "circle", "min_length": 30}
```

- `"geometry": true` adds each item's geometry and its `bbox` {`min`,
  `max`} (the tight axis-aligned box; null for a face without geometry
  or a degenerate edge). A face on a plane has `origin` (the plane's
  point nearest to the model origin) and `normal` (out of the material);
  on a cylinder or a cone `origin` (the axis point nearest to the face's
  centre), `axis` (pointing along its largest component) and `radius` (a
  cone's at `origin`, with `half_angle`); on a sphere `center` and
  `radius`; on a torus `center`, `axis`, `major_radius` and
  `minor_radius`; on other surfaces (B-splines that lie on none of
  these) only the box. An edge has `start` and `end`; a circle or an arc also `center`,
  `radius` and `normal` (it runs counter-clockwise about the normal from
  `start` to `end`, the same point for a full circle).

- Filters: faces by `surface` (the type `surface` names), `min_area` and
  `max_area` (mm²), `normal` (planar faces whose outward normal is that
  direction, of any length, within `normal_tolerance` radians, default
  1e-6); edges by `curve`, `min_length` and `max_length` (mm). Edges
  also by `radius` (circles and arcs of that radius within 1e-4 mm) and
  `between` (mitcad#1587: one or two surface types, `["cylinder",
  "sphere"]`, the types of the two faces the edge lies between, in either
  order; one type: at least one of its faces of it). All given
  filters apply together.

- With a filter, `offset` or `limit` the answer is an object: `total`
  (the number of items that match), `offset`, and `faces` or `edges`, the
  matching items from `offset` on, at most `limit` of them, each with its
  `index` in the body's face or edge order. Without them it is the array
  of every item, as before. A large body (hundreds of faces of holes)
  is read in pages this way; a modelled thread's (thousands of turns,
  about 16 000 faces) must be over MCP, whose answer in one piece with
  geometry passes its 8 MiB response limit (mitcad#3167).

- A face stored as a B-spline, Bezier, revolution or extrusion surface
  that lies within 1e-6 mm of a plane, cylinder, cone, sphere or torus is
  that one, its `surface` type and geometry both, and an edge stored as a
  B-spline or Bezier curve within 1e-6 mm of a line or circle that one
  (mitcad#1863), as `Kernel::face_geometry` and `Kernel::edge_geometry`
  read a single face or edge
  ([mitcad#1855](#construction_plane-construction_axis-construction_point)): the
  wall of a hole in a sheet body is a `cylinder`, its rims `circle`s, its
  flat walls `plane`s. So an MCP pick (`ui_select`, `ui_command`'s
  selection inputs) of such a face or edge without a `geometry` field,
  whose type the application reads from these queries, is taken as round.
  Only faces and edges stored as those types are tested
  (`Kernel::recognised_face_geometries` and
  `Kernel::recognised_edge_geometries`): all of them where a filter asks
  for the type (`surface`, `normal`, `curve`, `radius`, `between`'s
  faces), otherwise only the answer's page. A face found on none of the
  surfaces is known by its shape afterwards, so asking again about a body
  of many free-form faces is quick. A kernel that cannot read them
  leaves the stored types.

- `Kernel::face_geometries` and `Kernel::edge_geometries` describe the
  items in one pass; `Kernel::face_bounding_boxes` and
  `Kernel::edge_bounding_boxes` measure the boxes of the page's items
  only. Tests: `api::face_lists_tests`, `cli.face_geometry`
  (`tools/cli/tests/face_geometry.json`, a block with two holes on the
  OCCT kernel).

### Queries > Analysis queries

| Query | Fields | Result |
|---|---|---|
| `datums` | `origin` (also the origin datums) | per datum: `uid`, `name`, `type` and its geometry; `display_size` where set; a construction plane's or axis's `drawn` (where the application draws it: `rect` or `segment`, `source`, `size`; [Display size of construction planes and axes](#display-size-of-construction-planes-and-axes-mitcad1748)) |
| `datum` | `uid` (`F3` or `xy`) | `type` `plane`: `origin`, `normal`, `x_axis`, `y_axis`; `axis`: `origin`, `direction`; `point`: `point`; `display_size` and `drawn` as `datums` gives them |
| `properties` | `bodies` (default all), `components` ([Physical Properties' extent](#physical-properties-extent-mitcad1095)), `density`, `densities` {uid: g/cm³} | `bodies`, one entry per placement of a body ([placed bodies](#physical-properties-extent-mitcad1095)): `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`; mitcad#1816), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`; `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence` |
| `measure` | `a`, `b` (optional) selections | `a`, `b`: `kind` and `volume`, `area`, `length`, `point`, `circle` {`center`, `axis`, `radius`, `sweep`}, `axis` {`origin`, `direction`} (*Measure with axes*), `plane` {`origin`, `normal`} of a planar face or a datum plane (the middle of the face on its plane, the normal out of the material; mitcad#714) as they apply; with `b` also `between`: `main` (`"offset"` or `"distance"`), `main_points` (the main dimension's two endpoints), `distance` (the finite shapes' minimum), `on_a`, `on_b`, `inside`, `angle` (null unless both have a normal, a direction or an axis), `offset` (only for two parallel planes, *Measure in the design*), `axis_distance`, `axis_points`, `center_distance` (*Measure with axes*) |
| `interference` | `bodies` (default all; each a body uid, every placement of the body, or `{"body", "occurrence"}`, the body where that occurrence path places it, by ids or names; [mitcad#2685](#interference-where-the-design-places-the-bodies-mitcad2685)), or `name` (a kept interference check: its bodies, all when it has none; [mitcad#2664](#interference-checks-kept-in-the-document-mitcad2664)), `min_volume` (mm³, default 1e-6) | `bodies` (count of the placements checked), `pairs`: `a`, `b` (body uids), `names`, `volume`, and where a component places either body `occurrences` (the two paths by ids, `""` for a root body) and `occurrence_names` (the same by names); `warning` (text for an agent) when no `bodies` were given and the design's bodies make more than 1000 pairs ([Long analyses bounded](#long-analyses-bounded-mitcad2577)) |
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body-mitcad824)) |
| `compare_step` | `file`, `bodies`, `step_body` (name or index), `samples`, `fuzzy`, `max_deviation`, `max_relative`, `booleans_above` (mm, default 0: the volume booleans are left out when every point was sampled and none lies farther than this from the other side; of nearly coincident bodies they are slow, mitcad#2373) | `step_bodies`, `volume`, `step_volume`, `volume_only_mitcad`, `volume_only_step`, `relative_difference`, `max_deviation`, `mitcad_to_step` and `step_to_mitcad` {`max`, `rms`, `at`, `samples`} (exact distances of points sampled on one side's faces from the other side's faces, edges and vertices; each face's projection is set up once for all the points, so that lofted faces of hundreds of spans take seconds, not minutes, mitcad#2595), `bounds_difference`; with limits `pass` and `exceeded` |

### Queries > Physical Properties' extent

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- `faces`, `edges`, `vertices`: how many distinct faces, edges and
  vertices the body has (`Kernel::topology_counts`: an edge two faces
  share counts once, a seam edge once); the total's are the sums over the
  entries, a body counted once per placement (as its mass is). A **mesh body** (STL,
  OBJ, an imported model's mesh) has its box but no counts: its faces are
  groups of triangles, not faces on surfaces, so the three fields are
  left out, and the total sums the other bodies (it has no counts when no
  body has them).

### Import and export > FreeCAD import (.FCStd)

What the document gets:

| FreeCAD | MitCad | Readings tried |
|---|---|---|
| Pad, Pocket | `extrude` join / cut (the Body's first solid: `new_body`; participants the Body's bodies) on the profile sketch's material regions; Length → `distance`, ThroughAll → `through_all`, UpToFirst / UpToLast → `to_object` body (`through` for the last), UpToFace → `to_object` face or plane, UpToShape (1.0) → `to_object` of its one face or plane, of a whole object's body, or without shapes of the Body's body; `Offset` → `offset`; Midplane / SideType Symmetric → `symmetric` (`full_length`), TwoLengths / SideType Two sides → `two_sides` (1.1's `Type2`); TaperAngle(2) → `taper`; a custom direction (`UseCustomVector`, `ReferenceAxis`: FreeCAD's `Direction`) along the normal; off the normal (mitcad#539) → `extrude` with that `direction` (the lengths along it: FreeCAD's over the cosine with `AlongSketchNormal`; one length, two or symmetric; TaperAngle(2) → `taper`, grown in the profile's plane as FreeCAD grows it) | the regions inside an even number of wires (1.1), else the outer ones with their holes (1.0); the pocket against the normal (`Reversed` turns it), else the other way; the taper's and the offset's signs |
| Revolution, Groove | `revolve` join / cut; the axis: a sketch's H or V axis (its axis line), `Axis<n>` (its n-th construction line), `Edge<n>` (that line), an origin axis, a datum line, a straight edge; 360° → `full`, Midplane → `symmetric` (half each way), TwoAngles → `two_sides`, UpToFace, UpToShape (one face, a plane, a body) and UpToFirst → `to_object`, UpToLast → `to_object` of the Body's body `through` it (mitcad#539; FreeCAD has computed none), a groove's ThroughAll → `full` | the angle's sign; up to an object also about FreeCAD's axis (`Base`, `Axis`) either way; a groove of another type also by its angle (FreeCAD 1.0's grooves read only Angle, Midplane and Reversed) |
| Fillet | `fillet`, constant radius, on the edges and faces (an edge FreeCAD merged: MitCad's pieces along it, by the two faces each lies between where every edge between them is a piece, mitcad#793); `UseAllEdges` → a set of `all_edges` (every edge of the body when the fillet is computed, so edges a sketch edit adds are rounded too) | |
| Chamfer | `chamfer` `equal_distance`, `two_distances` (Size, Size2), `distance_angle` (Size, Angle); edges as for Fillet (`UseAllEdges` → `all_edges`) | `flip` both ways |
| Hole | `hole` at the profile sketch's circles' and arcs' centres (`sketch_points`), Diameter, depth (DrillForDepth taken off) or through all, flat or angled point, counterbore, countersink, counterdrill, Tapered → `taper` (90° less TaperedAngle; FreeCAD's drill point is as high as the straight hole's: the tip angle from the wall's end that gives it); a cosmetic ISO metric, Unified (UNC, UNF, UNEF: `1/4-20 UNC`), Whitworth (BSW, BSF: `1/4-20 BSW`; BSP: `G 1/4`), NPT (`1/4-18 NPT`) or tyre valve (ISOTyre, `5V1`) thread over the hole's depth → a cosmetic `thread` on the walls (the size from the version's list for the thread type, `ThreadSize[ISOMetricProfile]` in `data/enums.json`; the hole keeps FreeCAD's diameter), other threads left out (`partial`); a modelled ISO metric or Unified thread → first as FreeCAD cuts it: per hole a fixed `construction_plane` through the axis, a `sketch` of the groove's section (60° flanks, the root P/8 wide at the major diameter plus the class's clearance; 1.1's quadrilateral, the older hexagon) and a `helix` cutting it from a pitch above the top as deep as FreeCAD's thread runs (through all: two pitches past the body), then the `hole`; then a modelled `thread` (MitCad's basic profile cut from FreeCAD's bore); both stay 1.3e-6 to 2e-6 (the groove) off FreeCAD's thread, so these fall back; NPT ones and those FreeCAD did not model fall back at once, Whitworth ones (MitCad's 55° profile with flat crests and roots, mitcad#3606) and tyre valve ones (FreeCAD rounds their crests) after the thread is tried | `flip` both ways |
| Mirrored, LinearPattern, PolarPattern | `mirror`, `rectangular_pattern` (1.1's second direction too), `circular_pattern` of the originals' MitCad features (`identical`), or of the body (TransformMode whole shape: `combine`, the copies joined to it; of a Body of several solids also `combine_any`, each copy joined to every body it touches, mitcad#1006); planes and axes as above (a sketch's V axis as a mirror plane: the plane through it along the normal); extent or spacing | the distance's or angle's sign |
| MultiTransform | of the originals' features: one transformation as that feature; two LinearPatterns → one `rectangular_pattern` of two directions; two Mirrored → both `mirror`s, a `construction_axis` where their planes meet (`two_planes`) and a `circular_pattern` of 2 about it (the half turn); otherwise (any sequence of Mirrored, LinearPattern and PolarPattern) each transformation a `mirror` or pattern of the one before (patterns of patterns). A Scaled transformation (mitcad#539): first (or alone) → a `scale_pattern` of the originals (Occurrences, Factor), the transformations after it patterns of it; after others → the `scale` (Factor) of the pattern or mirror before it, with `scale_groups` (Occurrences) unless it has as many elements: FreeCAD scales the copies before it in that many runs, each about its own centre; more runs than that one's elements (mitcad#542) → the same scale counted over all the copies before it (`scale_copies`) on that one and on the patterns before it (after two LinearPatterns also one `rectangular_pattern` of two directions with `scale`); several Scaled transformations → their scales on the patterns before each (`scales` where one scales already), the factors multiplying. FreeCAD 1.0 and 1.1 leave out every copy but the original whose factor is 1 once a Scaled transformation follows others (0.21 keeps them; mitcad#542, measured): those readings, first for 1.0 and 1.1, give each pattern the `skipped_copies` of its own such copies (the patterns after it still copy them). Of the whole body (TransformMode whole shape, 1.0 and 1.1; mitcad#539, mitcad#547) → the first transformation a `mirror` or pattern of the body, each next one of the one before (a pattern of patterns of the body: the body as it was at every product of the elements, FreeCAD's product of the transformations), all with `combine`; Scaled ones there as above (`scale_pattern` of the body first; scales, runs and `skipped_copies` of the body's copies), with `scale_center` the Body's origin (FreeCAD's centre in body mode, carried with each copy). Its transformations are no features of their own | the signs of the directions |
| Scaled (alone, not in a MultiTransform) | `scale_pattern` of the originals' features (Occurrences, Factor) | |
| Boolean | `combine` join / cut / intersect of the Body's body with the other Bodies' bodies | |
| Draft | `draft` of the faces about the neutral plane (a pull direction taken as its normal) | `flip`, the angle's sign |
| Thickness | `shell` (Skin; Pipe and RectoVerso as Skin, which FreeCAD's solids give) | inside or outside, rounded |
| AdditiveLoft, SubtractiveLoft | `loft` of the profile and section sketches' regions or planar faces of bodies (`face` sections, mitcad#543), Ruled, Closed | |
| AdditivePipe, SubtractivePipe | `sweep` along the spine sketch's edges, Standard → `perpendicular`, Fixed → `parallel`, Frenet → `frame` `frenet`, Auxiliary → `frame` `auxiliary` along the auxiliary spine sketch's edges (`curvilinear` from AuxilleryCurvelinear, 1.1: AuxiliaryCurvilinear; the spine AuxillerySpine, 1.1: AuxiliarySpine), Binormal → `frame` `constant_binormal`, FreeCAD's `Binormal` turned by the pipe's Placement (mitcad#539); with sections (Transformation Multisection) → `loft` of the profile and the sections with the spine as its `centerline` and the mode's `frame` (mitcad#543), the Fixed mode a `loft` with `orientation` `parallel` (mitcad#547); a profile that is a planar face of a body → the sweep's `profile_face`, a section that is one → a `face` section (mitcad#543) | Frenet also as Standard |
| AdditiveHelix, SubtractiveHelix | `helix` of the profile's regions about the reference axis: the pitch and the turns as the Mode gives them (Height / Pitch, Height / Turns), LeftHanded → `left_handed`, Reversed → `flip`; a cone's angle → `growth` `Pitch * tan(Angle)`, height-turns-growth's Growth → `growth`, both with `"construction": "freecad"` (`"freecad_0_21"` in files FreeCAD 0.21 or older saved, mitcad#2818); a subtraction outside the profile (Outside) → `intersect` | the hand and the direction both ways |
| Additive / Subtractive Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | `box`, `cylinder`, `sphere`, `torus` on a fixed plane at the placement; a cone and parts of a turn (Cylinder's and Cone's Angle, Sphere's latitudes and Angle3, Torus's section sector and Angle3): a section in a fixed plane through the axis turned about it (a construction plane, a sketch and a `revolve`); a prism: its polygon `extrude`d from a sketch on a fixed plane; skewed (FirstAngle, SecondAngle; a cylinder too) → `sweep` along the skew, `parallel`; a wedge: a ruled `loft` from its rectangle at Ymin to the one at Ymax (or a point); an ellipsoid: a `sphere` of Radius2 at the origin (a part of one: its section in the XZ plane turned about the z axis, Angle1 to Angle2 and Angle3 round), `scale` non-uniform (Radius3 / Radius2, Radius1 / Radius2), `move` to the placement and `combine` with the Body's body | |
| Plane, Line, Point (datums) | `construction_plane` (`offset` from an origin plane or a planar face when attached flat with only a normal offset; attached flat to an origin plane and turned a quarter or not at all, `offset` from the origin plane parallel to it by the offset's coordinate along its normal; turned about a line in its support's plane through its origin (its x or y axis or between) by a bound angle, `angle` from the support about that line; else `fixed`), `construction_axis`, `construction_point` (`fixed` at the placement); coordinate systems are skipped | |
| Part Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | the primitives as above, new bodies | |
| Part Extrusion of a sketch | `extrude` new body: LengthFwd (else, when LengthRev is zero too, the direction's length), LengthRev → `two_sides` (alone: one side against the direction), Symmetric, Reversed, TaperAngle(Rev); along the normal or a custom direction along it; a custom direction or an edge's (DirMode Custom, Edge: `Dir`) off the normal → `extrude` with that `direction` (mitcad#541: the lengths along it, the tapers too); into faces (Solid off, mitcad#539) → a surface `extrude` (`surface`, `curves`: the sketch's curves that are not construction), off the normal along the `direction`, tapered a surface `extrude` of the regions | the direction, the taper's sign |
| Part Extrusion of another object's faces (mitcad#539, mitcad#541) | per face of the base's bodies (all of them; where another object uses the base too, the copy of its first body and its others) an `extrude` new body with `profile_face`, the lengths and TaperAngle(Rev) as above, along the face's normal, or off it along `Dir` with `direction` (a curved face only so, untapered; Solid on or off: a solid, as FreeCAD makes it), then a base feature without bodies that removes the faces' bodies | the direction, the taper's sign |
| Part Extrusion of an object's edges (mitcad#541) | an object without faces that only Part extrusions use (a Part Circle, RegularPolygon, Polygon or Line, a Draft wire; any type the import has no translation of) is `included`; each extrusion makes a `construction_plane` (`fixed`: the object's placement where its edges lie in it, else the plane through its straight edge and `Dir`) and a `sketch` of the edges as fixed geometry on it, extruded as a sketch is (Solid on: its material regions, any number of loops, mitcad#547; off: a surface extrusion of its curves); edges in no one plane (Solid off, mitcad#547) → per plane they lie in a fixed plane, a sketch and a surface `extrude` of its curves along `Dir` (`direction`); a helix (a Part Helix from its Pitch, Height, Radius, LocalCoord, or one helix edge; Solid off, mitcad#547) → a fixed plane, a sketch of a line from the helix's start along `Dir` and a surface `sweep` of it along a fixed `helix` path, `parallel`; a conical Part Helix, a helix among other edges, a spline in no plane (Solid off, mitcad#548) → the walls of the planar edges as above and per curve in no plane such a sweep along its own fixed `helix` or `fixed_curves` path (the stored curve; a conical Part Helix its stored curves); `partial` (the object's own sizes are not carried over); what FreeCAD fails itself (a curved face, a helix or non-planar edges along the base's normal, tapered, or with Solid on) falls back with that reason | as for a sketch |
| Part Face of sketches (mitcad#539) | `patch` of each sketch's regions inside an even number of wires (FaceMakerClass Bullseye, Cheese, Extrusion; Simple, mitcad#547, where no wire lies in another; of nested wires, mitcad#548, a face filling each wire: a region without holes patched, one with holes patched, its outer opening patched (`boundary`) and the region's patch removed) | |
| Part Revolution of a sketch | `revolve` new body about a fixed axis (Base, Axis); 360° → `full`, Symmetric | the angle's sign |
| Part Sweep of sketches along a sketch (mitcad#543) | new body: one section → `sweep` along the spine's edges, several → `loft` with the spine as its `centerline`; Frenet → `frame` `frenet`; Solid off → `surface` | Frenet also at right angles to the spine |
| Part Sweep along or of other objects (mitcad#547) | a cylindrical Part Helix spine → a fixed `helix` path (Pitch, Height, Radius, LocalCoord, the placement); edges of an object with a body → the body's `edges`; edges of an object without one → one straight edge a fixed line, else a `construction_plane` (`fixed`) and a `sketch` of the edges as fixed geometry, the path its curves; a section of an object's closed planar edges → such a sketch's region, of one vertex → a fixed `point` section; the objects of edges or a vertex only Part extrusions and sweeps use are `included`; `partial` | as for sketches |
| Part Sweep, the remaining inputs (mitcad#548) | a conical Part Helix spine (Angle) → its stored curves as a `fixed_curves` path; edges in no plane of an object without a body → a `fixed_curves` path; one section of an open planar wire → a surface `sweep` of its fixed sketch's `curves`, of a wire in no plane → a surface `sweep` of `fixed_curves` (FreeCAD makes no caps of either); spines and sections of PartDesign features' results → their Body's body's `edges` and faces (the Body replayed for them); the spine and sections make no copy of a body and use none up; several sections of open wires or wires in no plane, and a section of several wires, fall back with that reason | as for sketches |
| Pad, Pocket, Revolution, Groove of several faces (`AllowMultiFace`, mitcad#543) | one `extrude` or `revolve` per face (`profile_face`), the first with the feature's operation, the others joined to it (named " (face 2)", …), as many as there are (mitcad#547) | as for one face |
| Part Cut, Fuse, MultiFuse, Common, MultiCommon | `combine` (the first operand the target) | |
| Part Fillet, Chamfer | `fillet` / `chamfer` of the edge list: a fillet's edges of one radius a `constant` set, each edge of two radii a `variable` set of its own from the first radius at the vertex where FreeCAD's edge starts (`start_vertex`) to the second (mitcad#539); unequal chamfer sizes `two_distances` | `flip` both ways; a fillet edge without a start vertex here (closed) its radii either way |
| Part Mirroring | `mirror` of the source's body (plane Base, Normal or 1.0's MirrorPlane), then a base feature without bodies that removes the source's body | |
| others (binders, Draft objects, plain shapes, …) | a base feature of the stored shape (scripted objects and plain shapes: `fallback_group` `no_counterpart`) | |

The result: `file`, `design` (the document's label), `items` (objects),
`bodies`, `counts` (objects per outcome: `body`, `component`,
`occurrence`, `parametric`, `partial`, `fallback`, `included`,
`skipped`) and `report`:

- `sketches`: per sketch `object`, `label`, `outcome`, `feature`,
  `component`, `plane`, FreeCAD's `geometry` and `constraints` counts,
  MitCad's `entities`, `mitcad_constraints`, `dimensions`, `error` of the
  solved points, `dropped`, `notes`, `dimension_sources`, `expressions`,
  `shape` against the stored shape, and the profile curves' `edges`,
  `length` and world `center`;

## Continuity analysis

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

Result: the settings (`samples`, `gap`, `angle`, `curvature`), `edges`
(each edge measured, in each body's edge order: `body`, `name` (the
body's), `occurrence` (when placed by one), `edge` (its name), `sides`
(`shared`, `seam` or `open`), `class` (`none`, `g0`, `g1`, `g2` or
`unmeasured`), `samples` (those measured), `points` (the edge's points at
the samples, in order along it); measured ones also `gap`, `angle`,
`curvature`, `curvature_percent`, `gap_at`, `angle_at`, `curvature_at`),
`counts` (edges per class) and `worst` (`gap`, `angle`,
`curvature_percent` over the edges measured). Points are in design
coordinates. A body that is not there, an edge or face name that finds
nothing on it ("an edge asked about is not on the body"), settings out of
range and unknown fields are refused.

## Weld

A `weld` feature (mitcad#2644, `core/model/src/features/weld.rs`) is a
weld between two parts in the 3D model: a fillet, a groove, spots or a
stake weld, its bead a solid body or cosmetic curves. The first part
(`body`) meets the second (`other`) along **joint edges**: edges of the
first part that lie on the second (within 0.01 mm, the import's geometric
tolerance), where the first part's contact face lies against the second
part's material. The joint edges are those listed in `edges` (names on
the first part), or when `edges` is left out found on the parts as they
are at the weld's point of the timeline, so that the weld follows the
parts when they change or move. A part of another component (a BUILD
frame's member) is read where it is seen through `links` (one occurrence
link per such body, `{"source": <its occurrence path>, "target": <where
the weld's component is seen>}`, as `derive`'s; see [Geometry of other
components](commands-2.md#geometry-of-other-components)); the weld's bead is a body of
the weld's own component.
The application's command is Weld in the Build tab's Connect group
([app/COMMANDS.md](../../../app/COMMANDS-2.md#notes-on-particular-commands));
the Welds list in the Output group lists the welds.

| `kind` | `size` | What it makes |
| --- | --- | --- |
| `fillet` | the leg | a triangular bead in the corner between the parts, its legs `size` along `d1` and `d2`; without `edges`, every joint edge where a fillet fits (all round a profile's end; an edge facing into a hollow the part closes round, such as a tube's bore, is left out); a continuous fillet is wrapped round the joint's convex corners (its section revolved about the corner) |
| `groove` | the depth | a butt joint's preparation: a V of the included `angle` (default 60°; 0 for a square groove, which then needs a `root_gap`) opened by `root_gap` (default 0), `size` deep from the side face's surface, centred on the contact face; a solid groove weld cuts the preparation out of both parts (both must then be parts of the weld's own component) and its bead fills it; without `edges`, along the joint's longest edge |
| `spot` | the nugget's diameter | resistance spots on a lap joint, nuggets `size` across and half as high centred on the faying surface, one diameter in from the joint edge, `pitch` apart (default four diameters), centred along it and at least one diameter from its ends; without `edges`, along the joint's longest edge |
| `stake` | the width | a weld through the second part into the first (a web welded through a flange from its far side): `size` wide, centred on the first part's thickness at the joint, through the second part and `size` into the first; without `edges`, along the joint's longest edge |

- **`side`**: `arrow` (default) welds the edges listed; `other` the joint
  edges across the first part from them (on the same contact face,
  running the same way, facing the other way: a tee's other side, a
  plate's far surface); `both` both, a groove then a double groove each
  `size` deep. Without `edges` a fillet welds every joint edge and `side`
  only says how its weld symbol reads; another kind starts from the
  longest edge. Spot and stake welds have no other side.

A straight weld is its section extruded along its joint edge, a round
one (a round tube's end) the section revolved about the circle's axis,
one along any other curve (a spline, an ellipse) the section swept along
the edge (mitcad#2745, below). The parts keep their ids and
are not modified, but by a solid groove weld's preparation. The weld's
result keeps its joint edges, its welds along them and their totals in
its inputs (`feature_inputs` lists the welds' runs as polylines in
`edges`), which the `welds` query, the lists and drawings read; welds are
not kept in the result store (their runs are made again on opening).

## Trace Image

What the whole image or a region is traced into, `detect`:

- `edges`: the image's edges after Canny (Gaussian smoothing, Sobel's
  gradient, thinning to its ridge at sub-pixel places, two contrast
  thresholds with hysteresis), for a photo.

The settings:

| Field | Default | What it does |
|---|---|---|
| `tolerance` | 1.5 pixels | Straightness: the largest distance of the curves from the traced path (mm, at least half a pixel). Small follows the pixels closely, large gives long straight lines and wide arcs |
| `corner_angle` | 30 | Degrees: where the path turns more sharply than this within a short stretch (two pixels or the tolerance on each side, the turn gathered at one place), a corner is kept sharp |
| `curves` | `lines_arcs` | `lines_arcs`: lines, arcs and circles only; `splines`: a stretch between corners whose lines and arcs have three arcs in a row (a freeform curve) becomes one cubic spline fitted within the tolerance; fillets and slots stay lines and arcs |
| `least_size` | 10 pixels | mm: loops whose bounding box is smaller on both sides, and open lines shorter, are left out (`left_out`) |
| `sensitivity` | 0.5 | Edges (the `edges`, `magnetic` and `corridor` modes): the brightness step an edge needs, from 0.5 at 0 to 0.02 at 1 |
| `level` | automatic | The ink's level for `outline` and `centerline` |
| `constraints` | true | Relations where they are evident: a line within three degrees and the tolerance of the sketch's horizontal or vertical is constrained so; an arc or spline that joins its neighbour smoothly (no corner, within ten degrees) is tangent to it; a closed spline is smooth where it closes. Neighbouring curves share their end points always. When the sketch does not solve with the relations, the curves are added without them and a warning says so |

## Free edges as paths

A path of a body's edges ([Paths](#paths)) also takes free edges of a
surface body (edges of one face only, which have no names), picked by
their openings as a surface loft's section of edges picks them
(mitcad#2395): `{"body": "F5.b0", "openings": [{"opening": {"faces":
[...], "index": k}, "at": [[x, y, z], ...]}]}`, an entry per opening, a
point per free edge (the edge nearest it), or without `at` every free
edge of the opening. Named `edges` of the same body may stand beside
them; the named edges and the free edges are joined end to end into the
one path as any path's edges are (the named edges listed first). A free
edge's piece is named after the face it bounds, as in a loft's section,
so the sweep's faces from it are `side(<face>)`.

- **Written:** `edges` is left out when there are only free edges, and
  `openings` when there are none, so paths of named edges are written as
  before. A turned design (`reorient`) turns the points with the rest.

## Free edges as axes and along paths

- **Refused in words:** openings that pick several free edges (`the
  axis's openings pick more than one free edge: pick a single straight
  one`), a curved one (`the free edge picked as the axis is not
  straight`), none (`the axis's openings pick no free edge of the body`;
  `the axis picks no free edge` for an empty list), an opening the body
  does not have (`body … has no opening along the faces …`), named
  `edges` beside the openings (`an axis of open edges is one free edge,
  without named edges beside it`), a mesh body.

## Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines, and since mitcad#3351 open ones too), an empty
`depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one
  per 5 mm, 3 to 12 a piece; the middle of each piece only when the
  outlines have more than 64 pieces). At each place a vertical line
  0.05 mm to either side of the outline, from 0.05 mm above the edge
  down to below the stock, is crossed with every picked body, each placed
  by its occurrence in the setup's work coordinates (a placement that
  is not a rigid motion or a mirror is refused). A side is the part
  when it starts in material or meets it within 0.05 mm of the edge's
  height; else it is open, with the first material it meets as its floor,
  or none (through).

- One side open: its floor, which must be met at the same height
  0.15 mm from the edge too (level; a fillet or slope at the wall's foot
  is refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout`
  when all places cut through, else `picked_floor`. Otherwise, and when
  both sides are open: "Auto Bottom finds no single depth under the
  picked edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain, mitcad#3351, GitHub
  mitcad/Mitcad#1132) has no inside: cut `outside`, the tool runs on its
  side away from the part (GitHub mitcad/Mitcad#1027), the opening's, and
  takes the depth there; cut `inside`, it runs on the part's side and is
  refused with the other-side message. Each outline is checked on the side
  it is cut on, a flipped one (`flipped_outlines`, mitcad#3018) on its
  flipped side.

## Surface Loft of curves through rails

A surface `loft` whose sections are curves (`curves` or `edges`) takes
`rails` as a loft of profiles does: each rail meets every section and runs
through them in order; the chains, which must be closed, are split where
the rails meet them and lofted by the kernel's `loft` with the chains as
sections, the surface bent through the rails. Open chains with rails were
refused (`unsupported: loft rails with open sections`; taken since mitcad#3822,
"Surface Loft rails along open sections"), as are rails with
`closed` or `ruled`; a `centerline` stays refused for curve sections ("a
loft of curve sections has no center line"). The Surface Loft panel no
longer refuses rails with curve sections.

## Check geometry

Result: the limits; `bodies` (each `body`, `name`, `occurrence` when
placed by one, `kind` `solid` or `surface`, `valid` (the kernel's
checker), `intersections_failed` (only when the crossing check could not
finish), `faces`, `edges`, `vertices`, `counts` (every finding found per
kind, also those not listed) and `listed`); `findings` (by body, then by
kind in the table's order; at most 200 of a kind per body): `body`,
`name`, `occurrence`, `kind`, `severity`, `part`, the `faces`, `edges`
and `vertices` it is about by name (free edges have none), `opening` (an
opening's name as Patch's `opening` takes it, `{"faces": [...], "index":
k}`, the index left out when 0), the measures above, `detail`, `unnamed`
(what it is about without a name), `at` (a point of it), `min` and `max`
(its box) and `places` (as a notice's, in the body's coordinates: its
faces, edges and vertices by name, an opening's loop as an edge named by
the opening, a free edge as an edge named `{"at": [x, y, z], "opening":
{...}}` as the application names a single free edge, a gap's `segment`
between its closest points, a `point` where something has no name);
`counts` (the findings listed per severity), `unlisted` and
`gaps_between`. Points and
boxes are in design coordinates. A body that is not there, a mesh body
("bodies[0] is a mesh body: it has no exact faces to check"), an empty
`bodies`, limits out of range and unknown fields are refused. The
application runs it as a model job with its Cancel; so do live MCP
clients (`core/mcp/src/query_jobs.rs`).

Gaps between bodies (mitcad#3307): with two or more bodies (each
placement once; the same body given twice in one placement counts once),
the free edges of different bodies are measured too, each body where the
design places it (`Kernel::check_gaps_between`), by the same rule as the
gaps within a body: the gaps a Stitch of the bodies meets. Each is a
`gap` finding, a `warning`, after the bodies' own findings (at most 200;
`gaps_between` counts every one found, `unlisted` those not listed): of
the first body (`body`, `name`, `occurrence`, its edge in `edges`), the
other body in `other` (`body`, `name`, `occurrence`, `edges`), `value`,
`largest`, `from` (on the first body's edge), `to`, `at`, `min` and `max`
in design coordinates, and `places`: first the `segment` between the
closest points in the first body's coordinates, then each body's edge
(by name, or a free edge by its opening as above, each with its own
`body` and `occurrence`), so that the view paints both edges.

## Corner Seam and Rip

**Corner Seam** (`sheet_corner_seam`) joins two flat walls that meet, or
nearly meet, at a corner. `edges` names one straight boundary of each
wall (the form Flange's `boundary` takes, from `sheet_reference`): the
ends of the two walls that face each other, the first wall first. The
corner's line is where the planes of the walls' outside surfaces (each
wall's surface away from the other wall) meet.

## Drawing picks on edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](#faces-and-edges-with-geometry), mitcad#1863): an edge stored as
a B-spline or Bezier curve within 1e-6 mm of a line or a circle is that
line or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view; before, a hole's rim was picked as the chord
between its ends (`drawing_pick` with `want` `circle` or `round` found
nothing) and no diameter, radius or angle could be placed on such a body
(GitHub mitcad/Mitcad#1115). Now, in the folded views and in a Flat
Pattern view:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked as before, now on the edges' true lines.

Code: `core/model-api/src/face_lists.rs` (`recognise_listed_edges`,
`recognise_listed_faces`), `core/model-api/src/drawing_annotations.rs`
(`geometry_kept`, `free_form`, `angle_on_straight_edges`, `pick_at_from`,
`chosen_dimension`). The mock kernel's `stored_curves` and
`stored_surfaces` store edges and faces as splines whose recognised
geometry `edge_curves` and `surfaces` give. Tests:
`core/model-tests/drawing-views/src/sheet_pick_tests.rs` (a hole's rim
and wall, a bend's arc and two flange edges stored as splines: diameter,
radius and angle by type and by Auto, a linear control; a free-form edge
beside a flange edge: Auto picks it, the Angle type the straight edge, an
angle on it refused; the dimensions after reopening and after an edit
that keeps the names) and, on the geometry kernel,
`tools/cli/drawing-sheet-picks-reported-test.py` (`cli.drawing_sheet_picks_reported`,
mitcad#3387: the reported U-shaped support rebuilt over MCP, 3 mm, a
`sheet_face` of lines, arcs, circles, rounded slots and a free-form
cut-out folded twice at 105 degrees, with a mirrored copy beside it, its
front, top, right and Flat Pattern views at 1:7.5: holes' diameters, slot
ends' and a bend arc's radii and the angle of a base edge and a flange
edge on the support and on the copy, each click worked out from the
`edges` and `flat_pattern` answers; where an edge lies exactly behind
another, as a hole's bottom rim behind its top one or a flange's far
edge behind its near one, the near one is picked, with hidden lines off
and on; the free-form edge is not picked for an angle and an angle on it
is refused; every dimension the same after saving and opening again, the
angles following an edit of both folds to 100 degrees with the picks'
names kept).

## Reference Geometry collections

A `reference_faces` ([Reference Faces and Reference
Edges](#reference-faces-and-reference-edges-mitcad3200); the UI's
**Reference Geometry**) collects whole bodies, faces and edges of bodies
of any component as one body that follows them. Each source, one body
seen through its occurrence link, holds one of:

- **`whole`** (default false, left out when false): the body as it is,
  its solids or surfaces copied whole and moved into the feature's
  coordinates by the source's link; source j's faces are named
  `<F>:inst<j+1>(<face>)`. A whole body takes no `faces` or `edges` of
  it besides.

- **`edges`** (beside or instead of faces): each edge copied as a free
  curve of the body (`Kernel::edge_copies`: its exact curve between its
  ends, apart from the other edges, also where they meet), moved by the
  link with the source's other members.

## Router Edge and router bits

| Field | |
| --- | --- |
| `body`, `face` | the body and the planar face the router sits on |
| `edges` | edges of the face the bearing runs along (along edges) |
| `path` | sketch curves (a path as Sweep's) the bit's centre follows, instead of `edges` |
| `profile`, `diameter`, `radius`, `angle` (radians, a value with its unit), `length`, `quirk`, `bearing`, `points` | the bit, as above |
| `profile_sketch` | a custom profile drawn in a sketch instead of `points`: `{"sketch", "curves"}`, straight lines joined end to end (section *Router Edge's round inside corners, profiles drawn in a sketch and library bits (mitcad#2604)*) |
| `depth` | how deep the cutter's lowest point goes below the face |
| `ends` | a path's ends: `through` (default: both run out through the body), `stopped` (both end with the bit's round), `stopped_start`, `stopped_end` |

- **Refused** with the reason: both `edges` and `path`, or neither;
  `ends` with edges ("only a path's cut has stopped ends"); points with
  another profile than `custom`; a bit the sizes do not make (above); a
  cut deeper than the bit's cutting length ("the cut is deeper than the
  router bit's cutting length"); a face that is not planar; an edge that
  is neither straight nor round in a plane parallel to the face, or not on
  it; a round edge tighter than the profile is wide, a round inside edge
  tighter than the bearing; an inside corner the bearing cannot reach
  into, a free end against a side that is neither straight nor round; an
  edge between (or beside) inside corners too short for the bearing; a
  path that is not lines and arcs parallel to the face or not joined end
  to end; a path curve tighter than the bit's radius; a profile drawn in
  a sketch that is not straight lines joined end to end into one open
  line, or given with `points` or with another profile than `custom`.

## Wood grain in the view and edge banding

**Edge banding.** `build_edit` takes `edge_banding` for a panel:

| Field | Value |
| --- | --- |
| `edges` | the banded edges: `width_1` and `width_2` along the panel's width (its design's x) at its lower and upper y, `height_1` and `height_2` along its height (y) at its lower and upper x; kept each once in this order |
| `thickness` | the band's thickness, mm, more than 0 and at most 10; 1 when left out |

## Thin Extrude of a body face or body edges

An extrusion with `thin` walls follows, besides sketch profiles and
sketch curves, body geometry directly, without a sketch:

- **A planar body face**: `profile_face` (`{"body": "F2.b0", "face":
  "F2:end(r{…})"}`) with `thin`. The face's boundary edges, as found on
  its body on every recompute, are joined into loops: the outer loop
  bounds one profile region in the face's plane and the loops inside it
  are its holes, so the walls lie as a sketch region's do (side 1 away
  from the face's area: outside the outer loop, into each hole; side 2
  towards it; `center` and `both` as for profiles). The walls rise along
  the face's outward normal (reversed by `flip` or a negative distance)
  with every extent, start offset and `direction` a face's solid
  extrusion takes; no start object, `cut_scope`, sketch `curves` or
  `edges` beside it (`a thin extrusion of a body face follows the face's
  boundary: no curves or edges beside it`). Without `thin` the face's
  extrusion is the solid one, unchanged.

## Surface Loft rails along open sections

GitHub mitcad/Mitcad#1321: two lugs, the second a mirror image stood a
quarter turn up, with a tangent Blend Curve from each corner of the first
lug's flat end to the matching corner of the second's. A surface `loft`
through the two facing edges (`edges` sections, one edge each) with the
two blend curves as `rails` (`{"feature": "F6"}`) was refused
(`unsupported: loft rails with open sections`). It now builds.

## A variable fillet's zero end without a start vertex

- The reporter's own design, in the same folder (never committed): a
  plate 10 thick on a four-sided outline with a pointed oval pocket 3.8
  deep (two cubic splines meeting at 60-degree tips; SplitFace1 splits
  the face along them and Extrude2 cuts the split face) and a surface body
  over it. `tools/cli/fillet-variable-zero-reported-test.py` (ctest
  `cli.fillet_variable_zero_reported`, skipped without the design) finds
  the pocket's two rim edges by their geometry (the `edges` query) and on
  each previews and adds the same fillet with Tangent Chain off and on:
  one valid solid that narrows to the tips (the other rim edge keeps its
  length) and takes between half and twice (1 - π/4) L / 3 of volume, the
  same with the chain on (the tips are sharp), Mid Radius edits and back
  (and, with the chain on, an End Radius of 0.5 refused in words and 0
  again), then save and reopen. Each
  spline of the design's Sketch2 starts at a corner of a closed outline in
  the same sketch, tangent to its line; the sketch's profile regions cut
  the spline 0.0177 mm from that corner, and each rim edge had a straight
  piece of 0.0177 mm at each end, which the chain took in and the
  rounding failed on. The regions keep the spline whole since
  [mitcad#3888](#a-curve-touching-another-tangentially-at-a-shared-end-mitcad3888),
  and the test checks that each rim edge is the spline whole.

## Extrude's Taper Edges

GitHub mitcad/Mitcad#1349. An `extrude` may lean only the walls of picked
profile edges, each set of them by the side's `taper` or by an angle of
its own, every other wall straight:

- A set holds `curves` (names of curves of the profiles' sketch, `c3`:
  each wall swept from a piece of the curve; a thin extrusion's walls on
  both sides of it) or `edges` (edges of the `profile_face`'s body, found
  again after upstream changes as other edge picks are, which must bound
  the face), and an optional `taper` (an expression, radians as the
  side's). Without one the set leans by the side's `taper` (0 when the
  side has none). The angle is signed as `taper`: positive moves the wall
  away from the material as it runs away from the start.

- Refused by the check: an extrusion that is a surface, a wrap, a profile
  of `curves` or `profile_curves`; `curves` with a `profile_face` or
  `edges` with sketch `profiles`; a side whose sets hold no edge; a curve
  in two sets; `side2` without `two_sides`. Its angle in Where Used is
  "edge taper" ("edge taper of side 2"). Thin walls of a face, along body
  edges or sketch curves, and a `profile_offset` take Taper Edges since
  mitcad#4001 (its own section below).

## Chamfer's vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form ([chamfer](#chamfer)):

- The form: `body` and `vertices`, a list of at least one corner, each
  vertex once. A corner has `vertex` and exactly one of `distance` (Equal
  Distance: the same distance along each of its three edges) and
  `distances` (Three Distances: each of the vertex's three edges by name
  with its `distance`, each edge once). The form has no `edges`, `sets`,
  `size`, `flip`, `reference_face`, `faces`, `all_edges`, `corner` or
  `setbacks` (mitcad#3952);
  a definition with any of them, with neither or both of `distance` and
  `distances`, with another key, or with an empty `vertices` is refused.
  A chamfer keeps its form: an `edit_feature` that would make an edge
  chamfer a vertex chamfer, or the other way round, is refused (`a chamfer
  keeps its type: …`). A refused command changes nothing.

## Taper Edges of Thin Extrude and with a profile offset

Follow-up of "Extrude's Taper Edges" (mitcad#3910; GitHub mitcad/Mitcad#1349).
An `extrude`'s `taper_edges` now also leans the walls of:

- Thin walls around a planar body face (`profile_face` with `thin`):
  `edges` of the face's body that bound the face. Each stands for the
  boundary curve `c<k>` the walls are swept from (the k-th edge of the
  face's boundary, as `face_boundary` gives them), and that curve's
  walls on both sides (`outer(c<k>[…])` and `inner(c<k>[…])`) lean. An
  edge that does not bound the face fails in words.

- Thin walls along body edges (`thin.edges`): `edges` among the edges
  the walls follow, each standing for the curve `c<k>` of the k-th edge
  listed; its walls `outer(c<k>)` and `inner(c<k>)` lean. An edge the
  walls do not follow fails in words ("a selected taper edge is not one
  of the edges the thin walls follow").

## Tangent chains

| Fields | Result |
|---|---|
| `body` | `kind` `edges`, `chains`: the groups of two or more edges (names) that a fillet or chamfer with a tangent chain rounds together when one of them is selected |
| `body`, `faces: true` | `kind` `faces`, `chains`: the groups of two or more faces (each by its first name) that a shell, draft, replace face or offset face with a tangent chain takes together (offset face: mitcad#2438) |
| `body`, `edge` (or `face`) | `chain`: the chain that holds the edge (face), or the edge (face) alone; `count`: its length. An edge or face the body lacks is an error; a missing edge's error lists existing edges that share a face with it ([Suggestions for an edge that is not found](commands.md#suggestions-for-an-edge-that-is-not-found)) |

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Approximate development by triangulation

The feature informs how approximate the pattern is, for example "laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm". The Flat Pattern
(`flat_pattern`) gives it as `approximation`: `method` (`triangulation`),
`triangles`, `edges` (the largest difference, mm, of a length along the
pattern's edges from the faces'), `across` (of a length across it: the
faces' lines between the edges, the straight lines between them, the
diagonals not laid), `seam` (opened at a seam) and `folds` (`start`, `end`
in flat coordinates and `angle` in degrees, positive folded towards the
side seen: where two triangles meet at 0.01° or more); `sheet_bodies`
gives it without the folds. `export_flat_pattern_dxf` with `"folds": true`
writes the fold lines on `BEND_UP` and `BEND_DOWN`. The folded body stays
as it was; sheet features refuse the sheet ("the sheet is laid flat
approximately, by triangulation"), `flat_point` has no place on the body
for it, and ordinary features take its sheet meaning away. The kernel
samples each face over its parameters (`Kernel::sheet_face_grid`). Tests:
`sheet/folded/triangulated_tests.rs`, `geometry.sheet_face_grid`, the CLI
fixture `sheet_convert_triangulated`, the UI test
`sheet-convert-triangulated`.

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Holes, faces cut out of their surfaces and fans in the triangulation

The same feature with faces that have holes, faces cut out of a larger
surface (their outer boundary off their surface's parameter lines), and
strips whose two edges meet where they start or end (a fan). Each point of
a face's boundary, sampled with the face (`Kernel::sheet_face_grid` with
`edge_steps`), is laid out with the triangle of its strip it lies in,
keeping its place on the triangle's plane. A hole becomes a hole of the
pattern; the edges of a face cut out of its surface make the pattern's
outline with the other faces' edges, joined end to end (refused when they
do not join: such a face must keep the whole edges it shares with the
faces beside it). Every such edge is measured as the strip's edges are,
and counts in `edges`. Fold lines are kept only where there is material.
A strip whose edges meet where it starts lays its first quadrilateral as
one triangle (the pattern's y axis then runs to the next straight line's
far end); edges meeting between the strip's ends were refused until
mitcad#2574 (below). The Flat Pattern's `approximation` gives
`holes`, the number of holes laid out.

Where two faces meet at an angle, their points at the neutral surface
behind the edge they share lie apart; the strip runs through their mean,
the difference shared out evenly along each face. Moving only the shared
line there put the difference into the face's last strip, narrower with
more triangles, so a larger `triangles` could give a larger `edges`; now
the pattern near such an edge does not depend on the count, and `edges`
falls with more triangles. `across` does not (mitcad#2585): on faces that
are not developable a pattern keeping the rails and the rungs stretches
the lines between the rails, and fewer, wider triangles hide part of that
stretch, so `across` climbs with the count towards the faces' own stretch
and settles there (the offset transition 1 mm behind its faces: 1.129 mm
at 24 triangles, 1.346 at 48, 1.384 at 128). Tests: `sheet/folded/triangulated_tests.rs`
(a hole and a face cut out of a cylinder, two fans, the transition's
deviation stepped from 24 to 128 triangles), the CLI fixture
`sheet_convert_triangulated` (a transition with a round hole through two
faces; since mitcad#2600 also a fan thickened from a surface loft between
an arc and a line that start at one point, below).

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Edges meeting midway, and planes with cones in the triangulation

The same feature on two more kinds of strip:

- **Edges that meet between the strip's ends.** Where the strip's two
  edges meet at a straight line across it that has shrunk to a point (two
  faces that meet at a point, such as a loft between two sections that
  touch there), the strip is split at that point into two fans: the one
  before ends at the point, the next starts from it, laid beside the first
  and turned about the point so that its corner there opens away from the
  first's. The pattern is one outline that passes through the point twice,
  touching itself there only. Both fans are measured as any strip is, and
  count in `edges` and `across`. Edges that run together over a stretch
  are refused ("the strip's edges meet along a stretch of it"). A meeting
  point inside one face is split there only where a line of the face's
  grid across the strip runs through it; elsewhere inside a face it is
  refused since mitcad#2600 (below).

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Fans in the CLI fixture, a square-to-round, and edges meeting inside a face

- **Fans thickened.** A surface loft between open sections that meet at a
  point (curves within 1e-7 mm there) moves their meeting ends onto one
  point and makes the loft's side there a degenerated edge (mitcad#2584,
  at the sections' ends). Since mitcad#2600 the same is done where the
  sections meet at an inner joint of each (two arcs through a point and
  two lines through the same point: the loft's two faces are fans that
  meet there): each face gets its own degenerated edge at the point, and
  the two faces share only that vertex. The kernel's offset takes one
  shell whose faces are joined through edges (it refused the two fans as
  "not a connected shell" at every thickness and join), so Thicken now
  thickens each part of a surface body whose faces are joined through
  edges on its own and joins the parts' solids (a fuse, the faces keeping
  their names; the two fans touch at the point and stay two solids, kept
  in one new body: Thicken's `new_body` makes one body of each surface
  body with all its solids, where the extrusion's operation made a body
  of each solid, which put the second fan in a body of its own). Both fans are back in the CLI
  fixture: the fan from one point and the two fans meeting midway,
  thickened 2 mm, -2 mm and 2 mm symmetric, converted by triangulation,
  `edges` under 0.5 mm.

- **Edges meeting at the neutral surface.** The pattern is laid K t
  behind the faces. Where the strip's edges meet on the faces, a straight
  line across there is now one point behind them too: behind the point
  where two fans meet, each fan's normals are its own and the two points
  behind it lay apart (0.9 mm at 1 mm behind), so the strip was not split
  there and `edges` came out above 1 mm. The faces' points behind them
  are moved to that one point by a shift shared out along each face, so
  the edges behind them stay smooth up to the point. The kernel's grid
  now gives a fan's tip the surface's normal also where its side
  collapses to the point only within a rounding: the derivative across it
  is noise there, and a normal from it (straight up at the fixture's fan)
  put the point behind the tip 1.92 mm off its edge, so `edges` came out
  at 0.76 mm and 1.07 mm.

### Patch, Stitch and Thicken > patch

- `boundary`: a closed loop of a body's edges, one new surface body of one
  face `<feature>:patch`. The loop is `edges` (named edges; every edge a
  name without `#k` resolves to) or `opening`: a loop of the body's free
  edges (edges of one face only, the open boundary of a surface body,
  which have no names of their own), the `index`-th (default 0) in the
  kernel's geometric order of those whose edges bound exactly the faces
  named in `faces`. The `open_boundaries` of a body are the kernel's
  (`Kernel::open_boundaries`: each loop's faces and points along it).
  Beside `edges` (or alone), `openings` (mitcad#1955) adds free edges as
  the surface features take them ([Free edges](#free-edges): an opening
  and the edge nearest each point of `at`, or the edges of `faces`):
  named and single free edges in one loop, so that a patch can close part
  of an opening (the second example: a wall of an open tube, its top and
  bottom free edges and its two corners). The kernel gets them as
  `PatchLoopSpec::openings` beside `PatchBoundary::Edges`.

- `sketch_curves` (mitcad#1972): sketch curves in the loop beside `edges`
  and `openings`, each entry `{"sketch", "curves"}` (curves of a planar or
  a 3D sketch, projected ones too, as a boundary surface takes them; not
  `chain` or `reversed`), so that a line across an opening closes part of
  it with free edges (the third example: two top free edges of an open
  tube 20 x 10 and a sketch line from corner to corner across its top,
  a triangle). Their order does not matter; each curve's ends must meet
  the ends of the loop's edges or of another curve within 0.01 mm (the
  kernel joins them there). The patch only passes through them (G0, as
  `edge_continuity` cannot name them); `continuity` is for the edges. The
  kernel gets them in model space as `PatchLoopSpec::curves`; the patch
  depends on their sketches.

- Refused: neither regions nor a loop; `opening` with `edges` or
  `openings`; points `at` without an `opening`; a
  continuity of an edge not in `edges`; an opening that is not there
  (`body F5.b0 (from Stitch1) has no opening along the faces …`, or fewer
  of them than `index`); edges that do not close up into one loop;
  `sketch_curves` without `edges` or `openings` (`no edges or opening to
  fill selected`) or with `opening` (`a whole opening is a loop by
  itself; …`), `reversed` curves, curves their sketch does not have; when
  it is computed, a closed curve (a loop by itself), a curve that meets
  the loop at one point only, and edges and curves that do not close up
  into one loop (`the edges and sketch curves of the patch do not close up
  into one loop`).

### Surface modelling > Free edges

A surface body's open boundary is made of free edges (edges of one face
only), which have no names of their own (`E{a|b}` needs two faces). The
features that take free edges take them as `openings`
(`features/sheet_edges.rs`; a surface loft's `edges` section too,
mitcad#2395, see [loft](commands.md#loft)):

```json
"openings": [{"opening": {"faces": ["F3:side(c1)", "F3:side(c2)"], "index": 1},
              "faces": ["F3:side(c1)"], "at": [[10, 0, 5]]}]
```

- `opening`: a loop of free edges as [patch](#patch)'s `opening` names
  it: the `index`-th, in the kernel's geometric order
  (`Kernel::open_boundaries`), of those whose edges bound exactly
  `faces`. Left out: every opening of the body.

- `faces`: only the free edges that bound these faces; left out: all of
  the opening's.

- `at`: of those, only the edge nearest each point (mm, the component's
  coordinates; with an `opening` only); left out: all. A surface of one
  face has one loop of free edges, all bounding that face: the points
  pick some of them, as an import's picks do.

### Surface modelling > ruled_surface

A new surface body: strips `distance` wide (more than 0) off chains of
the body's edges (`edges` and the free edges of `openings` together, each
run of them joined end to end a chain, open or closed; none branches).
Each edge leaves the
face beside it (`face` where an edge lies between two faces), and the
strip goes

### Surface modelling > extend_surface

The surface body's faces extended `distance` (more than 0, along the
surface; a negative one sets the boundary back and `to` replaces the
distance with an object, both in `commands.md`, "Extend: a setback and
To Object") past free edges (`edges` by name, or `openings`): `natural`
continues the surface (an analytic surface its parameter range, a
B-spline its polynomials), `tangent` leaves the edge tangent to it (G1),
`curvature` also with its curvature (G2; both by OCCT's
`GeomLib::ExtendSurfByLength`). The body keeps its id and its faces their
names: each extended face stays one face; the faces are sewn again where
they meet. A face is extended where it is bounded by its surface's
parameter range only (four sides, no holes), and each edge must run along
a side of that range (`unsupported: …` otherwise, except Natural past
trimmed boundaries, below); a solid is refused.
Extending a whole periodic surface onto itself fails. A planar face
trimmed inside its plane (any outline, e.g. a wall cut at a slant,
mitcad#1955) is extended past straight edges of any direction instead:
the plane continued away from the face up to the line `distance` from
each edge and parallel to it, joined to the face as one face (every mode
alike); past a curved edge of such a face it takes the path past trimmed
boundaries (below). The extension's
sides continue the face's neighbouring edges (their tangents at the
shared vertices, as straight lines), so a face cut at a slant keeps its
outline; where the neighbour is picked too, the two end lines meet in a
mitre and the corner is filled (mitcad#2056, GitHub mitcad/Mitcad#462).
A side is square to its edge where the neighbour cannot be continued:
it turns back into the face (a reflex corner) or meets the end line at
less than 15 degrees, or the strip's two sides would cross before the end
line. Tests: `geometry/tests/test_surface_modelling.cpp`
(`test_a_trimmed_plane_is_extended_past_one_edge`: a trapezoid extended
past its bottom and its slanted edge, picked by a point each, the long
edges continued; `test_a_trimmed_plane_is_extended_round_a_corner`: two
adjacent edges of a rectangle, one larger rectangle;
`test_a_trimmed_plane_falls_back_to_square_sides`: a reflex corner and a
neighbour under the angle limit) and the ctest
`cli.extend_slanted_plane_reported` (the reported design under
`MITCAD_MITCAD_REPORTED`: its slanted edge extended by 26, four edges,
the long edges one straight edge each).

### Surface modelling > Chains of edges

Blend Surface, Boundary Surface and Match Surface take chains of a
body's edges: `body`, named `edges` and free edges of `openings` ([Free
edges](#free-edges)) that join end to end into one chain (open or
closed), and `face` (`target_face` for a match), the face beside the
chain where an edge lies between two faces (else each edge's one face;
needed for G1 and G2 only). The body may be a surface body or a solid;
it is not changed unless the feature says so.

## Feature inputs

| Query | Fields | Result |
|---|---|---|
| `feature_inputs` | `uid` (the feature) | `uid`, `name`, `stored` (whether the feature's last build kept inputs), `edges` (the picked edges, one polyline each: `[[x, y, z], …]`, millimetres in the feature's component; empty when none are kept) |

None are kept (`stored` false, `edges` empty) for a feature not built since
the document was read without building (its next build keeps them), one
that failed, is suppressed or lies after the history marker, and a
feature of a kind without picked inputs. A feature that does not exist is
refused (`feature F99 does not exist`).

The inputs are of kinds of their own, each a field of the answer, so
that other kinds (the faces of a Shell or a Draft, a Hole's points) can
follow beside `edges` without changing it.

## Dogbone

- `edges`: inside corner edges, taken whatever their direction. Each must
  be straight and an inside corner: an edge that is not fails the feature
  with the reason (`edge E{F1:side0|F1:side1} is not an inside (concave)
  corner`, `edge E{F4:side0|F4:top} is not straight`).

- Neither `edges` nor `faces`: every straight inside corner edge of the
  body parallel to the tool axis. Picks that give no corner fail (`the
  body has no inside corner along the tool axis`).

## Control cages of imported Form bodies

Lengths are mm in the body's component. `vertices` are the control
vertices with their own control points (`weight` when not 1; `tag`
`dart`, `crease` or `corner` by the creased edges at them, absent when
smooth); `faces` their rings (indices into `vertices`); `edges` with the
knot interval (when not 1), `crease` and `boundary`; `grips` the secondary
control points of vertices; `settings`, the tolerances and `native` (the
source's other records, as written) what the source declares. The cage
is saved and read with the design and does not take part in the body's
evaluation (the body is its B-rep data; the cage is not in the
definition's fingerprint); where it maps onto a Form's cage it opens as an
editable Form ([Forms from imported cages](#forms-from-imported-cages-mitcad1757)). A cage whose
indices name no vertex, whose numbers are not finite or whose knot
intervals are not positive fails the feature's check.

## Form: subdivision surfaces from a control cage: `form` and `form.*`

| Command | Fields | Result |
|---|---|---|
| `form.create` | `primitive` (one of: `{"type": "box", "size": [x, y, z], "segments": [nx, ny, nz]}` (default 1 each), `{"type": "cylinder", "diameter", "height", "segments"` (round, default 8), `"rows"` (default 1)`}` about z with a cap at each end, `{"type": "sphere", "diameter", "segments"}` (a box cage of that many a side on the sphere, default 2), `{"type": "plane", "size": [x, y], "segments": [nx, ny]}` (facing +z: a surface body), `{"type": "face", "body", "face", "thickness"}` (a planar face's outline: one face, a surface body; with `thickness`, a slab standing on the face), `{"type": "cage", "cage"}` (a cage as the definition has it)); `center` [x, y, z] (default the origin; a face's outline stays where it is); `symmetry` (optional: `"x"`, `"y"` or `"z"`, the plane through `center` square to that axis, the primitive's segments along it made even (a cylinder's round ones a multiple of four) so that vertices lie on it; or `{"origin", "normal"}`); `operation` (default `new_body`), `participants`, `name` | `uid`, `name` (`Form1`), `vertices`, `faces` (the stored half's counts), `closed`, `error` when the Form failed |
| `form.move` | `form`, `vertices`, `edges` ([a, b]), `faces` (ids in the whole cage), `by` [x, y, z], `preview` | `moved`: the stored vertices that moved; undo step `Move in Form1` |
| `form.rotate` | `form`, `vertices`, `edges`, `faces`, `axis` [x, y, z] (its direction), `origin` (default: the selection's centre), `angle` (radians, right-handed), `preview` | `moved` |
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |
| `form.set_positions` | `form`, `positions` [{`vertex`, `at` [x, y, z]}] (a drag: where each vertex goes, in the whole cage), `preview` | undo step `Drag in Form1` |
| `form.extrude` | `form`, `faces`, `distance` (along the faces' normals, each vertex along the mean of its faces'; negative: inwards), `preview` | `vertices`, `faces` (the side faces on the edges round the selection); the faces moved keep their ids |
| `form.insert_loop` | `form`, `edge` [a, b], `at` (0 to 1 from a, default 0.5), `preview` | `vertices`, `faces` (the halves of the quads it split that got new ids), `edges` (the new edges across them); the loop runs across the quads on either side of the edge, from each to the one beyond its opposite edge, until it closes, meets the cage's boundary or a face that is not a quad (which takes the new vertex) |
| `form.delete_loop` | `form`, `edge` [a, b], `preview` | `removed_vertices`, `removed_faces`: the edge loop through the edge (on along the edge across at each vertex of four quads) goes, the faces either side of it become one and its vertices between two edges go |
| `form.delete_faces` | `form`, `faces`, `preview` | `removed_faces`, `removed_vertices` (those no face uses any more); the cage opens there |
| `form.fill_hole` (mitcad#1941) | `form`, `edge` [a, b] (an edge of the opening: `boundary` in `form_cage`), `quads` (default false), `preview` | `faces`, `vertices` (the new ones), `closed` (whether the whole cage is closed now); undo step `Fill Hole in Form1`. The opening the edge lies on (the loop of boundary edges through it) is filled with one face, or with `quads` and an even number `n` of edges round it with a grid of `a` x `b` quads (`a + b = n / 2`, `a` = `n / 4` rounded down; the corners where the opening turns most; the inner vertices on the Coons patch of its sides), as edge loops across one face would leave; an odd number of edges takes one face. The new faces run as the faces round the opening do. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane (a face beside the plane taken out) is refused (`the opening crosses the symmetry plane: take the symmetry away to fill it`), as is an edge with a face on both sides (`a picked edge is not on an opening of the cage: ...`) and an opening that meets another at a vertex |
| `form.bridge` (mitcad#1941) | `form`, `edges` ([a, b]: boundary edges of both sides), `loops` (default false: each edge stands for the whole opening it lies on, one edge a side is enough), `segments` (rows of quads across, 1 to 100, default 1), `preview` | `faces`, `vertices` (the new ones), `closed`; undo step `Bridge in Form1`. The picked edges make two runs along the boundary (two openings, or two runs of open edges, of as many edges each), joined with a strip of quads: the second side runs the other way along the strip, so that its faces run as the faces beside both sides; two openings are turned to where the joins are shortest; the rows between are straight between the joined vertices. On a symmetric cage the mirror image is bridged too, unless the bridge joins a side with its own mirror image. Refused in words: an edge not on an opening, more or fewer than two runs (`a bridge joins two openings or two runs of open edges: the picked edges make 3 apart`), sides of different lengths or an opening with a run |
| `form.crease` | `form`, `edges`, `vertices` (made corners), `sharpness` (left out or null: sharp for good; a number: that many steps; 0: smooth again, and the vertices no longer corners), `preview` | undo step `Crease in Form1` |
| `form.symmetry` | `form`, `plane` (null: none, the mirrored half becomes the cage's own; `"x"`, `"y"`, `"z"` through `center`, default the middle of the cage's box; or `{"origin", "normal"}`: the half on the side the normal points to is kept, the other becomes its mirror image), `center`, `preview` | refused when a face crosses the plane (`a face of the cage crosses the symmetry plane: insert an edge loop on the plane first`) |
| `form.set_cage` | `form`, `cage` (as the definition has it), `preview` | the cage replaced whole (an editor's own edit, an import), undo step `Edit Cage in Form1` |

| Query | Fields | Result |
|---|---|---|
| `form_cage` | `uid` | `uid`, `name`, `vertices` [{`id`, `at`, `mirror`, `corner`}], `edges` [{`vertices` [a, b], `boundary`, `creased`, `sharpness` (a semi-sharp crease's)}], `faces` [{`id`, `vertices`, `center`, `normal`, `mirror`, `name`: the reference that finds its faces on the body, `F3:cage(2)`}], `closed`, `symmetry`, `stored`: the cage as the definition has it. The whole cage, mirrored half and all: what an editor draws and picks |
| `form_limit` | `uid` (a Form) or `cage` (a cage as the definition has it), `levels` (1 to 5, default 3) | a triangle mesh of the limit surface without the kernel: `positions` and `normals` (flat x, y, z), `triangles` (flat, three indices each, counter-clockwise seen from outside), `faces` (each triangle's cage face id), `closed` |

## References between the entries of a command array

**When one array is enough, and when a query is needed.** One array
holds a sketch, its curves joined by references, the constraints and
dimensions on them (by `made`, `entities` and `inputs`) and features whose
references are made in the array or picked by geometry: a profile by a
point inside it (`{"sketch": {"ref": "sk.uid"}, "point": [u, v]}`), a
fillet's edges by a filter. A query is still needed for topology the
array cannot name ahead: the faces and edges of a body built in it
(their names come from the modelling history; query `faces` or `edges`,
or pick them by a filter), a profile no point picks alone, and to check
the result. Region keys and edge names from an earlier run are no plan
for a design made the first time: they hold only where the same steps
made the same geometry.

## Texts in a sketch's DXF and Explode Text

**Explode Text.** `sketch.explode_text` replaces a text by plain sketch
curves where it is laid out now:

- **Later features keep working.** The names later features use for the
  text's pieces are rewritten to the new curves' ids, as the 3D sketch
  conversion rewrites later features' paths: a profile region whose key
  names the text's contours (`r{t5.g2.c0}`, in a feature's profile of
  this sketch) takes the key of the region with the same area and centre
  after the explode; the faces, edges and vertices of the features that
  sweep the sketch's profiles take the new segments (`F3:side(t5.g2.c0)`
  becomes `F3:side(c12[c11,c13])`, `F3:end(r{t5.g2.c0})` the new region's
  cap; names in keys, a fillet's edge, the same way). A side face
  numbered `#k` among the pieces of one contour (the pieces of a split
  face are numbered in geometric order) takes the piece whose middle it
  passes nearest to, on the bodies before the explode. A face without
  `#k` means every piece: in a list (a fillet's `edges`) it becomes every
  piece's, and an edge numbered `#k` between such faces is the k-th
  piece's, in the order the old loop ran. The result's `rewritten` lists
  the features changed; the rewrite is part of the one undo step.
