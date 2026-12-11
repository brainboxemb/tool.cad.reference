{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "faces",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/faces.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/faces.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `faces` | `body`; `geometry`, filters `surface`, `min_area`, `max_area`, `normal`, `normal_tolerance`, and `offset`, `limit` ([Faces and edges with geometry](#faces-and-edges-with-geometry)) | per face: `names`, `surface` (`plane`, `cylinder`, …), `area`; with `"geometry": true` also its surface's geometry and `bbox`; with a filter, `offset` or `limit` an object: `total`, `offset`, `faces` (each also with `index`) |

### Feature definitions > thread

- `faces`: cylindrical faces, all internal (hole walls) or all external.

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

- `full_round` (mitcad#2279): `{"edges": ["E{…}", "E{…}"], "size":
  {"type": "full_round"}}`, no values and no slots. The set's edges are
  the two edges (or tangent chains) of one face, the middle face: the
  face every picked edge borders; each chain's other face is a side
  face. On every rebuild the geometry kernel works out the radius of the
  circle that touches both side faces and the middle face in the section
  across the edges (inside the material at convex edges, outside it at
  concave ones; with a side face at an angle it is not half the face's
  width) and rounds both chains with it as a constant set: the two
  roundings meet on the middle face, which is gone; its names go onto
  the rounding's faces, so that what referred to it finds the rounding.
  An edit upstream (a chamfer's size, a cut's angle) changes the radius
  with it. The radius is found at stations along every edge of both
  chains that borders the middle face (each face's tangent plane taken
  again where the circle touches it, at once for planes), and must be the
  same at all of them within 0.000001 mm; the circle must touch the
  middle face inside it at the middle of each edge. Refused in words, the edges and
  faces its places: a face in `faces` or `all_edges` (`a full round takes
  the two edges of the face it rounds away, not the face: pick the face's
  two edges`), one edge alone, curvature continuity, edges that share no
  face (`the edges of a full round share no face: …`) or lie between the
  same two faces, edges that meet at a corner of the face or lie on more
  than two sides of it, edges not both convex or both concave, no such
  circle touching the middle face between its edges (`no circle that
  touches both side faces touches the face between its edges: the face
  cannot be rounded away`), and a radius that would change along the
  edges (`the radius of a full round would change along the edges (from
  … mm to … mm): the face between them narrows, or the faces beside it
  taper or twist`). A full round whose radius varies is not built. Tests:
  `geometry.fillet_full_round` (a block's top between a vertical side
  and a bevel, the bevel's size changed, the refusals),
  `features::f2_tests::fillet_full_round_reads_writes_and_rebuilds` (the
  mock kernel), `cli.fillet_exact_reported` (GitHub #557's design, its
  rounding as a Full Round) and the UI tests `ui-fillet-full-round`.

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

### Feature definitions > Face features: shell, draft, offset_face, delete_face, replace_face, split_body, split_face

These work on named faces of one body (`body`, `faces`). The plane, face,
body or sketch curves a feature works against (`plane`, `target`, `tool`)
is a [reference](#references-to-geometry): a plane (`"yz"`, `"F5"`, a
fixed plane), a face `{"body": "F2.b0", "face": "F2:end(…)"}`, a body
`{"body": "F4.b0"}` or sketch curves `{"sketch": "F6", "curves": ["c1",
"c3"]}`. Two fields go with it: `offset` (optional, a slot) moves a plane,
not a face, along its normal; `direction` (split body and split face,
optional) is the direction sketch curves are swept along, the sketch
normal by default.

Shell: the `faces` are removed (none: a closed void); the wall runs
`inside` into and `outside` out of the surface (at least one, not
negative). `tangent_chain` (default true) also removes faces tangent to a
removed one; `rounded` rounds the outer corners. Where the chain reaches
every face of the body, the shell is refused in words that say so and ask
to turn Tangent Chain off; where it removes more than half of the body's
faces and the shell then fails, the error says that the chain took most
of the faces (the faces left painted, the counts and the shell's own
failure in the detail; mitcad#3070). The outside of the wall
keeps the face names; the inside is `<shell>:offset(<face>)` and the end
of the wall where a removed face was `<shell>:offset_cap(<face>)`. A face
whose surface is only C0 continuous (a B-spline with a crease in its
parametrisation, as imported bodies have them) is split at the creases
first, so its wall comes in pieces (`#k`) under the face's name. A face
that vanishes at the wall's thickness (a strip narrower, or a convex
rounding tighter, than the wall) has no inside face: the insides of the
faces beside it meet (mitcad#172, the OCCT port's patch 0100). A wall
the kernel cannot close (an open face ending smoothly in a kept one,
without the tangent chain), which before came back as the body itself,
makes the shell fail. A crease split into several edges, by notches cut
through a wall along it or by a face's seam (the foot of a revolved cone
whose notches are cut up from the face it stands on), gets the inside of
its wall Sharp as well as Rounded (mitcad#2383, the OCCT port's patch
2383); before, Sharp failed with `the offset faces do not close up` at any
thickness. So does a flat face tangent to a cylinder along the line of the
cylinder's seam (an arm whose sides are tangent to a disk, the disk's seam
on one of them; mitcad#2415, the OCCT port's patch 2415), and the closed
offset of a body whose wall's offset along an edge comes in several pieces
(a loft cut to a slot with a round end), which failed at any thickness.
So, Sharp, does a body whose edges turn from concave to convex along
their length (a loft from a circle to a smaller one off its axis meeting a
cylinder on each end; GitHub #641's three-way pipe, the loft mirrored and
joined), whose edges fade to tangency at both ends (the crease between the
loft and its mirror image), or whose rounding vanishes to a point where a
further face meets it only there (that pipe's crotch rounded; mitcad#2418,
the OCCT port's patch 2418): before, Sharp failed with `the offset faces do
not close up`, and without the rounding the cavity came out empty, the
body left solid with a note that the wall did not fit under five faces.
A rounding narrower than the wall beside a removed face (a box with its
top edges rounded, shelled with its top open by a wall thicker than the
rounding) no longer makes Sharp fail (mitcad#2433, the OCCT port's patch
2433), nor Rounded (mitcad#2463, the OCCT port's patch 2463). A removed
face that every face round it meets tangentially, with the wall no
thicker than their rounding (the same box shelled 1 mm; GitHub #645's
loft with its rounded top open, 1 and 2 mm), opens Sharp and Rounded: the
wall ends in strips along the normal from the removed face's edges to
their offsets, named `<shell>:offset_cap(<face>)` (mitcad#2462, the OCCT
port's patch 2462). A wall exactly as thick as a circular rounding there
(its inside a rim of no width) the geometry kernel's thick solid cannot
build; its failure says so, with the rounding and the removed face as its
places ("the wall is exactly as thick as a rounding beside the removed
face …"; mitcad#2494). The shell then builds the body less a cavity, the roundings
left solid, with a note; where that cavity cannot be built either, the
worded failure is the shell's error.

#### Feature definitions > Face features: shell, draft, offset_face, delete_face, replace_face, split_body, split_face > Shell: faces with their own thickness

`face_thicknesses` (optional) gives faces of the body a wall of their own
thickness: each entry's `faces` get its `inside` and `outside` (slots,
`face_thicknesses[i].own_inside` and `.own_outside`, named "<shell> own_inside" and so on, greater than zero) in place of
the shell's; a side an entry leaves out keeps the shell's. An entry gives at
least one side, and only the sides the shell's wall has (`inside` only for
a shell with `inside`, and so on). A face is listed once over all entries,
and a removed face cannot have its own thickness. The faces are references
like `faces`: one a sketch change renamed is found again with a warning
(Auto Fix writes the new name), one that is gone fails the shell with the
usual explanation. Works with a closed void (no `faces`), Inside, Outside
and Both, Sharp and Rounded, with and without `tangent_chain`. The names
are the shell's (the inside of a face's wall is `<shell>:offset(<face>)`).

### Feature definitions > Patterns

- `objects`: `bodies` (each copy a new body), `features` (their tool
  bodies combined with the bodies again by the feature's operation; only
  features that leave a tool, see [Adding to the API](commands-2.md#adding-to-the-api),
  and fillets and chamfers, below)
  or `faces` of one body (with planar caps where they meet the body they
  bound a boss, joined, or a pocket, cut). A pattern or mirror of
  features among the `features` (a pattern of patterns) stands for its
  originals at each of its elements (the original's too, not the
  suppressed ones): the copies go to every product of the inner and the
  outer elements, the inner one applied first. A feature that the
  `features` reach at the same place more than once (a mirror of a
  feature and of a mirror or pattern whose original it is) is copied once
  there. A pattern or mirror of bodies among the `features` (mitcad#547)
  stands for its bodies as they were before it, at each of its elements:
  the copies of those bodies go to every product of the elements, new
  bodies `<pattern>.b<k>` (k counting them in order) or, with `combine`,
  joined to the body (as the patterns before left it) where they touch —
  FreeCAD's MultiTransform of the whole body, each copy of the body
  scaled and skipped on its own. Such patterns cannot be mixed with
  features. Patterns of faces cannot be patterned again.

#### Feature definitions > Patterns > Fillets and chamfers among the features

A `fillet` or `chamfer` may be among the `features` of a pattern or mirror,
usually with the features whose edges it rounds (mitcad#105):

- An edge whose copy no body has by that name (none of its faces copied,
  as for a fillet patterned alone over holes an earlier pattern made, or
  its other face is another face at the copy's place) is found by its
  place: the edge whose middle (within 1e-4 mm), direction and length are
  those of the original edge, on the body before the fillet, moved by the
  element's transform. An edge found neither way (a copy that reaches no
  body) is left out with the warning `<fillet> is not repeated where the
  copies lack its edges (elements …)`; faces (`faces` sets) are found by
  name only.

- A two-distance or distance-angle chamfer or an asymmetric fillet without
  a reference face measures its first distance on the first face of each
  edge's name; where the copy's name puts the other face first, the copy
  takes it with `flip` swapped, so that the distances stay on the faces the
  original measured them on (also with a mirror). Sets by `faces`, and
  edges found by their place, keep the sorted order of the copies' names.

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

### Commands > Appearances

| Command | Fields | Result |
|---|---|---|
| `create_appearance` | `id` (letters, digits, `_`, `-`; the next free `custom<n>` when left out), `name` (`Appearance<n>` when left out), `based_on` (a library or document appearance whose parameters it starts from; the defaults above without it), any parameters | `id`; undo step `Create Appearance Red` |
| `edit_appearance` | `id`, `name` and any parameters (`"texture": null` removes the texture) | undo step `Edit Appearance Red` unless nothing changes; the library's are refused (copy one with `based_on`) |
| `delete_appearance` | `id` | `bodies`: those that used it, which get the default look, and `faces` (`{"body", "face"}`) that used it, which get their body's, in the same undo step `Delete Appearance Red` |

- The `appearances` query lists the library's appearances in the
  application's order, then the document's: `id`, `name`, the
  parameters, `library` (true for the built-in ones), `display_color`
  (sRGB: the colour of the shaded view and exports; the base colour,
  times the texture's `tint` in linear light where it has one,
  mitcad#3712),
  `class` (its own, a library appearance's by its id, else `other`;
  mitcad#1102),
  `bodies` (the uids of bodies that use it, also those not at the marker)
  and `faces` (`{"body", "face"}` of faces that use it).

### Commands > Appearances of faces

| Command | Fields | Result |
|---|---|---|
| `set_face_appearance` | `uid` (body), `faces` (topological names of faces of the body at the marker, `F2:side(c1[c4,c2])`), `appearance` (an id, or null: the faces show the body's again), or `expression` ([Bindings](commands-2.md#bindings-values-from-expressions)) | undo step `Set Appearance of Face of Body1` / `Set Appearance of 2 Faces of Body1` / `Clear Appearance of Face of Body1` unless nothing changes; faces that are not there and names that are no face names are refused |
| `clear_face_appearances` | `uid` | undo step `Clear Face Appearances of Body1` unless the body has none |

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

#### Import and export > .f3d import with the timeline > Appearances and materials of the file

The report's `appearances`: `bodies`, `bodies_set` (the stored design's
solids, and those whose replayed body got the file's appearance),
`faces`, `faces_set`, `materials`, `materials_set`, `overrides`,
`overrides_set`, `not_in_design` (body records of bodies the stored
design does not hold: a snapshot blob's copies of bodies the history
holds, bodies taken by later operations), `hidden` and `hidden_set` (the
file's bodies whose light bulb is off, and those hidden, mitcad#1175;
left out when none),
`appearances` (each made: `id`, `name`, `asset`, `schema`, `preset`,
`base_color`, `notes` on what MitCad's parameters do not hold —
translucency, emission, bump maps — and `texture`: the image the colour
comes from with its `size` and `offset` in mm and `rotation`, which the
file does not hold, and `maps`: the images of its other maps by
MitCad's map name, `roughness`, `normal`, `bump`, `cutout`, mitcad#313,
which it does not hold either, so no texture set is made from them), `physical_materials` (`asset`, `preset`, `name`,
`category`, `classification`, `density` kg/m³, `mitcad`, `bodies`) and
`gaps` (what did not come in, and why). The readable report gives a line
`appearances: bodies x/y, faces x/y, …`. Left out when the file has none.

#### Import and export > .f3d import with the timeline > Deviating results kept at import

An item whose decoded definition builds a result that is not the file's
(its result does not measure as its history state, or the volume it adds
or removes or its new faces are off the file's, `core/import/docs/f3d-history.md`,
*Matching rules*) takes the file's bodies as before; its report entry
has `deviation`, how far off the result was there:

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

### Import and export > .ipt import

The command's result: `file`, `design` (the part number), `bodies` (the
number imported) and `report`: `format` (`ipt`), `part_number`,
`material`, `mitcad_material` (the material set, or null), `release` (the
release that saved the file, as it says), `units` (the document's new
length unit, or null) and `unit_code`; `records` (each B-rep record:
`source`, `asm_version`, `bodies`, `history_states` (the states of the
ASM history the record carries), `truncated`); `imported`
(each body: `source` `<segment>#<record>/<body>`, `solid`, `valid`
(OCCT's checker), `volume`, `raw_volume` (before the solids were
oriented), `area`, `faces`, `issues`, `messages` (the builder's, with what
the checker finds wrong), `feature` (its uid), `feature_name` (its name,
the one the import report dialog shows, mitcad#1741),
`bodies` with `uid`, `name`, `kind`); `skipped` (bodies not built:
`source`, `error`); `geometry` (the import of the stored bodies only:
`bodies`, or why there are none: `none` in the file, or listed bodies
`not found`, mitcad#1913);
`warnings`; `seconds` {`read`, `build`}; and with
`reference`, `reference`: `file`, `step_solids`, `solids` (pairs:
`step_body`, `step_volume`, `step_area`, `body`, `name`, `volume`,
`area`, `volume_difference`, `area_difference`), `unmatched_step`,
`unmatched_bodies`, `max_difference`, `max_relative`, `valid`, with
`deviation` `max_deviation`, and `pass` (every STEP solid and every
imported solid matched, all within `max_relative`, every imported solid
valid).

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

### Import and export > Faces coloured on their own in 3MF files

- The kernel meshes the body with each triangle's face
  (`Kernel::triangle_mesh_faces`, the index in the kernel's face order;
  `geometry/io` `indexed_mesh`'s `faces`); a longest edge
  (`refinement`'s `max_edge`) splits a triangle into pieces of its face.
  Bodies without faces of their own colour are meshed as before.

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
signed and anything else is not. A cloud larger than `max_samples` is
sampled every n-th point. Run inside a model job, the query reports its
progress between the kernel's calls (4096 points each) and stops when the
job is cancelled. It changes nothing in the design.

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

With `faces` (mitcad#2265) only those faces are measured from, as the
query does, and the analysis keeps them: `"faces": ["F2:end(r{c1})"]`. A point's
sign still comes from the whole body (inside or outside its material); a
face name the body no longer has makes the measuring fail in words.

### Point cloud tools > Align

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

## Continuity analysis

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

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
| `min_radius_analysis` | `bodies`, `faces` as above (every body at the marker when both are empty or left out), `limit` (mm; none when left out), `deviation` (mm, the marked faces' mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `smallest` (mm, the smallest radius of all, null when no face bends), `at` (where it is, design coordinates), `body`, `body_name`, `face` (its face's name), `limit`, `under_count` and `under_area` (the faces under the limit, their exact area in mm²), `bodies`: [{`body`, `name`, `faces` (how many were analysed), `smallest`, `at`, `face`, `under_count`, `under_faces` (their names), `under_area`, `triangles`: the marked faces' triangles [[x, y, z, x, y, z, x, y, z], …]}] |

## Surface quality analyses

Zebra, Curvature Map, Isocurve Analysis and Environment Map (mitcad#2517):
how smoothly faces join and how their surfaces bend. They are analyses
only: no body, feature or export changes. Each is kept in the document as
an [analysis](#analyses) and works on `bodies` (all their faces) and on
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

## Drafts about fixed edges, holes that end on their object

A draft takes `fixed_edges`, one straight edge per drafted face in the
order of `faces`, each an edge of its face:

```json
{"type": "draft", "body": "F2.b0", "faces": ["F2:side(…)", "F2:side(…)"],
 "plane": "xy", "angle": 0.0524,
 "fixed_edges": ["E{F2:side(…)|F2:end(…)}", "E{F5:end(…)|F2:side(…)}"]}
```

## Patterns of faces whose openings lie on a curved face

A pattern or mirror of faces (`objects` of type `faces`) makes a solid of
the faces (`Kernel::face_tool`) and closes each opening, where the faces
meet the rest of the body, with a cap. An opening that lies in a plane is
capped with that plane, as before. One that does not (the walls and floor
of a slot cut into a round bar, whose opening runs along the bar's
cylinder) is now capped with the body's own surface beside it: the part
of the face it was cut into that the opening bounds, on that face's
surface and with that face's own curves of the opening's edges, so the
tool is the slot's empty space exactly and its copies about the bar's
axis cut the same slot again. Before, such a pattern failed with "the
openings of the faces must lie in planes".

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

## Separate pieces of a body, Split Body's Separate Pieces: keep_pieces

`keep_pieces` keeps some of the pieces a body already holds apart, without
a splitting tool (`features/keep_pieces.rs`; GitHub mitcad/Mitcad#907): an
imported STEP part whose unnamed reference sheet came in with its solid as
one body, a body of several solids. Each entry of `faces` is a face of the
body, and keeps the whole piece that face is on:

```json
{"type": "keep_pieces", "body": "F1.b0", "faces": ["F1:import(2)", "F1:import(9)"]}
```

- **Pieces** are the kernel's `connected_pieces` (`Kernel`,
  `geometry/include/mitcad/geometry/connected_pieces.hpp`): each solid
  (also each solid of a compound solid), and each group of shells and
  faces outside solids that are joined through shared edges (a sheet),
  in a geometric order. Edges, wires and vertices outside faces are no
  piece and are not kept.

- **Result.** The body keeps its id, name, appearance and face
  appearances; its shape from this feature on is the kept pieces where
  they were (one piece as it is, several in one compound, all of them the
  body unchanged), their faces with their names, so later references to
  them still resolve and those to the pieces taken away do not. The
  import before it keeps all its geometry. One command, one undo step.

- **Picks found again.** Each face is found again at every evaluation
  (renamed faces by the usual rules). A pick whose face is gone warns
  `a piece to keep is no longer found (pick 2: a face no longer exists
  after Combine1): the other pieces are kept; pick that piece again` and
  the others are kept; when no pick is found the feature fails: `none of
  the pieces to keep is found any more (pick 1: …): pick the pieces to
  keep again`. A body of one piece is kept as it is with the warning
  `the body is a single piece: there is nothing to take away`.

- **Refused:** no `faces` (`no pieces to keep selected`), a face listed
  twice, a body that does not exist; a mesh body as every surface
  operation refuses it.

- **Preview.** A preview lists every piece as `piece_choices`, as a
  split's ("Keeping only some pieces"), each also with `face` (the
  piece's first named face, which the panel's dot adds to `faces`) and
  `picks` (the indices of the entries of `faces` on it; left out when
  none): `[{"body": "F1.b0", "point": [x, y, z], "keep": {"point":
  [x, y, z]}, "kept": true, "face": "F1:import(0)", "picks": [0]}]`.
  `point` lies inside a solid piece, at the centre of a sheet. The Split
  Body panel writes this feature for its Type **Separate Pieces**
  (app/COMMANDS.md, "Split Body's Separate Pieces") and edits it.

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

- **`faces`**: copied in place as before, `<F>:inst<j+1>(<F>:offset(<face>))`.

## Export Drawing Pack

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
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces (mitcad#3531), each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

`mitcad-cli pack <plan.json> [--json]` reads a plan: `project`, `folder`,
`prefix`, `stamp`, `schema`, `refinement`, `taken` (the resolution of
every taken name; left out, taken names are listed and nothing is
written) and `designs` (each `path`, `version`, `picks`: `{"row":
"design" | <component uid> | <body uid>, "items": ["step", "3mf",
"drawings", "faces", "flat_patterns"]}`, and `faces`: `{"body", "face",
"occurrence"}`). It prints a line per file (`Written`, `Failed` with the
reason, `Skipped`) and per kind asked of a row that does not offer it
(`Unavailable` with its note); exit status 1 when a design cannot be read
or a file fails.

## Panel joints' volumes on the geometry kernel

Step 2's test of `build_panel_joint` (section *Panel joints*):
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

## Shell whose wall follows a modelled thread

`shell` of a body whose last change is a modelled thread
([mitcad#3703 above](#shell-of-a-body-whose-last-changes-are-modelled-threads-mitcad3703))
whose wall under the threaded face (its own `inside` where it has one) is
no thicker than the thread is deep no longer refuses where the wall can
follow the thread: the inside of the wall is the offset of the threaded
body by the wall, its corners sharp, as the shell of a body without a
thread is. This is done when the shell makes a closed void (`faces`
empty), is not `rounded`, its wall runs only inside, and the body's last
threads are one modelled straight `thread` on one external face of this
body without end chamfers (`chamfer`), a fade or an undercut. Otherwise
(a tapped hole, an opening, a rounded shell, several threads or threaded
faces) the wall is refused in the words of mitcad#3703.

## Symmetry Check

A symmetry check is kept in the document as an [analysis](#analyses) with
`"type": "symmetry"` (default name `Symmetry1`, `Symmetry2`, …):

| Field | Value |
|---|---|
| `bodies` | solid body uids, at least one, each once; kept as given, so bodies made or shown later are not added |
| `mode` | how the infinite plane of symmetry is given (default `reference`): `reference`, one origin plane, construction plane or planar face (its own plane) or fixed plane; `faces`, two planar faces parallel within the model's angular precision (whatever the tolerance), their unit normals turned the same way and added, the plane through the middle of the faces' area centroids (exactly parallel faces: their mid-plane; coplanar faces: their common plane); `points`, two points (vertices, construction points, sketch points, fixed points), the plane through their middle square to the line joining them |
| `references` | the mode's [references](#references-to-geometry): one, or two (both kept); they may lie outside the checked bodies and follow the model by their topological names |
| `occurrences` | each reference's occurrence, a path from the root (`"O1/O3"`) or `null`, as a section's `occurrence`; left out when none has one. Assembly moves rewrite them as a section's |
| `tolerance` | mm, at least 0.0001 and finite (default 0.01) |

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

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

### Component libraries > Materials of inserted components

A component inserted with `insert_component`, from a library (`library`)
or a file (`path`), linked or as a copy, has the materials and
appearances its source design gives its bodies, so that its masses,
parts list and looks are those of the source:

- **Painted faces** (mitcad#2926): a face with an appearance of its own
  in the source design (`set_face_appearance`) shows it in the linked
  body too, when the link is made and when it is read again, also in a
  design linked with its components (mitcad#2209, mitcad#2429). The
  source's face names are found on the body's shape there; each face
  found is the linked face `<feature>:import(<n>)` at the same place
  among the body's faces (`n`: the body's first face plus that place).
  The appearance comes as a body's does, and the base body's entry
  records it (`face_appearances`: appearance ids by `n`, written as text,
  `{"2": "blue"}`). When the link
  is read again, a face whose appearance is still the one its source
  gave (or that has none where the source gave none) takes the new one,
  or loses it when the source's face shows its body's look again; a
  face painted on the linked body by hand (`set_face_appearance`) or
  bound to an expression keeps its own. The other faces show the body's
  appearance. A component linked with options (a derived part,
  mitcad#2940) brings them by the same rules: its part names each face
  of the source's bodies `<part>:part(<name>)` after the name the face
  has there, so each painted face found is the part's face
  `<part>:part(<name>)`; a square end's face of a part cut to length
  (its library's `build` names the length's parameter) is the part's end
  face `<part>:end_a` or `<part>:end_b`, as the part names it. The
  link's `given` records them per body (`faces`: appearance ids by the
  part's face name).

## Tangent chains

| Fields | Result |
|---|---|
| `body` | `kind` `edges`, `chains`: the groups of two or more edges (names) that a fillet or chamfer with a tangent chain rounds together when one of them is selected |
| `body`, `faces: true` | `kind` `faces`, `chains`: the groups of two or more faces (each by its first name) that a shell, draft, replace face or offset face with a tangent chain takes together (offset face: mitcad#2438) |
| `body`, `edge` (or `face`) | `chain`: the chain that holds the edge (face), or the edge (face) alone; `count`: its length. An edge or face the body lacks is an error; a missing edge's error lists existing edges that share a face with it ([Suggestions for an edge that is not found](commands.md#suggestions-for-an-edge-that-is-not-found)) |

### BUILD: timber construction > Sheets on a face

`build_panel` with a sheet (`panel.mount: "face"`) picks a member's face
(a face frame, or a side face with `at.point`) and lays the sheet on it:

- `faces` (optional): more picks (`[{"occurrence", "geometry"}]`). The
  sheet covers the rectangle of the picked faces in the picked face's
  plane (x along the first member, y across); without `faces`, of every
  member face on that plane facing the same way.

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Approximate development by triangulation

`development` is `exact` (default) or `triangulated`: faces that do not lie
flat exactly (a square-to-round or rectangle-to-round transition's warped
faces, a loft's faces between two sections) laid flat approximately, as
duct work lays them out. `face` and the further `faces` (each joined to
the next along a whole edge across the strip they form, in any order; a
face that does not continue it is refused naming it) are cut by straight
lines from one edge of the strip to the other (the faces' shared edges, a
loft's lines between its sections) into thin quadrilaterals, each split
along its shorter diagonal, and the `triangles` (a whole number from 2 to
4000, default 64, shared by the faces' lengths) are laid flat one by one,
keeping their sides' lengths at the neutral surface (the rules' K-factor
from the faces' inner side). A strip that closes on itself is opened at the
first face's first edge across it, `corner_gap` (default the thickness,
above 0) wide. Holes and faces cut out of their surfaces are laid out with
the strip (mitcad#2558, below), and the body must be a plate of the thickness behind the
faces (its volume within 3 % of theirs): "pick every face of its front".
Without `triangulated`, `faces` is refused; with it, bends and rips are.
One flat, cylindrical or conical face asked to be triangulated is developed
exactly as above, with the information "the face is flat, cylindrical or
conical and lies flat exactly: it is developed exactly, and the
approximate development is not needed".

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

### Surface modelling > Free edges

A surface body's open boundary is made of free edges (edges of one face
only), which have no names of their own (`E{a|b}` needs two faces). The
features that take free edges take them as `openings`
(`features/sheet_edges.rs`; a surface loft's `edges` section too,
mitcad#2395, see [loft](commands.md#loft)):

- `opening`: a loop of free edges as [patch](#patch)'s `opening` names
  it: the `index`-th, in the kernel's geometric order
  (`Kernel::open_boundaries`), of those whose edges bound exactly
  `faces`. Left out: every opening of the body.

- `faces`: only the free edges that bound these faces; left out: all of
  the opening's.

### Surface modelling > offset_surface

A new surface body of the faces (every face of the body when `faces` is
left out; with `chain` also the faces joined to them through smooth
edges) moved `distance` along their normals (the faces' orientations
applied; against them when negative; 0 copies them). Faces
`<feature>:offset(<face>)`. The body is not changed. OCCT offsets the
faces as one sheet (`BRepOffset_MakeOffset`, intersecting where
neighbours meet); a face curved more tightly than the distance fails.

### Surface modelling > unstitch

A body taken apart into surface bodies: each face in `faces` its own new
body (`<feature>.b0`, `.b1`, … in the order named) and the faces left one
surface body that keeps the body's id. Without `faces` every face comes
apart: the first stays the body, each other one a new body. A solid comes
apart into surfaces; the faces keep their names.

### Surface modelling > reverse_normal

The surface body's faces in `faces` (every face when left out) turned
over: their normals point the other way, which decides the side
[thicken](#thicken), [offset_surface](#offset_surface) and the ruled
surface's normal mode go to. The body and the faces keep their names. A
solid is refused (its normals point out of its material).

### Surface modelling > fair_surface

The B-spline faces among `faces` (every face when left out) smoothed:
each step moves the inner control points `strength` (more than 0, at
most 1) of a damped bi-Laplacian step towards a net of less bending, for
`iterations` steps (1 to 1000), none farther than `tolerance` (a
parameter, mm, more than 0) from where it was. The boundary row of
control points stays, so the faces keep meeting their neighbours; with
`keep_edges` (the default) the row next to it stays too, so they keep
their tangents there. Faces of other surface types are fair already and
stay as they are; a faired face must be bounded by its surface's
parameter range alone. The body keeps its id and the faces their names.
A solid is refused.

## Cut sheets

The `cut_sheet` query (`drawing`, `geometry` (true)) gives `drawing`,
`name`, `component`, `component_name`, `kind`, `width`, `height`,
`warnings`, `counts` (each body, occurrence and face once: `body`, `name`,
`face`, `occurrence`, `count`, `parts`) and `parts`: `id`, `body`,
`body_name`, `occurrence`, `face` (the face it is seen along), `own_face`
(chosen rather than the largest), `faces` (the body's planar faces with
their `area`, mm²), `place`, `rotation`, `size` (its outline's box
before it is turned), `box` (on the sheet; a 30 mm box about its place
when it is not worked out), `outer` and `inner` (its loops), `missing`,
`error`, `off_sheet`, `overlaps` (the parts it overlaps), and with
`geometry` its `loops` on the sheet: `{"outer", "pieces"}`, the pieces
end to end with the material on their left (outer boundaries
counter-clockwise, inner loops clockwise): `{"line": [a, b]}`, `{"arc":
{"center", "radius", "start", "sweep"}}` (radians; a positive sweep
counter-clockwise, a whole circle ±2 pi), `{"polyline": points}`,
`{"spline": {"degree", "knots", "poles", "weights"}}` (from the piece's
start to its end; `weights` empty when not rational). A part also
gives `splines`: the B-splines of its outline on the sheet, as the
pieces' `spline`.

## Dogbone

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

**The definition** (`add_feature`, `edit_feature`, the design file):

- `faces`: each with an `id` and its `vertices` in order,
  counter-clockwise seen from outside; three or more, each once. Every
  edge (two vertices that follow each other in a face) is in one face or
  two, which run along it opposite ways; every vertex is in a face.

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

## Press Pull continued: `press_pull` and the `face_run` query

Press Pull on a face has three ways to continue: **Offset**
([`offset_face`](commands.md#face-features-shell-draft-offset_face-delete_face-replace_face-split_body-split_face):
the face moves along its normal, its neighbours follow on their own
surfaces), **Straight** and **Along the walls**, the last two a feature
of their own:

| Field | Value |
|---|---|
| `body`, `faces` | planar faces of one body (each name every face it finds); each continues on its own |
| `continue` | `straight` (default): the face carried along its own normal, unturned, the new walls running straight from its outline (the face extruded as a profile and joined); `along`: the end follows the walls' course and the face turns with them, so that it stays square to the run (below) |
| `distance` | a value, mm, not zero: the length of the path of the face's area centre, an arc's along a turn. Positive out of the material (the new piece joined), negative into it (cut) |
| `taper_type` | `none` (default), `draft` or `scale` |
| `taper_angle` | `draft`: a value, between -85 and 85 degrees; each wall of the new piece leans by it from its edge on the face, outward positive, as Extrude's Taper Angle leans it (the outline grows, holes shrink; corners as Extrude's taper makes them), by `t tan(angle)` at run length `t` |
| `end_scale` | `scale`: a value, more than 0 (1.1 is 110 %): the face's whole outline grows or shrinks about its area centre, every point in proportion, linearly with the run's length to this at the end |

## Assembly paths

| Query | Fields | Result |
|---|---|---|
| `assembly_path` | `body` (the body that moves, as `measure` takes a body: a uid or name, or `{"body", "occurrence"}` for an occurrence's body as that occurrence places it, by ids or names), `against` (the bodies it moves past, the same way; at least one), and either `slide` {`direction` (a vector in the design's coordinates, or an axis reference whose direction is taken: `"z"`, a construction axis, a straight edge, a cylindrical face), `distance` (mm; negative: against the direction)} or `turn` {`axis` (an axis reference, or `{"origin", "direction"}` in the design's coordinates), `angle` (radians, right-hand rule about the axis; negative: the other way)}; optional `steps` (1 to 1000 equal steps the path is measured at, default 20), `tolerance` (mm of motion of the body's farthest point, 0.000 001 to 1, default 0.001), `min_volume` (mm³, the smallest overlap that counts, as `interference`'s; default 1e-6), `max_probes` (1 to 1 000 000 positions measured at most; default no limit) and `time_limit` (s the search may measure, more than 0 to 86 400; default 300) | `body` and `against` ({`body`, `name`, `occurrence`}), `motion` (`slide` or `turn`), `unit` (`mm` or `rad`: the unit of every position), `length`, `steps`, `tolerance`, `resolution` (the tolerance in the path's unit), `hit` (null: the body goes all the way; else {`step` (the first step at or past the contact deeper than the tolerance; 0 when the body overlaps another before it moves), `at` (the furthest position found clear: how far the body goes, within `resolution` of the contact; `at_deg` too for a turn), `contact` (the first position found overlapping), `at_start`, `bodies` ({`body`, `name`, `occurrence`, `volume_at_step`: mm³ of overlap at that step} the bodies it runs into), `faces` ({`moving_face`, `face` (topological names), `body`, `occurrence`, `distance`, `on_moving`, `on_other`} the pairs of faces that meet, measured at `at`), `point` (where they meet, design coordinates), `faces_error` when the kernel could not measure the faces}), `min_clearance` ({`clearance` (mm), `at`, `closest` (the body nearest there)}: the smallest clearance before the hit, 0 with a hit; null when the body overlaps at the start), `path` ({`at`, `clearance`} at each step from the start up to the hit), `touches_at_end` (the body meets another within the tolerance of the path's end: its seat, no hit), `certified`, `probes` (positions measured), `stopped` (null: the search ran to its end; else {`limit` (`probes` or `time`), `checked_to` (the path is checked from the start up to this position), `message` (for an agent)}: a partial answer) |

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

## Panelize

- `body`, `faces`: planar faces of the body (a face that is not planar
  fails: `a face to panelize is not planar: panels are made of planar
  faces`, the face in its places), each listed once, at least one.

- Names: after the recompute, a panel without a name is named by its
  face's outward normal in the component's axes, `Left` (−X), `Right`
  (+X), `Front` (−Y), `Back` (+Y), `Bottom` (−Z), `Top` (+Z), else `Panel
  <n>` (the face's place in `faces`), unique among the bodies of its
  component (`Left (2)`); the component made for it takes the same name.
