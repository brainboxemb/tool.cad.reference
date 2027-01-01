{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "faces",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/faces.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/faces.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |

### Queries > Faces and edges with geometry

The `faces` and `edges` queries tell where each face and edge is,
in the body's component's coordinates, mm and radians:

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
  `between` (one or two surface types, `["cylinder",
  "sphere"]`, the types of the two faces the edge lies between, in either
  order; one type: at least one of its faces of it). All given
  filters apply together.

- With a filter, `offset` or `limit` the answer is an object: `total`
  (the number of items that match), `offset`, and `faces` or `edges`, the
  matching items from `offset` on, at most `limit` of them, each with its
  `index` in the body's face or edge order. Without them it is the array
  of every item. `most` (a number) shortens only that plain list: a body
  with more items than it gives an object with the first `most` of them,
  `total`, `offset` and a `hint` that names the filters; one with no more
  gives the plain array. MCP adds `most` 40 to a query without a filter, so
  that a face list never fills an agent's context unasked. The way to a
  face that is known by its direction is the filter:
  `{"query": "faces", "body": "F2.b0", "normal": [0, 0, 1], "geometry": true}`.
  A large body (hundreds of faces of holes)
  is read in pages this way; a modelled thread's (thousands of turns,
  about 16 000 faces) must be over MCP, whose answer in one piece with
  geometry passes its 8 MiB response limit.

- A face stored as a B-spline, Bezier, revolution or extrusion surface
  that lies within 1e-6 mm of a plane, cylinder, cone, sphere or torus is
  that one, its `surface` type and geometry both, and an edge stored as a
  B-spline or Bezier curve within 1e-6 mm of a line or circle that one,
  as `Kernel::face_geometry` and `Kernel::edge_geometry`
  read a single face or edge
  ([construction geometry](construction-measure.md#construction_plane-construction_axis-construction_point)): the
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

### Queries > Tangent chains

| Query | Fields | Result |
|---|---|---|
| `tangent_chains` | `body`; `faces` (default false); `edge` or `face` (optional) | `body` alone: `kind` `edges`, `chains`: the groups of two or more edges (names) that a fillet or chamfer with a tangent chain rounds together when one of them is selected. With `faces: true`: `kind` `faces`, `chains`: the groups of two or more faces (each by its first name) that a shell, draft, replace face or offset face with a tangent chain takes together. With `edge` (or `face`): `chain`, the chain that holds the edge (face), or the edge (face) alone, and `count`, its length. An edge or face the body lacks is an error; a missing edge's error lists existing edges that share a face with it ([Suggestions for a missing edge](#suggestions-for-a-missing-edge)) |

## References within a command array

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

## Dependencies of a design object

A branch whose child's definition names geometry on the parent (a
constraint's or a joint's faces, a fillet's edges, the face a sketch lies
on, what a sketch projects) lists it in `geometry`, with `used_by`, the
feature that uses it (the child). A branch that names none (a profile, a
whole body, a parameter, a cut scope, a placement) has neither. Each item
has its `kind`, its names, and `source`, the occurrence path from the root
it was picked at (`O1/O3`; `""` in the root; the placement the feature's own
component is first shown at for its own geometry; left out when that
component is placed nowhere):

- `free_edges`: a surface's open edges: `body`, `opening`, `faces` (only
  those that bound them) and `at` (the one nearest that point), each when
  given;

#### Feature definitions > blend_curve > Blend Curve from open edges of surface bodies

- `curve` `{"body", "free_edges"}`: `free_edges` an `openings` entry of
  the surface features (`opening`, optional `faces`, `at`); its point (in
  the coordinates of the body's component, as the view names a free edge
  by its middle; one point written bare, `[x, y, z]`, is read too) picks
  the opening's edge nearest it, which must be one edge (an entry
  without a point: the opening's only edge). `end` is the edge's start
  or end in the direction of its curve, as for a named edge.

#### Feature definitions > reference_faces, reference_edges > Sources of a reference

`sources` lists one entry per body. Each holds the body, its picks and,
for a body of another component, its link as a Derive's (`{"source":
<occurrence path>, "target": <path>}`); a body of the feature's own
component needs none. A source of a `reference_faces` holds one of:

- **`whole`** (default false, left out when false): the body as it is, its
  solids or surfaces copied whole and moved into the feature's coordinates
  by the source's link; source j's faces are named `<F>:inst<j+1>(<face>)`.
  A whole body takes no `faces` or `edges` of it besides.

- **`faces`**: copied in place (as `offset_surface` copies them at 0) and
  moved by the link; source j's faces are named
  `<F>:inst<j+1>(<F>:offset(<face>))`.

- **`edges`** (beside or instead of `faces`): each edge copied as a free
  curve of the body (`Kernel::edge_copies`: its exact curve between its
  ends, apart from the other edges, also where they meet), moved by the
  link with the source's other members.

### Projections > Projecting an open edge of a surface body

An open edge of a surface body (an edge of one face only, a free edge) has
no topological name, so a projection keeps it as a Blend Curve end does: by
its opening and a point on it. `source` of `sketch.project` may be the free
edge in the form a Blend Curve end and a Composite Curve pick keep:

- `free_edges`: `opening` (`faces`, `index`, as the surface features'
  openings) and exactly one point `at` (in the coordinates of the body's
  component; one point written bare, `[x, y, z]`, is taken too), which
  picks the opening's free edge nearest it. No `faces` narrowing; a whole
  opening (no point) is refused in words.

### Feature definitions > curve_on_face

`curve_on_face` makes a free curve through fit points on one face, or on
several faces of one body that meet at edges, as one curve:

- `faces` (optional): the further faces after `face`, faces of the same
  body, each chosen once ([Curve on Face across several
  faces](#curve-on-face-across-several-faces)); left out for a curve on one
  face.

- Each link is `{"source": <occurrence path>, "target": <where the curve's
  component is seen>}`, the root's empty path left out. `faces`, `start`,
  `end`, `links` and `datum_links` are left out when empty, so a curve
  without them reads and writes as a plain curve on one face.

#### Feature definitions > curve_on_face > Curve on Face across several faces

A `curve_on_face` may run over several faces of one body that meet at
edges (the flat top of a part and the rounded ends beside it), as one
curve:

- A curve on one face (no `faces`) is made by `Kernel::curve_on_face` and
  `Kernel::curve_on_face_with_ends`. `links`, the points' coordinates and
  their carrying go by the faces' one body, as for one face.

#### Feature definitions > curve_on_face > Curve on Face carried through copies, moves, saves and replacements

`face`, every entry of `faces`, the links and the points go through the
edits of the design together, so the curve keeps lying on its faces and a
Sweep, Loft or Pipe along it still builds:

- **Copy and Paste New** of the component holding the body and the curve:
  `face` and every entry of `faces` name the copy's body and its faces
  (Copy maps every reference of the definition); of a component whose
  curve reads another component's body through `links`: the faces stay
  that body's, seen from the copy's occurrence.

- **Move Features into a Component** (`move_to_component`, a new
  component or an existing one placed the same way): the faces keep
  their names; a body moved along stays the curve's own, a linked one is
  seen from the new component. An existing destination placed
  differently is refused, saying that the curve cannot keep its geometry
  between placements.

- **Save Component as Design**: a body inside the saved component is
  kept; a body outside is frozen into the new design as a hidden copy
  (`{"kind": "body", "frozen": true, …}`), and `face` and every entry of
  `faces` name that copy and its faces, without a link.

- **Reparent** (`reparent_occurrence`) of the body's or of the curve's
  occurrence: the link takes the new paths; the faces are unchanged.

- **Replace Component** of the linked body's component: `face` and every
  entry of `faces` name the replacement's matching faces, by the same
  link.

- **Reorient Design**: the points turn with the faces' body; the faces
  are unchanged.

### Editing curves in a 3D sketch > silhouette_curve

`silhouette_curve` makes the curves on faces where they turn
away from a direction (their normal is square to it), or, with an angle,
where their draft along it is that angle (an isocline). It is the natural
parting line of a body along its pull direction:

- `faces`: faces of bodies or surface bodies (`{"body", "face"}`), and
  `bodies`: whole bodies, every face of each. One of the two at least (`a
  silhouette curve needs faces or bodies`); a face or a body twice is
  refused. A mesh body has no surfaces and is refused. They are bodies of
  the feature's own component.

#### Feature definitions > construction_plane, construction_axis, construction_point > How the references read edges and faces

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

### Measure > Selections by names and as entities

They take what an agent has at hand without looking up ids first, and
every refusal names the values that would be taken (`api::analysis`
`resolve_selection`, `occurrence_path`, `selection_transform`):

- **One open edge of a surface body.** An edge of one face only, on the
  open boundary of a surface body, has no name. It is given by the opening it lies on, as a
  definition names one (`faces`, the faces the opening's edges bound, and
  `index` among the openings along the same faces, 0 when left out), and a
  point `at`, in the coordinates of the body (its component's), that picks
  the opening's nearest edge:
  `{"body": "F2.b0", "opening": {"faces": ["F2:side(c1)"], "index": 1},
  "at": [20, 0, 10]}`, with an optional `occurrence`. It is `a` or `b` as
  any edge is and answers as one: `kind` `"edge"`, `length`, a round one's
  `circle` and `axis`, and `between` with the distance, the angle and the
  rest. The entity form takes it as the view names it, `kind` `"edge"` and
  the `name` `{"at": [...], "opening": {...}}`. The exact edge is measured
  (`Kernel::free_edge_copy`, a copy of that edge alone;
  `features::sheet_edges::single_free_edge`), and the body stays as it is.
  An opening the body does not have is refused (`the surface has no open
  edge where it was picked: pick the edge again`), and so is an `opening`
  without `at` or the other way round. A Measured Parameter and the
  annotations take named picks only.

## Physical Properties

| Query | Fields | Result |
|---|---|---|
| `properties` | `bodies` (default all), `components` ([Placed bodies, boxes and topology](#placed-bodies-boxes-and-topology)), `density`, `densities` {uid: g/cm³}, `temperature` (`C` or `F`, the preferred unit when left out) | `bodies`, one entry per placement of a body: `uid`, `name`, `occurrence` (a body of a component), `material`, `density`, `no_material`: true when no material is set for it anywhere (the built-in default gives `material`, `density` and `mass`), `component`, `component_name` and `component_bodies` (the body's component, its name and its own body count; not for the root's bodies), `path` (the occurrence path by uids, `O1/O4`; not for the root's bodies), `part` (a placed part's body: its definition with the values and the body's index as text, the same for equal parts), `volume`, `area`, `mass`, `center_of_mass` (design coordinates), `inertia` (3 × 3, at the centre of mass, along the design's axes), `principal_moments`, `principal_axes`, `bbox` {`min`, `max`, `size`} along the design's axes, `faces`, `edges`, `vertices`, `material_properties` and `material_properties_by_units` (a body with a material, [Units, decimals and material values](#units-decimals-and-material-values)); `total`: `volume`, `area`, `mass`, `center_of_mass`, `inertia`, `bbox`, `faces`, `edges`, `vertices`; with `components` also `components`: `uid`, `name`, `occurrence`; `units`, and `decimals` and `thousands_separator` when the design sets them |

### Physical Properties > Placed bodies, boxes and topology

The `properties` query places the bodies as the design places them and
also gives each body's overall size and its topology, and their totals
(`physical_extent.rs`):

- `faces`, `edges`, `vertices`: how many distinct faces, edges and
  vertices the body has (`Kernel::topology_counts`: an edge two faces
  share counts once, a seam edge once); the total's are the sums over the
  entries, a body counted once per placement (as its mass is). A **mesh
  body** (STL, OBJ, an imported model's mesh) has its box but no counts:
  its faces are groups of triangles, not faces on surfaces, so the three
  fields are left out, and the total sums the other bodies (it has no
  counts when no body has them).

### Section Analysis > The section query and the shapes

| Query | Fields | Result |
|---|---|---|
| `section` | `plane`, `bodies` (default all), `world` (default false) | `plane`, per body `edges`, `faces`, `length`, `area`, `holes` (the faces' inner loops: one for each opening or passage the plane passes through, so a ring is 1 face with 1 hole), `clip`, and the totals with `cut`, `kept` and `removed` ([Section Analysis past every body](#section-analysis-past-every-body)) |

## Minimum radius analysis

A minimum radius analysis is kept in the document as an
[analysis](#analyses) with `"type": "min_radius"` (default name
`MinRadius1`, `MinRadius2`, …):

| Field | Value |
|---|---|
| `bodies` | body uids whose every face is analysed (default none; always written) |
| `faces` | face references (`{"body", "face"}`) of any body, analysed besides `bodies`' faces; a face of a body in `bodies` adds nothing. Faces are named by their topological names, as a Point Cloud Deviation's |
| `limit` | mm, greater than 0: the faces whose smallest radius is under it are marked; left out: none is |

| Query | Fields | Result |
|---|---|---|
| `min_radius_analysis` | `bodies`, `faces` as above (every body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when both are empty or left out), `limit` (mm; none when left out), `deviation` (mm, the marked faces' mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `smallest` (mm, the smallest radius of all, null when no face bends), `at` (where it is, design coordinates), `body`, `body_name`, `face` (its face's name), `limit`, `under_count` and `under_area` (the faces under the limit, their exact area in mm²), `bodies`: [{`body`, `name`, `faces` (how many were analysed), `smallest`, `at`, `face`, `under_count`, `under_faces` (their names), `under_area`, `triangles`: the marked faces' triangles [[x, y, z, x, y, z, x, y, z], …]}] |

## Surface quality analyses

Zebra, Curvature Map, Isocurve Analysis and Environment Map: how smoothly
faces join and how their surfaces bend. They are analyses only: no body,
feature or export changes. Each is kept in the document as an
[analysis](#analyses) and works on `bodies` (all their faces) and on
`faces` of other bodies (face references, `{"body": "F2.b0", "face":
"F2:top"}`, which follow the model by their topological names); one of
the two is needed, and a body picked whole takes in its faces.

| Type (default names) | Field | Value |
|---|---|---|
| all | `bodies` | body uids analysed whole (default none; always written) |
| all | `faces` | face references of other bodies (default none; written when there are any) |
| `zebra` (`Zebra1`, …) | `direction` | where the stripes come from: a plane's normal or a line's direction as Draft Analysis' `pull`; `null` (the default): the design's +Z |
| | `occurrence` | the direction reference's occurrence, as Draft Analysis' |
| | `stripes` | stripes over the half turn from the direction to its reverse, 2 to 200 (default 12): their density |
| | `width` | the dark share of each stripe, more than 0 and less than 1 (default 0.5) |
| `curvature` (`Curvature1`, …) | `kind` | `gaussian` (the default; 1/mm²), `mean`, `maximum` or `minimum` (the larger or smaller principal curvature; 1/mm) |
| | `limit` | the colors' full strength at this value either way, more than 0; left out: the largest magnitude found |
| `isocurve` (`Isocurves1`, …) | `count` | u and v curves per face each, 1 to 100 (default 10): their density |
| | `curvature` | each curve colored by the normal curvature along it (default false; written only when true) |
| | `limit` | with `curvature`, as a Curvature Map's (1/mm) |
| `environment` (`Environment1`, …) | `image` | a picture file reflected in the faces; left out: the application's studio picture; an empty name is refused |

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse settings out of range, neither
a body nor a face, a reference in `faces` that is no face, a body that is
not there at the marker and a Zebra direction that is neither a plane nor
a line. The `analyses` query gives each its file form, a Zebra's with
`stripe_direction` (the unit direction at the marker), or `error` (why a
body or the direction is not there, in words). A design turned by
Reorient turns a Zebra's direction as Draft Analysis' pull.

| Query | Fields | Result |
|---|---|---|
| `surface_analysis` | `analysis` (a definition as above with its `type`; a kept one as the `analyses` query lists it, its `name`, `visible`, `error` and `stripe_direction` left), `deviation` (mm; the 3MF export's 0.03 when left out), `geometry` (true; false: the numbers only) | `type`, and per type: **zebra** `direction` (unit), `stripes`, `width`, `bodies`: [{`body`, `name`, `faces` (count), `triangles`: {`dark`, `light`: [[x, y, z × 3], …]}, `dark_area`, `light_area` (mm²), `dark_triangles`, `light_triangles`}], and the four totals; **curvature** `kind`, `unit` (`1/mm^2` or `1/mm`), `limit` (given, else the largest magnitude), `automatic`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions` (x, y, z after each other), `indices` (three per triangle), `values` (per vertex, null for none)}, `min`, `min_at`, `max`, `max_at`}], `triangles`, `min`, `min_at`, `max`, `max_at`; **isocurve** `count`, `curvature`, `bodies`: [{`body`, `name`, `count` (curves), `points`, `curves`: [{`face` (its index among those analysed), `along` (`u` or `v`), `at` (0 to 1), `points`, `normals` (flat), `curvatures` (1/mm, null for none)}], `min`, `min_at`, `max`, `max_at`}], `curves`, `points`, the extremes, and with `curvature` `limit` and `automatic`; **environment** `image`, `bodies`: [{`body`, `name`, `faces`, `triangles`, `mesh`: {`positions`, `normals`, `indices`}}], `triangles` |

## Accessibility analysis

| Query | Fields | Result |
|---|---|---|
| `accessibility_analysis` | `bodies` (all at the marker when empty or left out), `method`, `direction`, `plane`, `occurrence`, `flip`, `tool_radius` (0), `obstacles` (every shown body when left out or null) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers and faces only) | `direction` (unit, design coordinates) or `plane` {`origin`, `normal`}, `method`, `tool_radius`, `obstacles` (how many placed bodies are in the way), `bodies`: [{`body`, `name`, `area`, `accessible_area`, `partial_area`, `inaccessible_area` (mm²), `accessible_share`, `partial_share`, `inaccessible_share` (0 to 1), `reached_area`, `reached_share`, `faces`: [{`face` (its topological name; null for a mesh body), `index` (in the kernel's order), `class`, `area`, `reached_share`, `min`, `max` (the box around it, design coordinates)}], `triangles`: {`accessible`, `partial`, `inaccessible`: [[x, y, z, x, y, z, x, y, z], …] (each face's triangles in its face's class)}}], and `area`, the three classes' areas and shares, `reached_area` and `reached_share` of all of them |

## Symmetry Check

A symmetry check is kept in the document as an [analysis](#analyses) with
`"type": "symmetry"` (default name `Symmetry1`, `Symmetry2`, …):

| Field | Value |
|---|---|
| `bodies` | solid body uids, at least one, each once; kept as given, so bodies made or shown later are not added |
| `mode` | how the infinite plane of symmetry is given (default `reference`): `reference`, one origin plane, construction plane or planar face (its own plane) or fixed plane; `faces`, two planar faces parallel within the model's angular precision (whatever the tolerance), their unit normals turned the same way and added, the plane through the middle of the faces' area centroids (exactly parallel faces: their mid-plane; coplanar faces: their common plane); `points`, two points (vertices, construction points, sketch points, fixed points), the plane through their middle square to the line joining them |
| `references` | the mode's [references](core.md#references-to-geometry): one, or two (both kept); they may lie outside the checked bodies and follow the model by their topological names |
| `occurrences` | each reference's occurrence, a path from the root (`"O1/O3"`) or `null`, as a section's `occurrence`; left out when none has one. Assembly moves rewrite them as a section's |
| `tolerance` | mm, at least 0.0001 and finite (default 0.01) |

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

## Continuity analysis

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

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

## Surface type analysis

It is kept in the document as an [analysis](#analyses) with
`"type": "surface_type"` (default name `SurfaceType1`, `SurfaceType2`,
…), on `bodies` and on `faces` of other bodies as the [surface quality
analyses](#surface-quality-analyses) are, with no settings of its own:

```json
{"type": "surface_type", "bodies": ["F2.b0"], "faces": [{"body": "F4.b0", "face": "F4:side"}]}
```

| Field | Value |
|---|---|
| `bodies` | body uids analysed whole (default none; always written) |
| `faces` | face references of other bodies (default none; written when there are any) |

Other fields are refused, in commands and in design files.
`add_analysis` and `edit_analysis` refuse neither a body nor a face, a
reference in `faces` that is no face, and a body or face that is not
there at the marker. The `analyses` query gives each its file form, or
`error` (why a body or face is not there, in words). A design turned by
Reorient keeps it as it is, and assembly moves rewrite its body uids and
face references as the surface quality analyses'.

| Query | Fields | Result |
|---|---|---|
| `surface_type_analysis` | `bodies` (all at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars) when empty and no `faces`), `faces`, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `bodies`: [{`body`, `name`, `faces`, `area` (mm²), `classes`: [{`class`, `faces`, `spline_faces`, `area`, `share` (0 to 1)}, … all seven in the order above], `triangles`: {class: [[x, y, z, x, y, z, x, y, z], …], one list per class}}], and `faces`, `area` and `classes` of all of them |

#### Feature definitions > Patterns > Fillets and chamfers among the features

A `fillet` or `chamfer` may be among the `features` of a pattern or
mirror, usually with the features whose edges it rounds:

- An edge whose copy no body has by that name (none of its faces copied,
  as for a fillet patterned alone over holes an earlier pattern made, or
  its other face is another face at the copy's place) is found by its
  place: the edge whose middle (within 1e-4 mm), direction and length are
  those of the original edge, on the body before the fillet, moved by the
  element's transform. Faces (`faces` sets) are found by name only.

- A two-distance or distance-angle chamfer or an asymmetric fillet
  without a reference face measures its first distance on the first face
  of each edge's name; where the copy's name puts the other face first,
  the copy takes it with `flip` swapped, so the distances stay on the
  faces the original measured them on (also with a mirror). Sets by
  `faces`, and edges found by their place, keep the sorted order of the
  copies' names.

#### Feature definitions > Patterns > Patterns of faces

A pattern or mirror of faces (`objects` of type `faces`) makes a solid of
the faces and closes each opening, where the faces meet the rest of the
body, with a cap; with the faces it bounds a boss (joined) or a pocket
(cut), and its copies are joined or cut so. The same holds for
Rectangular Pattern, Circular Pattern, Pattern on Path and Mirror of
faces.

### Feature definitions > mirror

What mirrors share with patterns is written once, in [Patterns](#patterns):

- `faces` among the objects and their caps: [Patterns of
  faces](#patterns-of-faces); a mirror of faces onto themselves warns
  ([Copies that add nothing](#copies-that-add-nothing));

### Feature definitions > keep_pieces

- `faces`: faces of the body; each keeps the whole piece it is on.

- **Refused:** no `faces` (`no pieces to keep selected`), a face listed
  twice, a body that does not exist, a body with no solid or sheet (`the
  body has no solid or sheet to keep`); a mesh body as every surface
  operation refuses it.

- **Preview.** A preview lists every piece as `piece_choices`, as a
  split's ("Keeping only some pieces"), each also with `face` (the piece's
  first named face, which the panel's dot adds to `faces`) and `picks`
  (the indices of the entries of `faces` on it; left out when none):
  `[{"body": "F1.b0", "point": [x, y, z], "keep": {"point": [x, y, z]},
  "kept": true, "face": "F1:import(0)", "picks": [0]}]`. `point` lies
  inside a solid piece, at the centre of a sheet.

### Feature definitions > knurl

- `faces`: cylindrical faces on the outside of their bodies (`{body,
  face}`), one or more, of one body or several, each once. Refused: none
  (`no faces selected`), a face listed twice (`a face is listed more than
  once`), a face that is not cylindrical (`the face is not cylindrical: a
  knurl goes on the round side of a shaft`) and a hole's wall (`the face
  is a hole's wall: a knurl goes on the outside of a shaft`).

### Feature definitions > patch

- `boundary`: a closed loop of a body's edges, one new surface body of one
  face `<feature>:patch`. The loop is one of:
  - `edges`: named edges (every edge a name without `#k` resolves to);
  - `opening`: a loop of the body's free edges (edges of one face only,
    the open boundary of a surface body, which have no names of their
    own), the `index`-th (default 0) in the kernel's geometric order of
    those whose edges bound exactly the faces named in `faces`. The
    `open_boundaries` of a body are the kernel's
    (`Kernel::open_boundaries`: each loop's faces and points along it);
  - `openings`, beside `edges` or alone: free edges as the surface
    features take them ([Free edges](#free-edges): an opening and the edge
    nearest each point of `at`, or the edges of `faces`), named and single
    free edges in one loop, so that a patch can close part of an opening
    (the fifth example: a wall of an open tube, its top and bottom free
    edges and its two corners). The kernel gets them as
    `PatchLoopSpec::openings` beside `PatchBoundary::Edges`.

#### Feature definitions > patch > Patterns and mirrors of a Patch or a Boundary Surface

- `bodies`, `faces` and `components` objects, the copies of solid features
  and of a surface loft, and the body a stitched patch sews are copied as
  their own sections say.

### Feature definitions > thicken

- `faces` thickens faces of surface bodies without the rest of their
  bodies: `"faces": [{"body": "F2.b0", "face": "F2:side(c4)"}]`, beside
  `bodies` or in its place (either may be left out, not both). The picked
  faces of one body are a sheet of their own (`Kernel::faces_sheet`): they
  keep their names, normals and the edges they share, and an edge to a face
  that is not picked is a free edge with a `wall`. Each source body makes
  one new body, those of `bodies` first, then those of `faces` in the order
  they first come. A face that is gone fails the feature (`the body has no
  face …`); neither the other faces nor the whole body are taken instead.
  Refused when added: a face twice, and a face of a body that `bodies`
  lists too (`body … and its face … are both selected to thicken`).

#### Feature definitions > thicken > Hiding the thickened surface bodies

- A body of which only some faces are thickened (`faces`) keeps its
  visibility, as its other faces are still to be used; one whose picked faces
  are all it has at the marker hides as one of `bodies` does.

### Feature definitions > offset_surface

A new surface body of the faces (every face of the body when `faces` is
left out; with `chain` also the faces joined to them through smooth edges)
moved `distance` along their normals (the faces' orientations applied;
against them when negative; 0 copies them; any other number than a finite
one is refused: `the offset distance must be a number, got …`). Faces
`<feature>:offset(<face>)`. The body is not changed. OCCT offsets the faces
as one sheet (`BRepOffset_MakeOffset`, intersecting where neighbours meet);
a face curved more tightly than the distance on that side fails, named, as
[thicken](#thicken)'s does. A distance that closes
a face fails too, naming the face and, for a planar one, its width (`the
distance 1 mm closes face F2:side(c4): it is 2 mm wide, …`): OCCT leaves
nothing of such a face (a strip between two walls the offset brings
together) and its neighbours' offsets untrimmed. So does a result with a
face reaching far past the faces' box (more than 23 times the distance:
one left untrimmed) or one the shape checker finds not valid; no body of
unbounded faces is made. Inputs, code and tests:
[Surface modelling](#surface-modelling).

### Feature definitions > unstitch

A body taken apart into surface bodies: each face in `faces` its own new
body (`<feature>.b0`, `.b1`, … in the order named) and the faces left one
surface body that keeps the body's id. Without `faces` every face comes
apart: the first stays the body, each other one a new body. A solid comes
apart into surfaces; the faces keep their names. A face taken out and its
body removed can be patched back into a solid ([patch](#patch)'s `stitch`).
Inputs, code and tests: [Surface modelling](#surface-modelling).

### Feature definitions > reverse_normal

The surface body's faces in `faces` (every face when left out) turned over:
their normals point the other way, which decides the side
[thicken](#thicken), [offset_surface](#offset_surface) and the ruled
surface's normal mode go to. The body and the faces keep their names. A
solid is refused (its normals point out of its material: `body … is a
solid; Reverse Normal turns faces of surface bodies`). Inputs, code and
tests: [Surface modelling](#surface-modelling).

### Feature definitions > fair_surface

The B-spline faces among `faces` (every face when left out) smoothed: each
step moves the inner control points `strength` (more than 0, at most 1;
default 1) of a damped bi-Laplacian step towards a net of less bending, for
`iterations` steps (1 to 1000; default 1), none farther than `tolerance` (a
parameter, mm, more than 0; no default) from where it was. The boundary row
of control points stays, so the faces keep meeting their neighbours; with
`keep_edges` (the default) the row next to it stays too, so they keep their
tangents there. Faces of other surface types are fair already and stay as
they are; a faired face must be bounded by its surface's parameter range
alone. The body keeps its id and the faces their names. A solid is
refused. Refused when added: `the fairing strength must be more than 0 and
at most 1, got …`, `the fairing takes 1 to 1000 iterations, got …`, `the
fairing tolerance must be greater than zero, got …`. The control points keep
their number; [rebuild_surface](#rebuild_surface) fits a face with fewer.

### Feature definitions > form

- `faces`: each with an `id` and its `vertices` in order,
  counter-clockwise seen from outside; three or more, each once. Every
  edge (two vertices that follow each other in a face) is in one face or
  two, which run along it opposite ways; every vertex is in a face.

#### Feature definitions > form > Form commands

| Command | Fields | Result |
|---|---|---|
| `form.create` | `primitive` (one of: `{"type": "box", "size": [x, y, z], "segments": [nx, ny, nz]}` (default 1 each), `{"type": "cylinder", "diameter", "height", "segments"` (round, default 8), `"rows"` (default 1)`}` about z with a cap at each end, `{"type": "sphere", "diameter", "segments"}` (a box cage of that many a side on the sphere, default 2), `{"type": "plane", "size": [x, y], "segments": [nx, ny]}` (facing +z: a surface body; default 1 each), `{"type": "face", "body", "face", "thickness"}` (a planar face's outline: one face, a surface body; with `thickness`, a slab standing on the face), `{"type": "cage", "cage"}` (a cage as the definition has it), `{"type": "kept_cage", "body"}` (the control cage kept with an imported body, where it is: [Forms from kept control cages](#forms-from-kept-control-cages))); `center` [x, y, z] (default the origin; a face's outline and a kept cage stay where they are); `symmetry` (optional: `"x"`, `"y"` or `"z"`, the plane through `center` square to that axis, the primitive's segments along it made even (a cylinder's round ones a multiple of four) so that vertices lie on it; or `{"origin", "normal"}`); `operation` (default `new_body`), `participants`, `name` (default the next `Form<n>`) | `uid`, `name` (`Form1`), `vertices`, `faces` (the stored half's counts), `closed`, `error` when the Form failed |
| `form.move` | `form`, `vertices`, `edges` ([a, b]), `faces` (ids in the whole cage), `by` [x, y, z], `preview` | `moved`: the stored vertices that moved; undo step `Move in Form1` |
| `form.rotate` | `form`, `vertices`, `edges`, `faces`, `axis` [x, y, z] (its direction), `origin` (default: the selection's centre), `angle` (radians, right-handed), `preview` | `moved` |
| `form.scale` | `form`, `vertices`, `edges`, `faces`, `factor` (every axis) or `factors` [x, y, z] (not zero), `center` (default: the selection's centre), `preview` | `moved` |
| `form.set_positions` | `form`, `positions` [{`vertex`, `at` [x, y, z]}] (a drag: where each vertex goes, in the whole cage), `preview` | undo step `Drag in Form1` |
| `form.extrude` | `form`, `faces`, `distance` (along the faces' normals, each vertex along the mean of its faces'; negative: inwards), `preview` | `vertices`, `faces` (the side faces on the edges round the selection); the faces moved keep their ids |
| `form.insert_loop` | `form`, `edge` [a, b], `at` (0 to 1 from a, default 0.5), `preview` | `vertices`, `faces` (the halves of the quads it split that got new ids), `edges` (the new edges across them); the loop runs across the quads on either side of the edge, from each to the one beyond its opposite edge, until it closes, meets the cage's boundary or a face that is not a quad (which takes the new vertex) |
| `form.delete_loop` | `form`, `edge` [a, b], `preview` | `removed_vertices`, `removed_faces`: the edge loop through the edge (on along the edge across at each vertex of four quads) goes, the faces either side of it become one and its vertices between two edges go |
| `form.delete_faces` | `form`, `faces`, `preview` | `removed_faces`, `removed_vertices` (those no face uses any more); the cage opens there |
| `form.fill_hole` | `form`, `edge` [a, b] (an edge of the opening: `boundary` in `form_cage`), `quads` (default false), `preview` | `faces`, `vertices` (the new ones), `closed` (whether the whole cage is closed after the fill); undo step `Fill Hole in Form1`. The opening the edge lies on (the loop of boundary edges through it) is filled with one face, or with `quads` and an even number `n` of edges round it with a grid of `a` x `b` quads (`a + b = n / 2`, `a` = `n / 4` rounded down; the corners where the opening turns most; the inner vertices on the Coons patch of its sides), as edge loops across one face would leave; an odd number of edges takes one face. The new faces run as the faces round the opening do. On a symmetric cage the mirrored opening is filled too; an opening across the symmetry plane (a face beside the plane taken out) is refused (`the opening crosses the symmetry plane: take the symmetry away to fill it`), as is an edge with a face on both sides (`a picked edge is not on an opening of the cage: ...`) and an opening that meets another at a vertex |
| `form.bridge` | `form`, `edges` ([a, b]: boundary edges of both sides), `loops` (default false: each edge stands for the whole opening it lies on, one edge a side is enough), `segments` (rows of quads across, 1 to 100, default 1), `preview` | `faces`, `vertices` (the new ones), `closed`; undo step `Bridge in Form1`. The picked edges make two runs along the boundary (two openings, or two runs of open edges, of as many edges each), joined with a strip of quads: the second side runs the other way along the strip, so that its faces run as the faces beside both sides; two openings are turned to where the joins are shortest; the rows between are straight between the joined vertices. On a symmetric cage the mirror image is bridged too, unless the bridge joins a side with its own mirror image. Refused in words: an edge not on an opening, more or fewer than two runs (`a bridge joins two openings or two runs of open edges: the picked edges make 3 apart`), sides of different lengths or an opening with a run |
| `form.crease` | `form`, `edges`, `vertices` (made corners), `sharpness` (left out or null: sharp for good; a number: that many steps; 0: smooth again, and the vertices not corners), `preview` | undo step `Crease in Form1` |
| `form.symmetry` | `form`, `plane` (null: none, the mirrored half becomes the cage's own; `"x"`, `"y"`, `"z"` through `center`, default the middle of the cage's box; or `{"origin", "normal"}`: the half on the side the normal points to is kept, the other becomes its mirror image), `center`, `preview` | refused when a face crosses the plane (`a face of the cage crosses the symmetry plane: insert an edge loop on the plane first`) |
| `form.set_cage` | `form`, `cage` (as the definition has it), `preview` | the cage replaced whole (an editor's own edit, an import), undo step `Edit Cage in Form1` |

#### Feature definitions > form > Form queries

| Query | Fields | Result |
|---|---|---|
| `form_cage` | `uid` | `uid`, `name`, `vertices` [{`id`, `at`, `mirror`, `corner`}], `edges` [{`vertices` [a, b], `boundary`, `creased`, `sharpness` (a semi-sharp crease's)}], `faces` [{`id`, `vertices`, `center`, `normal`, `mirror`, `name`: the reference that finds its faces on the body, `F3:cage(2)`}], `closed`, `symmetry`, `stored`: the cage as the definition has it. The whole cage, mirrored half and all: what an editor draws and picks |
| `form_limit` | `uid` (a Form) or `cage` (a cage as the definition has it), `levels` (1 to 5, default 3) | a triangle mesh of the limit surface without the kernel: `positions` and `normals` (flat x, y, z), `triangles` (flat, three indices each, counter-clockwise seen from outside), `faces` (each triangle's cage face id), `closed` |

#### Feature definitions > form > Control cages kept with imported bodies

Lengths are mm in the body's component. `vertices` are the control
vertices with their own control points (`weight` when not 1; `tag`
`dart`, `crease` or `corner` by the creased edges at them, absent when
smooth); `faces` their rings (indices into `vertices`); `edges` with the
knot interval (when not 1), `crease` and `boundary`; `grips` the
secondary control points of vertices; `settings`, the tolerances and
`native` (the source's other records, as written) what the source
declares. The cage is saved and read with the design and does not take
part in the body's evaluation (the body is its B-rep data; the cage is
not in the definition's fingerprint); where it maps onto a Form's cage it
opens as an editable Form ([Forms from kept control
cages](#forms-from-kept-control-cages)). A cage whose indices name no
vertex, whose numbers are not finite or whose knot intervals are not
positive fails the feature's check.

### Surface modelling > Free edges

A surface body's open boundary is made of free edges (edges of one face
only), which have no names of their own (`E{a|b}` needs two faces). The
features that take free edges take them as `openings`
(`features/sheet_edges.rs`; a surface loft's `edges` section too, see
[Surface lofts](#surface-lofts)):

- `opening`: a loop of free edges as [patch](#patch)'s `opening` names it:
  the `index`-th, in the kernel's geometric order
  (`Kernel::open_boundaries`), of those whose edges bound exactly `faces`.
  Left out: every opening of the body.

- `faces`: only the free edges that bound these faces; left out: all of
  the opening's.

## Thicken hides its surfaces

A command that makes a `thicken` start to thicken a surface body (`add_feature` of a
Thicken, or an `edit_feature` that gives one a body of `bodies` it did not
thicken before) hides that body in the same undo step, so that the view
shows the solid made of it, as a
sketch hides when a feature first uses it: the body's `visible` becomes
false (the `bodies` query lists it with `"visible": false`). The body
stays in the design with its faces and their names; Undo shows it again,
and `set_body_visible` shows it. Which Thicken thickens which body is
compared before and after the command, so an edit that keeps them (another
thickness, the operation), a recompute and a reopen leave a body shown by
hand shown; another Thicken of the body hides it again. A body that is
hidden already, or whose visibility follows a condition (`visible_when`),
keeps it. So does a body of which only some faces are thickened (`faces`);
one whose picked faces are all it has hides. The `participants`, and
the bodies a join, cut or intersection without participants works on,
keep their visibility; deleting or suppressing the Thicken later leaves
the body's visibility as it is. The `.solidcraft` import shows a
thickened surface again unless the file names it among its hidden bodies.

## Form: one edit that turns and moves

`form.transform` scales a Form's picked cage vertices, edges and faces
along x, y and z, turns them and then moves them, as one undo step
`Transform in Form1` (Edit Form's Transform, whose handles do all three):

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |

### Surface Sweep: exact sides > flatten

| Input | Meaning |
| --- | --- |
| `body` | A surface body, or a solid. |
| `faces` | The faces, the first one the one the others are laid beside; every face when left out. |
| `cut_edges` | Edges between the faces where the net is cut open instead of folded. One between no two of the faces changes nothing. |
| `seam` | Where a face that closes round its axis is opened: a point (a vertex, a sketch point, a construction or fixed point) on it, as [References to geometry](core.md#references-to-geometry) names it. Not an edge. |
| `seam_edge`, `seam_position` | The same point as a place on one edge instead: a path of a single named edge, or of a single free edge by its `openings` (a cone surface's base edge has no name), and the share of its length from its start, 0 to 1 (0.5 when left out, an expression allowed). |
| `placement` | `keep_in_place` (default): in the plane of the first face, a curved one's the plane that touches it along the straight line its development starts at; `on_xy_plane`: in the XY plane, seen from above as from outside the body, the lower left corner of the net's box at the origin. |

### Surface Sweep: exact sides > rebuild_surface

| Input | Meaning |
| --- | --- |
| `body` | A surface body. A solid is refused. |
| `faces` | The faces; every face when left out. Faces of other surface types stay as they are. |
| `tolerance` | The farthest a rebuilt face may lie from the face it was, a parameter (mm, more than 0; no default). |
| `degree`, `spans_u`, `spans_v` | The degree both ways (2 to 7) and the spans along U and V (1 to 200 each): all three, or none of them. Left out: automatic, the fewest control points found that stay within the tolerance. |
| `continuity` | What a face keeps along its edges, so that it meets its neighbours as before: `g0` its edges, `g1` (default) also its tangent plane there, `g2` also its curvature across them. |

### Feature definitions > fillet

- A set rounds its `edges` and every edge of its `faces`, or of those
  only the ones its `topology` chooses ([Picked faces: topology and
  taper](#picked-faces-topology-and-taper)); an edge may be
  in one set only. Any number of fillets per body. Edges in
  `optional_edges` are rounded only where the body has them
  ([below](#fillet-edges-only-where-the-body-has-them)).

- `all_edges` (default false): the set rounds every edge of the body as
  it is when the fillet is computed (the FreeCAD import's "use all
  edges"), so that the edges an edit upstream adds are rounded too and
  those it takes away are no error. Such a set lists no `edges` or
  `faces`, has no `start_vertex` and is the fillet's only set:
  `{"type": "fillet", "body": "F2.b0", "sets": [{"all_edges": true,
  "size": {"type": "constant", "radius": 1}}]}`. Patterns that copy
  fillets onto their copies leave such a set out.

- `full_round`: `{"edges": ["E{…}", "E{…}"], "size": {"type":
  "full_round"}}`, no values and no slots. The set's edges are the two
  edges (or tangent chains) of one face, the middle face: the face every
  picked edge borders; each chain's other face is a side face. On every
  rebuild the geometry kernel works out the radius of the circle that
  touches both side faces and the middle face in the section across the
  edges (inside the material at convex edges, outside it at concave ones;
  with a side face at an angle it is not half the face's width) and
  rounds both chains with it as a constant set: the two roundings meet on
  the middle face, which is gone; its names go onto the rounding's faces,
  so that what referred to it finds the rounding. An edit upstream (a
  chamfer's size, a cut's angle) changes the radius with it. The radius
  is found at stations along every edge of both chains that borders the
  middle face (each face's tangent plane taken again where the circle
  touches it, at once for planes), and must be the same at all of them
  within 0.000001 mm; the circle must touch the middle face inside it at
  the middle of each edge. Refused in words, the edges and faces its
  places: a face in `faces` or `all_edges` (`a full round takes the two
  edges of the face it rounds away, not the face: pick the face's two
  edges`), one edge alone, curvature continuity, edges that share no face
  (`the edges of a full round share no face: …`) or lie between the same
  two faces, edges that meet at a corner of the face or lie on more than
  two sides of it, edges not both convex or both concave, no such circle
  touching the middle face between its edges (`no circle that touches
  both side faces touches the face between its edges: the face cannot be
  rounded away`), and a radius that would change along the edges (`the
  radius of a full round would change along the edges (from … mm to …
  mm): the face between them narrows, or the faces beside it taper or
  twist`). A full round whose radius varies is not built. Tests:
  `geometry.fillet_full_round` (a block's top between a vertical side and
  a bevel, the bevel's size changed, the refusals),
  `features::f2_tests::fillet_full_round_reads_writes_and_rebuilds` (the
  mock kernel), `cli.fillet_exact_reported` (a reported design's rounding
  as a Full Round) and the UI tests `ui-fillet-full-round`.

- `variable`: `start` at `start_vertex` (an end of the chain, or the
  kernel's start when left out; with `faces`, a corner of the face:
  [Picked faces: topology and taper](#picked-faces-topology-and-taper))
  to `end` at the chain's other end,
  through the `mid` radii at their positions along the chain (0 to 1 from
  the start, increasing). `law` chooses how the radius runs between them
  ([The natural law of a variable radius](#the-natural-law-of-a-variable-radius)):
  `level` (the default) is the geometry kernel's smooth interpolation of
  all the radii, level at both ends, along the whole tangent chain;
  `natural` the natural cubic spline of the radii by arc length. Around a
  closed chain `start` and `end` meet at the start (the `start_vertex`,
  any vertex of the chain, or the kernel's start) and must be equal with
  `mid` radii or a `start_vertex` (`around a closed chain the start and
  end radii meet at the same point and must be equal`); the positions run
  from the start in the kernel's direction round the chain, and the
  radius is a periodic smooth interpolation through the start radius and
  the mid radii, C1 all round
  (`geometry/tests/test_fillet_closed_variable.cpp`). Without either,
  unequal radii keep the kernel's law from its start round to it. `start`
  or `end` may be 0: [A variable radius that tapers to zero at its
  ends](#a-variable-radius-that-tapers-to-zero-at-its-ends).

### Feature definitions > Picked faces: topology and taper

`topology` chooses among the edges of a set's `faces`:
`both` (default, left out when written), `rounded` the outside (convex)
edges, `fillet` the inside (concave) ones, by the angle at each edge's
middle. The faces are kept and their edges found again on every build. The
set's own `edges` are rounded whichever is chosen, and an edge between
tangent faces is neither kind. Refused: a `topology` other than `both`
without `faces` (`a topology chooses among the edges of picked faces, and
the set has no face`), no edge of the kind (`the picked faces have no
inside edges to round: choose another Topology`), and an edge whose kind
cannot be told, its place painted.

A `variable` size of `faces` with a `start_vertex` whose edges make several
chains tapers along the faces (one chain alone keeps the rules of a
variable chain):

- The longest chain from the start vertex gives the direction, from the
  start vertex to its other end.

- A chain at 45 degrees or more to that direction (between its ends) keeps
  one radius: its corners share a position, the mean of theirs along the
  direction. The start vertex's position is 0, the farthest one 1.

- Every corner has the radius of the set's law (`start`, `mid`, `end`,
  `law`) at its position, and every chain runs between the radii of its two
  ends, level at them unless the law is `natural`. Where two roundings meet
  they have the same radius.

- A chain that turns back along the direction (the two long sides of a wing's
  end, which run into each other round its blunt trailing edge) has the radius
  of its turn there and follows the law on each leg, out and back; the turn of
  the longest chain is the far end. A radius of 0 there is refused.

### Feature definitions > chamfer

- `all_edges` (default false): every edge of the body as it is when the
  chamfer is computed, as for fillets (no `edges` or `faces`, the only
  set).

#### Feature definitions > chamfer > The vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form:

- The form: `body` and `vertices`, a list of at least one corner, each
  vertex once. A corner has `vertex` and exactly one of `distance` (Equal
  Distance: the same distance along each of its three edges) and
  `distances` (Three Distances: each of the vertex's three edges by name
  with its `distance`, each edge once). The form has no `edges`, `sets`,
  `size`, `flip`, `reference_face`, `faces`, `all_edges`, `corner` or
  `setbacks`; a definition with any of them, with neither or both of
  `distance` and `distances`, with another key, or with an empty
  `vertices` is refused. A chamfer keeps its form: an `edit_feature` that
  would make an edge chamfer a vertex chamfer, or the other way round, is
  refused (`a chamfer keeps its type: …`). A refused command changes
  nothing.

## Fillet edges only where the body has them

A set of a [`fillet`](#fillet) takes `optional_edges`, a list of edge
names beside its `edges` and `faces`:

```json
{"type": "fillet", "body": "F2.b0", "sets": [
  {"edges": ["E{F5:side(c1)|F5:start(r{c1})}"],
   "optional_edges": ["E{F2:side(c7)|F5:start(r{c1})}"],
   "size": {"type": "constant", "radius": 2}}]}
```

- An edge listed there is rounded with the set's size where the body has
  it by exactly that name, and left out where it does not: no error, no
  warning, and no search for an edge a sketch change renamed (an edge in
  `edges` the body lacks fails the fillet as before).

- A pattern or mirror that repeats the fillet looks for the copies of
  these edges the same way at each element, by their names only: a copy
  that has the edge rounds it, one that lacks it does not and is not
  listed among the elements where the fillet "is not repeated". A pattern
  of such a fillet is built copy by copy, never as one body copied, as its
  copies may differ from the original.

- An edge is listed once in a fillet, in `edges` or in `optional_edges`; a
  set of `all_edges` lists none.

- An edit (`edit_feature`) that leaves `optional_edges` out keeps those of
  the old sets that share an edge with the new one, but for edges the
  fillet now names itself; the Fillet panel, which has no input for them,
  edits so. An empty list takes them away.

### Feature definitions > Face features in common

The features of this file work on named faces of one body (`body`,
`faces`); Split Body works on bodies (`bodies`). A face name finds every
face it stands for (the pieces `#k` of a split face too).

### Feature definitions > shell

Hollows a body into a wall: the `faces` are removed and the body's other
faces get a wall of the given thickness.

| Field | Value |
|---|---|
| `body` | the body to hollow |
| `faces` | the faces to remove (openings); none: a closed void inside the body |
| `inside`, `outside` | the wall's thickness into the material and out of it (values, mm); at least one is given, neither is negative and not both are zero (Inside, Outside, Both) |
| `tangent_chain` | default true: the faces joined to a removed face through smooth edges are removed with it |
| `rounded` | default false (Sharp joins); true (Rounded): the wall is rounded along the edges where its offset pulls away from the body: convex edges for the outside of the wall, concave ones for the inside (a box's walls shelled Inside have no rounding, Outside they have) |
| `face_thicknesses` | optional: faces with a wall of their own thickness ([below](#shell-faces-with-their-own-thickness)) |

#### Feature definitions > shell > Shell: faces with their own thickness

`face_thicknesses` gives faces of the body a wall of their own thickness:
each entry's `faces` get its `inside` and `outside` in place of the
shell's; a side an entry leaves out keeps the shell's. The values are
slots `face_thicknesses[i].own_inside` and `.own_outside` (parameters named
"<shell> own_inside" and so on), greater than zero ("a face's own thickness
must be greater than zero, got …"). An entry gives at least one side, and
only the sides the shell's wall has (`inside` only for a shell with
`inside`, and so on). A face is listed once over all entries ("a face is
given its own thickness more than once"), and a removed face cannot have
its own thickness ("a face the shell removes cannot have its own
thickness"). The faces are references like `faces`: one a sketch change
renamed is found again with a warning (Auto Fix writes the new name), one
that is gone fails the shell with the usual explanation. Works with a
closed void, Inside, Outside and Both, Sharp and Rounded, with and without
`tangent_chain`. The names are the shell's.

### Feature definitions > draft

| Field | Value |
|---|---|
| `body` | the body |
| `faces` | the faces to draft; a draft from a parting line may leave them out |
| `plane` | the fixed plane: a plane or a planar face; its normal (from a face into its material) is the pull direction unless `pull` gives one. Left out only with `fixed_edges` and `pull`, or with `parting_edges` and `pull` |
| `offset` | moves the fixed plane (not a face) along its normal; not with fixed edges or a parting line |
| `angle` | radians, between -90 and 90 degrees and not zero ("the draft angle must be between -90 and 90 degrees and not zero, got … rad"); measured from the pull direction, not added to a cone's own taper. A positive angle removes material on the pull side, so a side face drafted about the bottom face leans in towards the top |
| `symmetric` | default false: both sides of the plane (of the parting line) drafted by `angle` |
| `angle2` | the other side's angle (two angles); not with `symmetric` ("a symmetric draft has one angle") |
| `flip` | default false: reverses the pull direction |
| `tangent_chain` | default true: the faces joined smoothly to the drafted ones are drafted with them |
| `fixed_edges` | one straight edge per drafted face, in the order of `faces` ([below](#draft-about-fixed-edges)) |
| `parting_edges` | the parting line ([below](#draft-from-a-parting-line)) |
| `other_side` | a one-sided draft from a parting line without `faces`: the faces on the line's other side |
| `pull` | the pull direction apart from the plane ([below](#draft-the-pull-direction)) |
| `move_parting_line` | default false: each side's faces turn about their far end instead of the plane ([Draft: Move Parting Line](#draft-move-parting-line)); not with `fixed_edges` or `parting_edges` |

#### Feature definitions > draft > Draft from a parting line

- **One side.** `faces` left out: at each edge of the line the face on its
  pull side is drafted (the face that runs from the edge along the pull
  direction), with `other_side` the face on its other side. Given (the
  imports name them), each face must border the parting line and each edge
  must border one of them; the faces may lie on either side of their edges.
  `other_side` without `parting_edges` is refused ("only a draft from a
  parting line drafts the faces on the other side"). Where both faces at an
  edge run from it to the same side (a curved end wall and a sloping top
  that both fall away from the rim between them), the side
  cannot tell them apart: without `faces` the draft is refused, pointing
  to the faces ("both faces beside an edge of the parting line lie on the
  other side of it; pick the face to draft in Faces", or "… lie on the
  drafted side of it; …"), and the face given alone is drafted. So is an
  edge with no face on the drafted side (a pocket's wall under a top that
  leaves the rim almost level: "no face beside an edge of the parting line
  lies on the pull side of it; pick the face to draft in Faces", or "… on
  the other side of it; …"). Faces given that meet at
  corners, their parting edges in separate chains (a pocket's walls), are
  drafted in one trim: each drafted surface continued past its chain's
  ends, the region between them and the faces closed by the faces around,
  so that each ends where it crosses the next (where that fails, one
  chain after another as before). The Draft
  command's Faces in the Parting Line type writes `faces` (app/COMMANDS.md,
  "Draft: Faces of a Parting Line draft").

- **Both sides.** With `angle2`, or with `symmetric` (`angle` on both
  sides), the faces on both sides of the line are drafted: those on its pull
  side by `angle` along the pull direction, those on its other side by
  `angle2` against it, so that a positive `angle2` narrows them away from
  the line as a two-angle draft about a plane does. `faces` left out: both
  faces at each edge (refused in words where one side has none). Given:
  each face is drafted on the side of the line it lies on, and an edge may
  have a given face on each side; a given face square to the pull direction
  at the line ("a face to draft lies on neither side of the parting line
  along the pull direction"), two given faces on one side of an edge, or a
  face on both sides of the line are refused. `other_side` is refused there
  ("a draft from a parting line on both sides of it has no other side to
  choose"). The pull side is drafted first and the other side on its
  result, each side's surfaces (or, flat faces on a straight line, its
  planes) from the body before the draft. One feature with a second angle
  keeps the line, the pull direction and the faces picked once and edited
  as one item, as a two-angle draft about a plane is one.

- **The tangent chain** carries the parting line on along the edges that
  continue it smoothly end to end (one edge at each end), whether or not
  `faces` is given. At an edge the line is carried on to, a given face there
  is drafted; otherwise the face on the side where the faces at the edge it
  continues lie (refused in words where there is none): a front whose bottom
  edge runs on round a rounding into the next side drafts the front, the
  rounding and the next side.

### Feature definitions > offset_face

| Field | Value |
|---|---|
| `body`, `faces` | the faces of one body to move |
| `distance` | a value, mm, not zero ("the offset distance must not be zero"): positive out of the material |
| `tangent_chain` | default false (left out when false): also moves the faces joined to a listed one through smooth edges, grown as Replace Face grows its faces (the faces the `tangent_chains` query groups): the front of a block with a rounded corner takes the rounding and the side beyond it, and all three move by the distance. The Offset Face and Press Pull panels write it on |
| `carry_tangent` | default false (left out when false): the roundings along the faces are kept at their radius (below); the `.f3d` import writes it on for the file's offsets of faces |

### Feature definitions > move_face

| Field | Value |
|---|---|
| `body`, `faces` | the faces of one body to move |
| `transform` | a move's motion ([move, align, scale](solid-features.md#motions-of-a-move): `free`, `translate_xyz`, `translate_along`, `rotate`, `point_to_point`, `point_to_position`, also `free_values` and `frame_to_frame`); it must be a rotation and a translation ("the faces' motion must be a rotation and a translation") and must move something ("the faces' motion moves nothing") |
| `to_object` | instead of `transform`: up to an object ([below](#move-face-up-to-an-object)) |
| `context` | optional: the absolute path of the occurrence of the feature's component the move is seen at, as a [move](solid-features.md#move)'s |

### Feature definitions > press_pull and face_run

Press Pull on a face has three ways to continue: **Offset**
([`offset_face`](#offset_face): the face moves along its normal, its
neighbours follow on their own surfaces), **Straight** and **Along the
walls**, the last two the `press_pull` feature:

| Field | Value |
|---|---|
| `body`, `faces` | planar faces of one body (each name every face it finds); each continues on its own |
| `continue` | `straight` (default): the face carried along its own normal, unturned, the new walls running straight from its outline (the face extruded as a profile and joined); `along`: the end follows the walls' course and the face turns with them, so that it stays square to the run (below) |
| `distance` | a value, mm, not zero ("the press pull distance must not be zero"): the length of the path of the face's area centre, an arc's along a turn. Positive out of the material (the new piece joined), negative into it (cut) |
| `taper_type` | `none` (default), `draft` or `scale` |
| `taper_angle` | `draft`: a value, between -85 and 85 degrees ("the taper angle must be between -85 and 85 degrees"; "a draft taper needs its taper angle"); each wall of the new piece leans by it from its edge on the face, outward positive, as Extrude's Taper Angle leans it (the outline grows, holes shrink; corners as Extrude's taper makes them), by `t tan(angle)` at run length `t` |
| `end_scale` | `scale`: a value, more than 0 (1.1 is 110 %; "the end scale must be more than 0 %: the face would close to nothing"; "a scale taper needs its end scale"): the face's whole outline grows or shrinks about its area centre, every point in proportion, linearly with the run's length to this at the end |

### Feature definitions > delete_face

- Several parts deleted together (faces that do not touch each other) are
  closed each as it is alone, so their order in `faces` does not change the
  body, also where they border one free-form face and one of them is many
  times longer than another.

## Radius of a body's rounding

| Field | Value |
|---|---|
| `body` | the body whose roundings they are |
| `faces` | one or more faces of roundings of it; each stands for its tangent chain, the roundings of the same radius that carry on smoothly from its ends |
| `radius` | the radius they get, more than 0 (a value) |

### Feature definitions > thread

- `faces`: cylindrical faces, all internal (hole walls) or all external.

## Recognize Threads

| Query | Fields | Result |
|---|---|---|
| `recognize_threads` | `body` (uid) | `body`; `threads`, each: `index` (what the command names it by), `status` (`matched`: one size fits clearly best; `ambiguous`: several fit about as well, one must be chosen; `unmatched`: none fits), `convertible` (matched and without problems), `standard` and `designation` (the matched size, else null), `sizes` (the sizes that fit, closest first: `standard`, `designation`, `major_diameter`, `minor_diameter`, `pitch`), `internal`, `right_handed`, `pitch`, `lead`, `starts`, `major_diameter` and `minor_diameter` (measured on its faces, mm), `flank_angle` (degrees, or null), `start`, `end` and `direction` (its span on the axis), `length`, `turns`, `faces` (its flanks, crests and roots and its grooves' ends: the pieces of a split face each), `problems` (why it cannot be converted as it is, in words, the geometry's refusal among them); changes nothing; takes about as long as converting the threads, and a cancel stops it; asked again while the body stays as it is, it does not try the conversions that can be made again, and `convert_threads` takes the first thread's from the try |

### Recognize Threads > thread_conversion

| Field | Value |
|---|---|
| `body` | the body |
| `faces` | the thread's faces: flanks, crests and roots, and the grooves' ends inside the material |
| `origin`, `direction` | the axis where the span starts, and its unit direction to where it ends |
| `length` | the span along the axis (mm) |
| `diameter` | the plain face's: an internal thread's minor diameter (the tapped hole's bore), an external one's major diameter (mm) |
| `groove_diameter` | how far the grooves reach from it: an internal thread's roots, an external one's (mm) |

### Feature definitions > sheet_convert

Convert to Sheet Metal: a body becomes a sheet of the rules, keeping its
uid. `face` is the first panel's front (slot 0), the material behind it; it
stays where it is. It takes its rules as a Face does: a `sheet_rules` uid,
or the rules' definition inline (a `sheet_rules` feature is then added just
before it in the same undo step). It is added and changed with
`add_feature` and `edit_feature`, takes ordinary parameters, previews,
undoes and is saved with the design; the geometry and its conventions are
in [docs/sheet-metal.md](../../../../docs/sheet-metal.md#implementation-notes-mitcad461).
The feature takes one of four routes, by the body and the fields given:

| Field | Meaning |
|---|---|
| `rules` | The sheet's rules: a `sheet_rules` uid, or the rules' definition inline. |
| `body` | The body converted; it keeps its uid. |
| `face` | The first panel's front (slot 0): a planar face, or a cylindrical or conical one (or a surface within 1e-6 mm of one). |
| `bends` | Edges between two planar faces that become bends (none: no picked bends). |
| `radius` | The bends' inside radius in place of the rules'. |
| `rips` | Edges picked as rips; each must be an edge the conversion rips anyway (below). |
| `corner_gap` | The gap between the faces at a rip, and the strip left out where a closed curved face is opened; default the rules' thickness, above 0. |
| `miter` | How the faces meet at a rip: `bisect` (default), `earlier_runs_past` or `later_runs_past` (earlier and later in the order the faces are reached). |
| `development` | `exact` (default) or `triangulated`. |
| `triangles` | The triangles of a `triangulated` development: a whole number from 2 to 4000, default 64. |
| `faces` | Further faces developed with `face` by triangulation; refused without `triangulated`. |
| `countersinks` | The diameter a countersunk hole through the sheet is developed at, without `bends`: `smallest` (default) or `largest`. |

#### Feature definitions > sheet_convert > Convert to Sheet Metal: approximate development by triangulation

With `development` `triangulated`, faces that do not lie flat exactly (a
square-to-round or rectangle-to-round transition's warped faces, a loft's
faces between two sections) are laid flat approximately, as duct work lays
them out. `face` and the further `faces` (each joined to the next along a
whole edge across the strip they form, in any order; a face that does not
continue it is refused naming it) are cut by straight lines from one edge
of the strip to the other (the faces' shared edges, a loft's lines between
its sections) into thin quadrilaterals, each split along its shorter
diagonal, and the `triangles` (shared by the faces' lengths) are laid flat
one by one, keeping their sides' lengths at the neutral surface (the rules'
K-factor from the faces' inner side). A strip that closes on itself is
opened at the first face's first edge across it, `corner_gap` (default the
thickness, above 0) wide. The body must be a plate of the thickness behind
the faces (its volume within 3 % of theirs; else `… pick every face of its
front, or split the body first`). Without `triangulated`, `faces` is
refused; with it, `bends` and `rips` are. One flat, cylindrical or conical
face asked to be triangulated is developed exactly, with the information
`the face is flat, cylindrical or conical and lies flat exactly: it is
developed exactly, and the approximate development is not needed`.

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; zero or more, default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Painted faces:** a face that shows another appearance than its body in
  the source design shows it in the linked body too, when the
  link is made and when it is read again, also in a design linked with its
  components: one of its own (`set_face_appearance`), that of a feature
  whose face it is (`set_feature_appearance`), or the look it keeps of the
  body it came from (`keep_appearances` of a Combine and other features).
  Each such face is found on the body's shape
  there; it is the linked face `<feature>:import(<n>)` at the
  same place among the body's faces (`n`: the body's first face plus that
  place). The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link is read again, a face whose appearance
  is still the one its source gave (or that has none where the source
  gave none) takes the new one, or loses it when the source's face shows
  its body's look again; a face painted on the linked body by hand
  (`set_face_appearance`) or bound to an expression keeps its own. The
  other faces show the body's appearance. A component linked with options
  (a derived part) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face has
  there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length (its
  library's `build` names the length's parameter) is the part's end face
  `<part>:end_a` or `<part>:end_b`, as the part names it. The link's
  `given` records them per body (`faces`: appearance ids by the part's
  face name).

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

- `appearance`: the body's, as the `appearances` query lists one (without
  `bodies`, `faces` and `features`), in the row and the values asked for;
  null for the default look. It is the appearance `insert_component` gives
  the body.

- `faces`: the appearances of the faces painted in the part's design, each
  with the faces' places among the body's faces, from 0.

### Picks on drawing views > Edges and faces stored as splines

A drawing reads the edges and faces of the bodies its views show
(`DrawingAnnotationsOps::geometry_kept`, the body geometry `drawing_pick`,
the Dimension tool and `add_drawing_annotation` pick from) as the `edges`
and `faces` queries do ([Faces and edges with
geometry](core.md#faces-and-edges-with-geometry)): an edge stored as a
B-spline or Bezier curve within 1e-6 mm of a line or a circle is that line
or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`, which
ask `Kernel::recognised_edge_geometries` and
`Kernel::recognised_face_geometries` about the stored ones only). A body
folded by `sheet_fold` or a sheet feature stores its flanges' planes, its
bends' cylinders and its holes' rims as splines, and so does the developed
blank of a Flat Pattern view. In such views:

- a hole's rim seen end on, or its wall, gives its diameter, a rounded
  slot's end and a bend's arc seen end on their true radius, and a hole's
  wall seen from the side its diameter, to the Diameter and Radius types
  and to the Dimension tool's Auto;

- two straight flange edges give the angle between them as the view sees
  it, to the Angle type and to Auto;

- linear dimensions are picked on the edges' true lines.

### Annotations on drawing views > Picks on drawing views

**Edges and faces stored as splines.** A drawing reads the edges and
faces of the bodies its views show (`DrawingAnnotationsOps::geometry_kept`)
as the `edges` and `faces` queries do ([Faces and edges with
geometry](core.md#faces-and-edges-with-geometry)): an edge stored as a
B-spline or Bezier curve within 1e-6 mm of a line or a circle is that line
or circle, and a face stored as a B-spline, Bezier, revolution or
extrusion surface within 1e-6 mm of a plane or a cylinder is that one
(`face_lists::recognise_listed_edges` and `recognise_listed_faces`). A
body folded by `sheet_fold` or a sheet feature, and the developed blank of
a Flat Pattern view, store their flanges' planes, bends' cylinders and
holes' rims so; in their views a hole's rim seen end on, or its wall,
gives its diameter, a rounded slot's end and a bend's arc seen end on
their true radius, and two straight flange edges the angle between them.
The pick follows the model edge or face by its name: the dimension is
measured on the model geometry, not on the lines the view draws, so it is
the same whether the view is drawn exactly or as fitted strokes. An edge
on no line and no circle (a free-form one) keeps its stored type and is
still picked whole, by its ends and for a linear dimension; where the view
draws it curved, its chord is no straight edge: the Angle type does not
pick it, Auto makes a linear dimension rather than an angle of it and
another edge, and an `angle` on it is refused (`an angle is between two
straight edges: a curved edge has no straight line to measure it on`).
Where the view draws it as its chord it is a straight edge
([Angles](#angles)). A circle's or an arc's edge seen edge
on is drawn as a straight line and is one for an angle ([Angles](#angles)). A fitted stroke the view draws is
never taken for a circle.

#### Import and export > 3MF > Faces coloured on their own in 3MF files

- The kernel meshes such a body with each triangle's face
  (`Kernel::triangle_mesh_faces`, the index in the kernel's face order;
  `geometry/io` `indexed_mesh`'s `faces`); a longest edge
  (`refinement`'s `max_edge`) splits a triangle into pieces of its face.
  Bodies without faces of their own colour are meshed by
  `Kernel::triangle_mesh`.

#### Import and export > Export Drawing Pack > What a design offers a pack: pack_items

**`pack_items`** (`{"name": "<the design file's name>"}`), on a computed
design: what it offers a pack. The answer has `name`, `stem`,
`part_number` (the root's `Part number` property, or null), `units` (the
design's length unit, the DXF files') and `rows`: the design's first,
then each component that places bodies or has drawings, then each body.
A row has `row` (`design`, `component`, `body`), `name`, `stem`,
`part_number`, `component` (a component row's uid; a body's component),
`body` (a body row's uid) and its items:

| Field | Items |
|---|---|
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it, without a [reference wing](solid-features.md#wing-structure-ribs-and-spars), which the item's `left_out` lists), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces, each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`, `the component places only the wing that a wing structure is made in`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

#### Import and export > Export Drawing Pack > The pack from the command line: mitcad-cli pack

`mitcad-cli pack <plan.json> [--json]` reads a plan: `project`,
`folder`, `prefix`, `stamp`, `schema`, `refinement`, `taken` (the
resolution of every taken name; left out, taken names are listed and
nothing is written) and `designs` (each `path`, `version`, `picks`:
`{"row": "design" | <component uid> | <body uid>, "items": ["step",
"3mf", "drawings", "faces", "flat_patterns"]}`, and `faces`: `{"body",
"face", "occurrence"}`). It prints a line per file (`Written`, `Failed`
with the reason, `Skipped`) and per kind asked of a row that does not
offer it (`Unavailable` with its note); exit status 1 when a design
cannot be read or a file fails.

#### Import and export > .f3d import with the timeline > Appearances and materials of an .f3d file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden; left out when
none), `appearances` (each made: `id`, `name`, `asset`, `schema`,
`preset`, `base_color`, `notes` on what MitCad's parameters do not hold
— translucency, emission, bump maps, an image's offset — and `texture`:
the image the colour comes from, as the file names it, with its `size` and
`offset` in mm and `rotation`; `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`; and
`missing_images`: those of all these images that the file does not hold,
left out when none; the others are the user's own, embedded in the
appearance unless a note says why not),
`physical_materials` (`asset`, `preset`, `name`, `category`,
`classification`, `density` kg/m³, `mitcad`, `bodies`) and `gaps` (what
did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`, and where images are missing a
line `appearance images not in the file: <appearance> (<image>, …), …`.
Left out when the file has none.

#### Import and export > .f3d import with the timeline > Deviating results kept at import

An item whose decoded definition builds a result that is not the file's
(its result does not measure as its history state, or the volume it adds
or removes or its new faces are off the file's,
`core/import/docs/f3d-history.md`, *Matching rules*) takes the file's
bodies; its report entry has `deviation`, how far off the result was
there:

| Field | Meaning |
|---|---|
| `volume_change` | mm³ the item adds (negative: removes) |
| `file_volume_change` | mm³ the file's operation adds or removes |
| `volume_difference` | the first minus the second |
| `relative_difference` | that against the file's change (missing when it changes nothing) |
| `largest_distance`, `area_beyond` | the largest distance (mm) of the result's new faces from the file's state after the item, and the share (0–1) of their area farther than the tolerance |
| `file_largest_distance`, `file_area_beyond` | the same of the file's new faces against the result |
| `body_volume`, `stored_body_volume` | mm³ of the bodies the item changed, after it, and of the file's bodies its operation changed |
| `tolerance` | the geometric tolerance (mm) the faces were measured with |
| `reason` | why the result is not the file's |
| `accepted` | whether it was kept |
| `missing_edges` | a rounding or chamfer the geometry kernel fails with all its decoded edges, built with some of them: the edges it leaves out (left out when none) |
| `faces` | `[{"body", "face"}]`: faces of the imported design where it deviates (of the stored geometry standing in for it; of the result where kept), for the application to select |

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

#### Import and export > .ipt import > Options and result of the .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported` (each body:
`source` `<segment>#<record>/<body>`, `solid`, `valid` (OCCT's checker),
`volume`, `raw_volume` (before the solids were oriented), `area`,
`faces`, `issues`, `messages` (the builder's, with what the checker
finds wrong), `feature` (its uid; with the history the feature that made
the body), `feature_name` (its name for a person, the one the import
report dialog shows), `bodies` with `uid`, `name`, `kind`; with the
history it lists the document's bodies after the replay); `skipped`
(bodies not built: `source`, `error`); `geometry` (the import of the
stored bodies only: `bodies`, or why there are none: `none` in the file,
or listed bodies `not found`); `warnings`; `seconds` {`read`, `build`};
and with `reference`, `reference`: `file`, `step_solids`, `solids`
(pairs: `step_body`, `step_volume`, `step_area`, `body`, `name`,
`volume`, `area`, `volume_difference`, `area_difference`),
`unmatched_step`, `unmatched_bodies`, `max_difference`, `max_relative`,
`valid`, with `deviation` `max_deviation`, and `pass` (every STEP solid
and every imported solid matched, all within `max_relative`, every
imported solid valid).

### Import and export > .solidcraft import

`{"cmd": "import_solidcraft", "path": "design.solidcraft"}` (a document
command of the bridge, like `import_fcstd`; `mitcad-cli import-solidcraft`,
File › Open and Import, the headless MCP server's `document_open`) brings a
SolidCraft design in with its history (`core/solidcraft` reads it,
`mitcad_import::solidcraft` maps it, `core/ffi-imports/src/solidcraft_import.rs`).
Options:

| Option | Meaning |
|---|---|
| `text` | the report as text (the bridge's `import_solidcraft`) |
| `report_path` | also write the JSON report there |
| `expected` | a JSON file of values to check against: `body_count`, `total.volume_mm3`, `bbox`, `bodies[]` (by name: `volume_mm3`, `area_mm2` (a surface body's), `bbox`, `appearance` (the name of its own appearance, null for none)), `timeline[].name`, `params[].name`, `sketches[]` (`curves`, `constraints`, `dimensions`), `parametric` (at least so many), `links` (the motion links that came in, exactly), `valid` (`true`: every body valid by the geometry kernel's checker, measured only then), `appearances[]` (an appearance the file's colours made, by its `color` bytes and where given its `name`, `opacity`, `bodies` and number of `faces`) and `appearance_count`; SolidCraft's own `solidcraft-cli eval` output is such a file. Volumes within `volume_tolerance` (relative, 1e-3), boxes within `bbox_tolerance` (0.01 mm); every placed body counts unless `"scope": "root"` |
| `set_parameters` | `{"name": "expression"}`: parameters (the design's names) changed after the import, before the report measures the bodies |

The result has `file`, `design`, `format` (`solidcraft`), `items`,
`bodies`, `counts` (features `parametric`, `partial`, `unmapped`,
`failed`, `skipped`) and `report`: per feature its id, name, kind,
outcome, the MitCad features it became and notes; the parameters (the
design's expression and MitCad's, a renamed one's MitCad name); the
sketches with their points, curves and constraint and dimension counts
(the file's and those that came in) and what was left out; the joints;
the motion links (`links`: per link its number, name, coupling, outcome,
feature and notes); the bodies measured (volume, area, world box per
placed body; `valid` when `expected` asks for it; `appearance`, the name
of its own appearance); the appearances the file's colours made
(`appearances`: per appearance its `name`, `color` bytes, `opacity`,
`bodies` and number of `faces`); the kinds without a MitCad counterpart
with their counts; notes; and `check` with `expected`.

### Import and export > .3dm import

- **Report** (`report`): `format` (`3dm`), `version` (the archive's: 50,
  60, 70, 80), `application`, `units` (the document's, when set),
  `file_units`, `unit_mm`, `units_assumed`, `tolerance` (the model's
  absolute tolerance, its units), `layers`, `objects` and `taken` (by
  kind), `left_out` (`type`, `count`, `why`, `design`), `components`
  (`name`, `bodies`, `occurrences`, `placed`, `component`),
  `copied_instances`, `bodies`, `solids`, `meshes`, `valid`,
  `solid_volume` (mm³, each body once), `render_mesh_fallbacks`,
  `not_built` (`source`, `error`, and for agents `object`: the object's
  index in the file; a SubD whose net makes no cage, or whose Form fails,
  is one), `forms` (each SubD's Form: `name`, `uid`, `source`, `object`,
  `component`, the cage's `vertices`, `faces`, `creases`, `corners`,
  `closed`, `built`), `checks` (every body built and valid, every solid,
  surface and mesh taken) and `pass`, `warnings`, `warning_details`,
  `notices`. The command's result: `file`, `bodies`, `components`,
  `notices`, `report`.

### Import and export > .sldprt and .sldasm import

- **Report** (`report`): a part: `container` (compound file or record
  container), `version`, `configurations` (`name`, `id`, `active`),
  `configuration`, `source` (`partition`, `imported features`, `none`),
  `transmits` (each XT transmit read: `stream`, `modeller_version`,
  `schema`, `nodes`, `bodies`), `bodies` (`name`, `kind`, `built`,
  `solid`, `valid`, `volume`, `faces`, `stored_faces`, `skipped_faces`,
  `unknown_edges`, `issues`, `bounds`, `geometry_bounds`,
  `box_holds_geometry`, `error`), `bounds`, `history`. An assembly:
  `container`, `version`, `occurrences` (`placed`, `hidden`, `suppressed`,
  `virtual`, `not_placed`, `not_rigid`), `files` (as `list_files`, with
  `outcome`: `bodies`, `assembly`, `missing`, `failed`; `error`; each
  configuration's part report with `built_bounds`, `stored_bounds`,
  `within_stored_bounds`), `parts` (`files`, `imported`, `missing`,
  `failed`), `assemblies`, `boxes`, `mates`. Both: `warnings`, `notices`,
  `seconds`. The command's result: `file`, `format`, `notices`, `report`.

### Point clouds > Point Cloud Deviation

Each sampled point's distance from a body's faces (`body`, a uid; only
the faces named in `faces`, when given), measured on the exact faces,
their edges and vertices, never a tessellation (`Kernel::boundary_distances`;
with `faces`, `Kernel::boundary_nearest`), the cloud's points taken into
the body's own coordinates where Print Analysis places the body (its first
shown occurrence). With a sign (`signed`), a point inside the material
(`Kernel::points_inside`) is negative and one outside positive; a sign
needs a body that encloses a volume (a closed solid): asked of an open
surface or a mesh it is refused in words ("the body encloses no volume
… measure the deviation without a sign"); left out, a closed solid is
signed and anything else is not. With `faces` a point's sign comes from
the whole body (inside or outside its material), its distance from those
faces only; a face name the body does not have makes the measuring fail
in words. A cloud larger than `max_samples` is sampled every n-th point.
Run inside a model job, the query reports its progress between the
kernel's calls (4096 points each) and stops when the job is cancelled.
It changes nothing in the design.

| Field | Value |
|---|---|
| `cloud` | the point cloud's name |
| `body` | a body uid |
| `faces` | face names; every face of the body when left out |
| `tolerance` | mm, greater than zero (0.1) |
| `max_samples` | 1 to 2 000 000 (100 000) |
| `signed` | true, false, or left out (signed for a closed solid) |
| `worst` | the query only: how many farthest points to list (10) |
| `distances` | the query only: each sampled point's distance too (false) |

A deviation is kept in the document as an [analysis](construction-measure.md#analyses) with
`"type": "point_cloud_deviation"` (default name `Deviation1`, …): the
fields above but `worst` and `distances`, and `limit` (mm, the colour
scale's; left out: the farthest distance measured). With `faces` the
analysis keeps them and measures from those faces only, as the query
does: `"faces": ["F2:end(r{c1})"]`.

### Point clouds > Align a point cloud

A cloud moved onto a target by a rigid motion: a body (`body`; its exact
faces through `Kernel::boundary_nearest`, only those named in `faces`
when given, where Print Analysis places the body; a mesh body by its
triangles as stored, the exact closest point of the nearest triangle
through a tree of the triangles' boxes) or another cloud
(`target_cloud`; its nearest point through a k-d tree). The motion
starts from:

- `"start": "placed"` (the default): where the cloud is;

- `"start": "shape"`: the cloud's middle and main axes (the eigenvectors
  of its covariance) turned onto the target's (a body's or mesh's
  surface sampled by area), each of the 24 turns that map axes onto axes
  tried with 20 rounds of the best fit on at most 1000 points, the
  closest kept (the root mean square divided by the share of points
  matched);

- `pairs` (`"start"` left out or `"pairs"`): at least three picked point
  pairs, `{"cloud": [x, y, z], "target": [x, y, z]}`, the cloud's points
  not on one line; their rigid fit (Horn's closed form: the unit
  quaternion of the largest eigenvalue of the pairs' 4 × 4 matrix) is the
  start.

| Command | Fields | Result |
|---|---|---|
| `align_point_cloud` | `name`, `body` with `faces`, or `target_cloud`; `start`, `pairs`, `best_fit`, `region`, `max_distance`, `max_iterations`, `max_samples` | `motion` ({`linear` row by row, `translation`}: the cloud's motion in the design), `rms_mm`, `mean_mm`, `max_mm` (the distances of the points matched, after it), `matched` and `sampled` (points), `iterations`, `converged`, `best_fit`, `pairs_rms_mm` (with pairs: their root mean square distance after the motion). The motion goes into the cloud's placement (taken into its component's coordinates), as `move_point_cloud`'s does: undo step `Align PointCloud1`, none when it moves nothing |

### CAM: Drill and holes > The holes of a setup's bodies

- `feature` and `feature_hole`: the Hole feature of this design that made it
  (by its faces' names, a copy's or a thread's piece's too) and the hole's
  index there; left out for a linked or library part's hole. `thread`: the
  thread the design has on it ([The threads CAM reads from the
  design](#the-threads-cam-reads-from-the-design)) `{designation ("M6x1 - 6H",
  " LH" when left handed), major, minor, pitch, hand: right|left,
  modelled, depth (from the hole's start; null: the whole wall), tapers}`,
  else null. A hole whose thread (a Hole or a Thread feature's) took all or
  a part of its drilled wall (a modelled thread, a cosmetic one that
  tapers, an undercut) is found by the bore measured before the thread: one
  step from its start to its bottom at the drilled diameter. `faces` names
  the piece of the wall that is left, or the wall it was when none is. So
  are the copies: those of a pattern or a mirror of the hole and its Thread
  feature, and those a pattern, a mirror, a copying `move` or a `derive`
  makes of the hole with its body, a scaled one at its own size
  (`Document::threaded_bores`). The bore goes with its body through a
  `move`, an `align`, a transfer to another component and a `scale` after
  the thread: wider by the scale across its axis and longer by the one
  along it, left out where it is not round any more. `thread` is the one
  the `threads` query lists there, at the size it has in the scaled body
  ([The thread of a body scaled after
  it](core.md#the-thread-of-a-body-scaled-after-it)). An uneven `scale`
  that puts a face of a body out of round keeps all its faces as splines:
  those that lie on a cylinder or a cone are read as that, so a plain hole
  of a cut circle is found too. A bore
  goes on to the body its body was joined to by a `combine` or another
  feature, a tool of another component where the join read it, and has the
  moves and scales of each body while it was on it. A hole through two bodies
  that were joined is one hole; threaded in the upper one only, its
  `thread` is as deep as that one. A counterbore, a countersink or a
  lower face that a later feature cut over it ends the bore there, and so
  does a joined body that fills its end (a boss sunk into its plate). The bore
  is taken only
  while it is still in the body (empty out to its wall, material around
  it): not after a later feature filled it or cut a wider hole all along it,
  nor when the kernel cannot tell.

- The cone of a cosmetic taper pipe thread (NPT, Rc, *Tapered* on; a Hole
  feature's or a Thread feature's) is a part of the drilled wall it was
  cut into, no step and no countersink: the hole goes from
  its face to its bottom and is as wide as it was drilled, also in a part
  thinner than the taper, where no cylinder is left. `faces` has the cone
  too, and a drilling picks the hole by either face. The diameter of a hole
  that is all cone is the one its feature drilled; where no feature tells
  it (a derived body), the cone's where it is narrowest.

- `faces` of a threaded hole whose thread took its wall's face names that
  wall, and a pick of the name in CAM is the bore as found here (where its
  body is now, as far as later features left it): a point, a Helical Bore's
  or a Thread Milling's hole, a live tool's hole, a work or spindle axis, a
  blind wall for Auto Bottom.

## Dogbone: `dogbone`

- `faces`: of each face, its edges that are straight inside corners
  parallel to the tool axis (a pocket's wall: its two corners); of a
  planar face across the axis (a pocket's floor, a top face), every such
  edge of the body that ends on the face.

- Neither `edges` nor `faces`: every straight inside corner edge of the
  body parallel to the tool axis. Picks that give no corner fail (`the
  body has no inside corner along the tool axis`).

- `dogbone_type`: `diagonal` (the default) puts the cylinder's centre on
  the corner's bisector, `diameter / 2 - extra` from the corner;
  `along_side` (a T-bone) keeps it `diameter / 2` off one face of the
  corner and moves it `extra` beyond the corner along that face, so that
  it notches only the other face: the picked face (in `faces`) the edge
  came from, otherwise the longer of the corner's two faces (the one that
  reaches farther from the edge).

- `axis`: the router bit's axis in the component's coordinates (any
  length, not zero), `[0, 0, 1]` by default; it chooses the corners of
  `faces` and of the body.

### Cut sheets > The `cut_sheet` query

`cut_sheet` (`drawing`, `geometry` (true)) gives `drawing`, `name`,
`component`, `component_name`, `kind`, `width`, `height` (of the material,
an offcut's box), `warnings`, `kerf`, `kerf_from_rules` and `kerf_notes`
([above](#kerf-compensation-on-cut-sheets)), `grain`, `offcut` and
`sheet_size` (with an offcut: the further sheets' size), `spacing` and
`edge` (as it was asked to be nested; left out when never given),
`expressions` (the lengths of `width`, `height`, `kerf`, `spacing` and
`edge` that are expressions, as typed), `used` (how much of the material
the parts cover, 0 to 1), `nested` (whether it is known what the layout was
nested with), `out_of_date` (why it is out of date, in words;
[below](#a-cut-sheets-lengths)), `counts` (each body, occurrence and face once: `body`, `name`, `face`,
`occurrence`, `count`, `parts`) and `parts`: `id`, `body`, `body_name`,
`occurrence`, `face` (the face it is seen along), `own_face` (chosen
rather than the largest), `faces` (the body's planar faces with their
`area`, mm²), `place`, `rotation`, `grain`, `kerf` (mm) and `size` (its outline's box
before it is turned), `box` (on the sheet; a 30 mm box about its place when it is not
worked out), `outer` and `inner` (its loops), `missing`, `error`,
`off_sheet`, `overlaps` (the parts it overlaps), a flat part's `flat` and
`bends` (their count), and with `geometry`:

- `loops` on the sheet: `{"outer", "pieces"}`, the pieces end to end with
  the material on their left (outer boundaries counter-clockwise, inner
  loops clockwise): `{"line": [a, b]}`, `{"arc": {"center", "radius",
  "start", "sweep"}}` (radians; a positive sweep counter-clockwise, a
  whole circle ±2 pi), `{"polyline": points}`, `{"spline": {"degree",
  "knots", "poles", "weights"}}` (from the piece's start to its end;
  `weights` empty when not rational);

- `splines`: the B-splines of its outline on the sheet, as the pieces'
  `spline`;

- a flat part's `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);

- `cut_lines` (`[{"line": [a, b], "length"}]` on the sheet: a kerf bend's
  slits, the tears and straight Cut marks).

## Print appearances

`setting`:

| Field | Value |
|---|---|
| `depth` | mm, 0 to 20: how high the image's brightest place stands above the face; its darkest place lies on the face. 0: no relief |
| `detail` | mm, 0.05 to 10, default 0.4: the longest side of the grid of triangles on faces with relief |
| `scope` | `all_but` (default: every face of the body but `faces`, so faces a later edit makes too) or `only` (`faces` alone) |
| `faces` | topological names of faces, followed through later edits as a face's appearance is; default none |
| `exclude` | the kinds of faces that stay smooth; default the first five below |

- **Flush faces.** Where a feature's own face lies flush with a face of the
  body the two are one face, with the names of both features, and it has
  relief or none as a whole. It is then the body's face: a thread along a
  whole boss ends in the plate's top, a lip along a rim's outer edge goes on
  from the outer walls, a gear may be as thick as the plate it is joined to,
  and the plate's top, the walls and the plate's sides keep their relief. A
  plain face is one that no feature of the kinds in the table made. Two
  exceptions: a round face stays of `threads` or `machine_elements` whatever
  shares it, as the roots of a thread or of a gear's teeth may run on into a
  shaft of the same diameter, and relief there would keep the parts from
  fitting; and a face that features of several kinds share, without a plain
  one, is of each of these kinds (a flat one of `threads` only as the table
  says). Where a joint's mating face is flush with the body's (a tenon as
  thick as its board), leave that face out by `faces`.

- **`print_appearance`** (query) says what a setting does, before or after
  it is set: `body`; optional `setting` (in place of the body's own),
  `appearance` (an id: the picked faces asked about in another
  appearance), `design_folder` (for images beside the design), `mesh`
  (the most triangles of the mesh wanted; none without it) and `check`
  (default false; true: the relief is also made at the setting's `detail`,
  as an export with `print_textures` makes it, and refused in the same
  words when it is open, crosses itself or has too many triangles). It
  answers
  `body`, `name`, `on`, `setting`, the numbers of faces `faces`, `picked`,
  `relief`, `left_out` (excluded), `curved` (neither plane nor cylinder),
  `no_image` and `flat`, `kinds` (picked faces of each kind, excluded or
  not), `without_image` and `flat_images`
  (`[{"appearance", "name"}]`, an empty id for a face without one),
  `amounts` (`[{"appearance", "name", "amount"}]`, the images' own depths,
  mm), `triangles` (about how many the export writes) and with `mesh`
  `mesh`: `detail` (the one used, coarser than asked when the mesh would
  be larger), `placements` (twelve numbers each, three rows of a matrix
  with its translation last) and `groups` (`state`: `relief`, `smooth` or
  `not_picked`, `color`, and `positions`, nine numbers a triangle in the
  body's coordinates).

### BUILD: profile assemblies > Commands

| Command | Fields | Result |
|---|---|---|
| `build_place` | `part` (`{"library", "url", "rev", "component", "config", "parameters"}`, or `{"source": "S1", "config", "parameters"}` to reuse a source, or `{"section": {"sketch", "region"}}`, a sketch's closed region as the section, [A sketch's region as a profile's section](#a-sketchs-region-as-a-profiles-section); `part.parameters`, {option: expression}, beside `part.config`: the command's own `parameters` win for a name in both, and the cut length is `length`'s; an option of a closed table in either chooses its row as `config` does, and values no row has together are refused), `at` (below: where it goes; `at.place` `parallel`: [Profiles in parallel](#profiles-in-parallel)), `rotate` (an angle: 0, 90, 180 or 270 deg on a part's side or end, any angle on a plane or a face; a number is radians), `flip` (true: the other end first), `length` (a value, or `{"bind": {"occurrence", "geometry"}, "mode": "face"/"centre"/"through", "add"}`, or to a picked face `{"mode": "to_face", "face": {"occurrence", "geometry"}, "offset"}`, [Length to a face](#length-to-a-face), or `{"match": "target"}` in parallel; left out: the source's default), `mitre` (`{"angle", "cut": "new"/"existing"/"shared"/"none"}`; left out: none on a square corner, `shared` on a corner at another angle at offset 0; every cut keeps the lengths as long points and a shared one makes the outer corners meet; *Mitres* below), `tilt` (on a side: an angle from -80 to 80 deg, positive towards the target's end B; *Tilt* below), `parameters` (other source parameters), `name`, `limits` (a part that slides on another, a carriage on its rail: `{"min", "max"}`, lengths from the target's end A to the part's frame, each left out or null for its default; refused for another part; [Drags and travel limits](#drags-and-travel-limits)), `to` and `lie` (a member by two points, [Members by two points](#members-by-two-points)), `along` (a member along an edge, [Members along an edge](#members-along-an-edge)), `lines` (a member along each sketch line, [Along sketch lines](#along-sketch-lines)), `spacing` (a set of members, with `spacing.fastener` and `spacing.fastener_count`: [Spacing sets](#spacing-sets), [BUILD: choosing and swapping fasteners](#build-choosing-and-swapping-fasteners)), `grade` (a member's own grade, [Lists](#lists)), `connection` and `both_ends` (how it is joined to the profile it meets, [Connections](#connections)) | `component`, `occurrence`, `name`, `features` (everything it added), `joint`, `bound`, `adds`, `warnings`, `part` and `mounts` (its derived part and that part's mount frames), `axis` and for a lying part `lifted` and `note` ([What a placing answers of the part](#what-a-placing-answers-of-the-part)), `place` (`side`, `end`, `frame`, `geometry`, `grounded`, `points`, `edge` or `lines`); a set adds `set`, `count` and `fasteners`, sketch lines `members`, `count` and `frame` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Place <designation>` (a set's `Place <designation> x<count>`, sketch lines' `Place <part> along sketch lines: <n>`) |
| `build_edit` | `part` with `component` or `components` (placed profiles made from another part, [Another part for placed profiles](#another-part-for-placed-profiles)); or `component`, and any of `at.offset`, `at.from` (on a side or a rail: `a`, `b` or `middle`, on a side `gap`; an offset alone is from the part's reference, a `from` alone keeps the part where it is and recomputes its offset; on a plane or a face `at.offset` is off it along its normal as `build_place` takes it, a bound length's ray moving with it, and a `from` is refused), `at.across` (in parallel, [Profiles in parallel](#profiles-in-parallel)), `rotate` (quarter turns on a side or an end, any angle on a plane or a face), `flip` (true or false: which end meets; a slot connector: its legs swapped, [A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)), `slot` (a slot connector's slot, on its own with `flip`), `fasteners` (a connector's, on its own: [A connector's fasteners off and on](#a-connectors-fasteners-off-and-on)), `length` (a value detaches, a `bind` binds, `{"match": "target"}` in parallel), `ends` (`{"a": {"angle", "tilt"}, "b": ...}`; null squares an end; the length stays the long point), `tilt` (a part on a side: its tilt again, its ends recut; 0 squares it), `config`, `parameters` (an option of a closed table chooses its row as `config` does: the part's own values that go with the row it leaves are the new row's), `machining` (`[{"end": "a"/"b", "hole": {"diameter", "depth", "thread"}}]`: the part's own end machining, not a connector's; it replaces the whole list, an empty list takes it away), `shared_mitre` (`a` or `b`, on its own: the shared miter with the end this end meets, *Ends that meet* below), `limits` (a part that slides on another: its travel limits again, as `build_place` takes them, each left out or null for its default; an offset outside the limits is refused), `joint` (`{"end", "condition", "through"}`, on its own: the condition of the joint an end of a profile along a sketch line is in, [Joint conditions](#joint-conditions)), `to`, `at.point` and `lie` (a member by two points, placed anew from them, [Members by two points](#members-by-two-points)), `along` and `lie` (a member along an edge or a sketch line, [Members along an edge](#members-along-an-edge), [Along sketch lines](#along-sketch-lines)), `spacing` (a whole set laid out anew, [Spacing sets](#spacing-sets)), `frame` (a whole timber frame laid out anew, [BUILD: timber frames](#build-timber-frames)), `set`, `part` and `corners` (every member of a frame along sketch lines at once, `corners` every joint of it treated anew; another part for a member along a sketch line or an edge, [A frame along sketch lines](#a-frame-along-sketch-lines)), `connection` (with `set`: how every joint of such a frame is joined, null for none, [Connections](#connections)), `cuts` (`"refit"`: its joinery cut anew, [Joinery](#joinery)), `grade` (text; null clears), `grain` (a panel's: `width`, `height` or null, [Panels in the cut list and wood grain](#panels-in-the-cut-list-and-wood-grain)), `edge_banding` (a panel's, [A panel's grain in the view and edge banding](#a-panels-grain-in-the-view-and-edge-banding)) | `changed` (`offset`, `from`, `rotate`, `flip`, `slot`, `fasteners`, `detached`, `length`, `bound`, `tilt`, `ends`, `config`, `parameters`, `machining`, `limits`, `grain`, `along`, `lie`, `across`, `spacing`, `frame`; a shared miter: `ends`, `length`, `moved`; a joint's condition: `joint`, `along`, `ends`); a set's edit adds `set` and `count`, a frame's answers as `build_frame`, a frame along sketch lines' adds `frame` and, when its `corners` could not make a joint as asked, `warnings` ([A frame along sketch lines](#a-frame-along-sketch-lines)); undo step `Edit <name>`, a shared miter's `Shared miter of <name> and <name>`, a joint's `Joint of <name> and <name>: <condition>`; a part's automatic name follows its new designation in the same step ([A part's automatic name](#a-parts-automatic-name)) |
| `build_connect` | `junction` (an id from `build_junctions`), `part` (as `build_place`'s), `fasteners` (default true), `machining` (default true), `name`; a slot connector's `flip` and `slot` ([A connector's side and slot: Flip and Slot](#a-connectors-side-and-slot-flip-and-slot)); a wood fastener's `count` ([Wood fasteners](#wood-fasteners)); an outer connector's `side` and, for a post base instead of `junction`, `end` ([Brackets, hangers and post bases](#brackets-hangers-and-post-bases)); `joint` instead of `part` ([Joinery](#joinery)); `connection` instead of `part`, `junctions`, `replace` and `disconnect` ([Connections](#connections)) | `component`, `occurrence`, `part`, `mounts`, `adds`, `warnings` (a fastener that cannot be read is left out with a warning); fasteners that still touch each other: `clashes` ([Connector fasteners kept clear](#connector-fasteners-kept-clear)); with `slot` `each` also `members` and `count`; with `joint` `component` null, `features` and `cuts`; undo step `Connect <designation>` (joinery's `Connect <kind>`) |
| `build_panel` | `at` (`{"occurrence", "geometry", "point"}`: a face or a slot frame of one of the frame's profiles, *Panels* below; a member's face for a sheet), `part`, `thickness` (for a part whose thickness is a parameter), `parameters`, `name`, `faces` (a sheet's further faces, [Sheets on a face](#sheets-on-a-face)) | `component`, `occurrence`, `part`, `mounts`, `bound`, `fits` (false, with `reason`, when a fixed-width sheet is too narrow or too wide), `adds` (the clamps of a surface panel); undo step `Place <designation>` |
| `build_remove` | `component`, `set` (true: every member of its spacing set, timber frame or frame along sketch lines, [A frame along sketch lines](#a-frame-along-sketch-lines), with their fasteners) | `removed`: `components` (it and what it `adds`), `features` (its bound lengths, its holes in other parts, and what depends on them), `detached` (the bound lengths of other parts that end on it or start from it, detached first, so those parts keep their lengths) and `freed` (the parts placed on it, not grounded, that stay where they are, freed of it: their joint to it goes, they keep their pose as a part placed without a joint, their bound lengths to it become typed lengths as `detached` says); the joints of what goes, also those of a part joined to it from outside (a shaft through its hole), go, and what they placed stays where it is, with what is joined to it, a move of it on the timeline taken into account; `notices`: one information per freed part in words ("<part> stays where it was, no longer placed on <removed>.", its occurrence its place) and the cut-scope exclusions it dropped; the ends of profiles along sketch lines whose joints met a removed one's line are left square, one information each ([Joint conditions](#joint-conditions)); the cuts `with` it go out of the other members ([Joinery](#joinery)); an inward end cap removed alone gives its member its length back ([End caps](#end-caps)); undo step `Remove <name>`, which brings all back |
| `build_upgrade` | | `upgraded` (the connectors and fasteners placed again) and `count`: the slot connectors and their fasteners that the first placing rule placed (records without `rule: 2`), placed by the current one (*Where a connector goes* below), and the fasteners of the current rule held by a mount frame the wrong way round, set right; undo step `Place connectors by the current rule`, none when nothing changes. Then the fasteners of a connector of the current rule that sit on a face frame its source lists hole frames for go into the holes ([A connector's fasteners in its holes](#a-connectors-fasteners-in-its-holes); undo step `Put connectors' fasteners in their holes`). The application and `mitcad-cli` run it when they open a design; a refusal leaves the design as loaded, with a warning |

### BUILD: timber construction > Sheets on a face

`build_panel` with a sheet (`panel.mount: "face"`) picks a member's face
(a face frame, or a side face with `at.point`) and lays the sheet on it:

- `faces` (optional): more picks (`[{"occurrence", "geometry"}]`). The
  sheet covers the rectangle of the picked faces in the picked face's
  plane (x along the first member, y across); without `faces`, of every
  member face on that plane facing the same way.

## Panel joints

The test on the geometry kernel:
`cli.build_panel_joint` (`tools/cli/tests/build_panel_joint.json`,
opened on `tools/cli/tests/build_panels.mitcad`, a synthetic 48 x 148
board and plywood sheet) places three joists, a sheet on their tops and
a sheet on the middle one's side, and checks the design's total volume
exactly after a dado (the standing sheet 6 mm higher, the lying one's
dado 18.2 x 6.1 x 2000), its undo, and a tongue and groove (the standing
sheet 8 mm higher less the shoulders, the groove 6.4 x 8.2 x 2000); a
rabbet away from the lying sheet's edge is refused. A rabbet that is made:
`core/model-tests/build-timber/src/panel_joint_tests.rs`
(`a_panel_flush_with_the_other_sheets_edge_goes_into_a_rabbet`): a sheet
laid on two joists' tops only (`faces`), so that its edge is flush with
the outer face of a sheet standing on a third joist's side; the standing
sheet grows by the depth and the lying sheet's rabbet runs on open past
its edge.

## Panelize

- `body`, `faces`: planar faces of the body (a face that is not planar
  fails: `a face to panelize is not planar: panels are made of planar
  faces`, the face in its places), each listed once, at least one.

- Names: after the recompute, a panel without a name is named by its
  face's outward normal in the component's axes, `Left` (−X), `Right`
  (+X), `Front` (−Y), `Back` (+Y), `Bottom` (−Z), `Top` (+Z), else `Panel
  <n>` (the face's place in `faces`), unique among the bodies of its
  component (`Left (2)`); the component made for it takes the same name.

## Appearances

| Command | Fields | Result |
|---|---|---|
| `create_appearance` | `id` (letters, digits, `_`, `-`; the next free `custom<n>` when left out), `name` (`Appearance<n>` when left out), `based_on` (a library or document appearance whose parameters it starts from, its texture and images included; the defaults below without it), any [parameters](#appearance-parameters) | `id`; undo step `Create Appearance Red` |
| `edit_appearance` | `id`, `name` and any parameters (`"texture": null` removes the texture) | undo step `Edit Appearance Red` unless nothing changes; the library's are refused (copy one with `based_on`) |
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red`; it also goes from the materials' lists of appearances and the components' choices |
| `set_body_appearance` | `uid`, `appearance` (an id of the library or the document, or null for the default look), or `expression` (a text: an appearance id, else the name of one appearance, `switch(Color; 'Black'; 'paint_black'; 'White'; 'Paint - White'; 'plastic_white')`; [Bindings](core.md#bindings-values-from-expressions)) | `{}`; undo step `Set Appearance of Body1`; an appearance outside the list of the design's material the body is made of joins that list in the same step ([A body's appearance and its material](#a-bodys-appearance-and-its-material)) |

| Query | Fields | Result |
|---|---|---|
| `appearances` | `ids` (optional: only these appearance ids) | the library's appearances in the application's order, then the document's, each: `id`, `name`, the parameters, `library` (true for the built-in ones), `display_color`, `class`, `bodies`, `faces`, `online_texture` (below) |

- **The listing:** `display_color` is sRGB, the colour of the shaded view
  without textures, exports and drawings: the base colour, times the
  texture's `tint` in linear light where it has one. `class` is its own,
  a library appearance's by its id, else `other`. `bodies` holds the uids
  of bodies that use it, also those not at the marker, `faces` the
  `{"body", "face"}` of faces that use it. The texture is listed with its
  embedded images as digests, no image data for any appearance
  ([Texture map sets](#texture-map-sets)). A library look whose texture
  set can be fetched has `online_texture`
  ([Library textures: CC0 texture sets fetched for library looks](linked-designs.md#library-textures),
  `embed_library_texture`).

### Appearances > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `set_face_appearance` | `uid` (body), `faces` (topological names of faces of the body at the marker, `F2:side(c1[c4,c2])`), `appearance` (an id, or null: the faces show the body's again), or `expression` (as `set_body_appearance`'s, for the faces given; [Bindings](core.md#bindings-values-from-expressions)); `filament_material` (with `appearance`: the material the faces print in, or null for the body's again; [Filament materials of single faces](#filament-materials-of-single-faces)) | undo step `Set Appearance of Face of Body1` / `Set Appearance of 2 Faces of Body1` / `Clear Appearance of Face of Body1` unless nothing changes; faces that are not there, names that are no face names and a name an appearance was assigned by that finds several faces now are refused |
| `clear_face_appearances` | `uid` | undo step `Clear Face Appearances of Body1` unless the body has none |

- A renamed face is changed and cleared by either name, the one its
  appearance was assigned by (`face`) or the one it has now (`faces`): the
  one entry it shows changes or goes, with its filament material and its
  expression. Where the name assigned finds several faces (a sketch edit
  that cuts the side face in two), `set_face_appearance` refuses that name;
  one of the faces by the name it has now changes alone, and the others keep
  the appearance, listed by the names they have now.

- The wall of a hole that an ordinary feature cut into a sheet has two names
  ([Names after a sketch
  change](core.md#names-after-a-sketch-change)). Its
  appearance is kept by the cut's own, `F5:side(c1)`, whichever name
  `set_face_appearance` is given, so `face` can differ from the name given;
  `faces` has the name the wall has at the marker. The appearance stays when
  a Sheet Cut comes, is suppressed or is deleted, and either name changes or
  clears it. The filament material, the print appearance, the print bed
  face, support regions and an appearance that follows the cut's faces
  (`set_feature_appearance`) find the wall the same way.

## Simulation: glyphs, probes, sections and mesh sizes

- **Local mesh sizes on whole bodies:** a local size of the mesh settings
  takes `bodies` (uids, each one of the study's bodies; `<study>: body …
  has a local mesh size but is not in the study`) beside or instead of
  `faces`, `edges` and `vertices`: `{"bodies": ["F1.b0"], "size": 2}`.
  The body is meshed with that size as its element size in place of the
  study's `max_size`, finer or coarser (the smallest when several name it;
  its smallest element no larger than that); the local sizes on faces,
  edges and vertices still apply (`MeshSettings::for_body`). The report
  lists it as `Local size on 1 body`.

- **`simulation_mesh_body`** `{"query": "simulation_mesh_body", "body":
  "Body1", "mesh": {"max_size": 5}, "reference": {…}}`: one body (by uid or
  name; the design's only body when left out, else refused: `name the body
  to mesh: the design has 2 bodies`) meshed by the analysis mesher in its
  own coordinates with the given sizes (the defaults when left out), for
  its checks alone: `body`, `nodes`, `elements`, `size`, `volume`,
  `body_volume`, `volume_difference`, `node_distance`, `faces` (the body's
  face count), `missing_faces`, `straightened`, `unsnapped` and `quality`
  (`min_dihedral`, `max_dihedral`, `min_radius_ratio`,
  `mean_radius_ratio`, `min_scaled_jacobian`, `min_jacobian_ratio`,
  `slivers`, `radius_ratios` in ten bins). With `reference` (the stored statistics of a reference mesh of the same
  body at the same size, as `tools/mesher-reference/netgen-reference.py`
  writes them) it also answers `reference`: `tool` and `failures`, each
  place this mesh is worse in words (empty: no worse): a face count other
  than the reference's, a face lost where the reference meshed every face,
  a lower worst radius ratio or smallest dihedral angle, a higher largest
  dihedral angle, a lower mean radius ratio, a larger share of elements
  under a radius ratio of 0.3, a volume farther from the body's
  (`core/model/src/simulation/reference.rs`). Nothing changes.

## Simulation studies

- **Supports** (`name`, `faces`/`edges`/`vertices`, `type`): `fixed`;
  `displacement` with `x`, `y`, `z` (any of them, mm) along `axes` (three
  orthonormal right-handed directions; the global ones when left out);
  `frictionless` (faces only: their normal held both ways, symmetry
  planes);
  `pin` (faces only: `axis` `{origin, direction}`, `radial` and
  `tangential` held by default, `axial` free by default; held radially it
  holds the whole hole and also pulls, so the stresses beside the hole need
  a pin's body with a `separating` contact, or a `bearing` load).

## Simulation: the mesher's diagnosis

`simulation_mesh_body` with `diagnose` (`{"seconds": 120}`) answers the
mesher's diagnosis of the body instead of its checks, for a body whose mesh
has far more elements than a reference mesher's at the same largest size,
or takes long (`core/tetmesh/src/diagnosis.rs`,
`tools/mesher-reference/diagnose.py`):

- `size_field`, read without meshing, with the mesh's own settings:
  `largest`, `floor` (the smallest element; less is asked only on holes and
  inside roundings it is too large for), `grading`,
  `arc_degrees`, `elements_across_walls`; the `surface` (`points`,
  `triangles`, `faces`, `free_form_faces`, and its `sizing` to the field
  before the volume: `given_points`, `given_triangles`, `points`,
  `triangles`, `splits`, `flips`, `rounds`, `passes`, and `stopped`, why
  edges were left longer than the size, or null, `given_needles` and
  `needles`, the triangles with an angle below 5° before and after, and
  the remeshing's `collapses` of short edges and `moves` of points along
  the exact surfaces, and `unrelaxed`, true when the remeshed surface
  crossed itself and the body was sized by splits and flips only, and
  `lifted`, the points on free-form faces put onto their finer reference
  triangulation, and `snapped`, the points put onto their faces' exact
  surfaces and curves after the remeshing) and its
  `constrained` Delaunay tetrahedralisation (`points`, `tets`, `volume`,
  and `refused`: null, or why the sized surface's was refused, `reason`, and
  the face nearest where it stopped, `face`, `name`, `kind`, `radius`, its
  sized `triangles` and `needles`; then the counts, the volume and the
  element counts are those of the kernel's surface before the sizing); the element counts
  (`elements`, `at_least` when counting stopped at 100 million, at 10
  million for a face) of the
  `uniform` field (the largest size everywhere), the whole `field` and each
  of its `sources` alone (`source`: the curvature of the exact surfaces,
  the curvature estimated from the free-form faces' triangles, thin walls,
  local sizes, the body's short edges, thin walls' concave faces; its `samples` below the largest size and its `smallest`);
  and the `driving_faces`, the eight adding the most elements: `face` (its
  index), `name`, `kind`, `radius`, `area`, `samples`, the `smallest` size
  asked and its `source`, and the elements its samples alone `adds`. An
  element count is the volume integral of 6√2 / h³, regular tetrahedra of
  the field's size h. `expected` is about how many elements the mesh will
  have: 0.84 of the whole field's, and what the triangles of the sized surface
  bring over that.

- `run` (left out with `"seconds": 0`): the body meshed as a study meshes
  it, stopped after `seconds` of meshing (none: no limit; the Diagnosis
  stage's own time is not counted, so a body stops where a study's mesh
  of it would): `outcome` ("meshed",
  "stopped at the time limit", or why the mesher refused, in words),
  `refused` (the volume mesher's own words when it refused the
  tetrahedralisation or the quality mesh, naming the count, facet or
  segment a limit was reached at; null otherwise),
  `meshed`, `seconds`, `limit`, the `phases` (each `stage` and its
  `seconds`: Surface, Surface sized to the field, Constrained Delaunay,
  Size field and coarsening, Refinement round 1 to 3, Improvement pass 1
  to 10, Snapping to the geometry, Diagnosis, Elements), the surface's
  `sizing` (as above), `sizing_seconds` (the stage Surface sized to the
  field by its parts: `field`, the size fields read from the surfaces;
  `split`, the splits and flips; `relax`, the remeshing rounds; `check`,
  the volume mesher's check of each sized surface), `constrained_points` and
  `constrained_tets`, and when it meshed, `mesh`: `collapsed`, the
  refinement `rounds` (`interior`, `boundary`, `skipped`, `stopped`),
  `odt_moves`, `improvement_passes`, `improvement_inserted`, `notes`,
  `elements`, the elements by their mean edge over the field's size at
  their centroid (`size_ratios` and, for those on the boundary,
  `boundary_size_ratios`, in the bins of `size_ratio_bins`: under 0.25,
  0.5, 0.75, 1, 1.5 and the rest), the `fine_faces` with the most
  boundary triangles under half the field's size (`face`, `name`,
  `triangles`, `below_half`, `smallest` ratio), and the
  `worst_elements`, the five with the lowest radius ratio, the worst
  first: `radius_ratio`, `quality` (the volume mesher's own measure, see
  `quality` below), `min_dihedral` and `max_dihedral` (degrees),
  `edge_ratio` (the shortest edge over the longest: near 0 for a needle or
  a wedge, not for a flat sliver), `size_ratio` (the mean edge over the
  field's size, or null), `boundary_faces` and `boundary_corners` (how many
  of its faces and corners are on the boundary) and the body's `faces` its
  corners lie on (`face`, `name`, `kind`). Also in `run`:
  `steiner`, the points the constrained Delaunay tetrahedralisation added
  on the sized surface's edges to make them edges of its tetrahedra
  (`total`, on edges `inside` one face and `between` two, and the eight
  `faces` with the most: `face`, `name`, `kind`, `radius`, `inside`,
  `border`), or null when it was not made; and `quality`, the elements'
  worst quality stage by stage in the volume mesher's own measure (the
  smallest sine of an element's dihedral angles, or its weighted scaled
  Jacobian when lower; 1 at best, 0 flat): `constrained` and
  `constrained_radius_ratio` (the tetrahedralisation the refinement starts
  from), `improvement` (after each improvement pass) and `meshed` and
  `meshed_radius_ratio` (the mesh made, its corners on the exact geometry;
  null when it was not made).

With `"surface": true` in `diagnose` the answer also has the body's
`surface` as the volume mesher takes it, to mesh it again
without the model (`core/tetmesh/examples/mesh_surface.rs`):
`triangulation` (`points`, `triangles`, `faces`), the faces' `surfaces`
(`{"plane": {point, normal}}`, `cylinder` with `origin`, `axis`,
`radius`, `cone` with also `half_angle`, `sphere` with `center`, `radius`,
`torus` with `center`, `axis`, `major`, `minor`, or `"other"`), the finer
`reference` triangulation or null, the body's `volume` and the mesh's
`sizes` (`max_size`, `min_size`, `curvature`, `growth`).

## Simulation: heat loads on whole bodies

A `convection` or `radiation` thermal condition also takes `bodies`:
whole bodies by uid, each one of the study's bodies. A body stands for
all its outer faces, in every placement the study has it in. The
condition keeps the body, not a list of faces, so it follows the body's
faces when the model changes. Where a bonded contact that is not
suppressed covers a face, on either side, the condition does not act:
only the area outside the contacts loses or takes heat, whether the faces
are named or a body's. A body whose only convection or radiation is inside
a joint has no temperature determined by it. `faces` and `bodies` can be
given together,
and a face both names counts once. One of the two must name something:
"Heat: Air: it names no face or body". A `heat_flux` still takes faces
only, and a `temperature` faces, edges or vertices; neither names bodies
("only a heat generation, a convection or a radiation names bodies").

## Simulation: supports, point masses and liquids

- **`area`** of a `force` or a `pressure`: `sketch` (its uid), `regions`
  (its profiles' region keys) and `occurrence` when the sketch's component
  is placed more than once. The load acts inside the profiles only,
  integrated over the part of each surface triangle inside them, so the
  force keeps its size and its moment on any mesh. `faces` may be left out:
  the faces the area lies on, within `contact_tolerance`, are found. The
  mesh is finer on the area unless the study gives those faces a local size.
  The area follows its sketch, and a changed sketch makes the results out of
  date. An area that lies on none of the faces is refused. In place of
  `sketch` and `regions` an area may have an `outline`, which a load keeps
  when its sketch goes with its component's features ([below](#simulation-studies-in-copies-and-moves)):
  `origin`, `x_axis` and `y_axis` of its plane and `loops`, the closed
  boundaries (holes among them), each its curves in order as a sketch
  profile's segments (`{"type": "circle", "center": [40, 30], "radius": 8}`),
  in the coordinates of the component `occurrence` places, or the design's.
  It follows that occurrence and no sketch.

## Simulation: cooling

**Results.** `simulation_results` has `analysis` `cooling` and `cooling`:

- `faces`: `body`, `face` (null when the design changed since), `area` (mm²),
  `mean` (°C), `to_air`, `radiated` (W), `coefficient` and
  `coefficient_with_radiation` (W/(m²·K), over the surrounding air; null where the
  face takes heat from air it is warmer than);

**In a thermal study.** `use_simulation_cooling` `{name, thermal, radiation}`
gives the thermal study `thermal` a convection for each face with a coefficient,
named `Cooling1 air 1` and on, with the surrounding air's temperature. What the
face radiates is counted in it unless `radiation` is false: the thermal study
then needs a radiation of its own. A second use replaces the first's; other
conditions stay. One undo step. It answers `study`, `conditions`, `replaced`,
`faces` and `left_out` (faces as warm as the air, warmed by it, or of a body the
thermal study does not have), and is refused while the results are out of date.
A face of a body in several places gets the mean by area.
