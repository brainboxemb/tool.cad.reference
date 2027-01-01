{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edges",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/edges.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/edges.json)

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
| `"reversed": true` (with `curves` or `curve`) | the same curves, the other way (a 3D sketch turned back into 2D keeps its paths' direction this way) |
| `{"body": "F2.b0", "edges": ["E{…}", …]}` | connected edges of a body, in order; each name must name one edge |
| `{"body": "F2.b0", "openings": [{"opening": {…}, "at": [[x, y, z]]}]}` | free edges of a surface body, with or without named `edges` ([Free edges as paths](sweeps-surfaces.md#free-edges-as-paths)): sweeps, pipes, loft rails, path patterns, and construction planes and points along a path |
| `{"start": [x, y, z], "end": [x, y, z]}` | a fixed line |
| `{"helix": {"center": [x, y, z], "axis": [x, y, z], "x_axis": [x, y, z], "radius": r, "pitch": p, "start_angle": a, "end_angle": b}}` | a fixed helix: the points `center + r (cos t x + sin t (axis × x)) + p t / 2π axis` (`x` is `x_axis` made square to the axis) for `t` from `start_angle` to `end_angle` (radians, either way round: the path runs from the first to the second); `p`, the rise per turn counter-clockwise about the axis, is negative for a left-handed helix |
| `{"fixed_curves": [{"type": "line", "start": [x, y, z], "end": [x, y, z]}, {"type": "conic", "center", "normal", "x_axis", "major", "minor", "start", "end", "closed"}, {"type": "spline", "degree": d, "poles": [[x, y, z], …], "weights": [w, …], "knots": [k, …]}]}` | fixed curves in model space, joined end to end: lines, circle or ellipse arcs (`center + major cos t x_axis + minor sin t (normal × x_axis)` for `t` from `start` to `end`), B-splines (`weights` left out: not rational; the full knot vector, `poles + degree + 1` knots, never decreasing); the FreeCAD import's edges that lie in no plane, a conical helix as its file stores it. Not a construction plane's or point's path, nor a path pattern's |
| `{"feature": "F5"}` | the curve of an Intersection Curve before the feature, in its component, or with a construction feature's `datum_links` in another ([Intersection Curve](sketch-3d.md#intersection_curve)); every path takes it, and ribs' and webs' curves when it lies in one plane; a curve in several separate runs is refused ([Curves in several runs](sketch-3d.md#curves-in-several-runs)) |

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

#### Feature definitions > sketch > Texts of a sketch

  **Stored outlines** (`glyphs`): the outlines a file stores for the
  text's characters, `{"text": "…", "font": "…", "bold": false, "italic":
  false, "glyphs": [{"advance": a, "contours": [[piece, …], …]}, …]}`, one
  per character of `text` (newlines included), each piece the control
  points of a line or a quadratic or cubic Bézier curve (`[[x, y], …]`,
  two to four), each piece starting where the one before it ends; lengths
  in units of the text's `height`, from the character's pen on the
  baseline, y up; `advance` to the next character's pen.
  - While the text's font is not installed and its `text`, `font`, `bold`
    and `italic` are still those of its `glyphs`, these outlines and
    advances take the place of the substitute font's: the text is laid
    out from them with all its options (height, frame, alignment, spacing,
    flips, path), so moving or resizing its frame, a new height or
    alignment keep the file's shapes, and the sketch has no font warning.
    The vertical metrics a file does not store (the ascender and
    descender, the font's line spacing) stay the substitute font's,
    relative to its capitals with `cap_height`; `glyphs` may hold them in
    the same units (`ascender`, `descender`, `line_spacing`), which are
    then used instead. On a computer with the font the font is used.
  - A new string, font or style (`sketch.edit_text`) drops `glyphs`: the
    text is laid out in its font, or in Droid Sans with the warning.
  - The `.ipt` import sets `glyphs` from the glyph contours the file
    keeps; `.f3d` files keep none in the text (see `own`).
  - `own: true`: the design's own outlines, the letters the design file
    was made with where the installed version of the font draws them
    otherwise. They are used whether the font is installed or not, while
    the text's `text`, `font`, `bold` and `italic` are still theirs (then
    the `sketch` query's `stored_outlines` is true); a new string, font or
    style drops them as above. The `.f3d` import sets them, with the
    installed font's advances and vertical metrics, for a text whose
    letters in the file (the edges of the file's bodies after the text's
    first extrusion that lie in a plane parallel to the sketch's where the
    extrusion starts or ends) lie beyond the import's geometric tolerance
    from the installed font's.
  - A stored glyph's `runs`: per contour, how many of its pieces in a row
    make one curve (the import's: one of the file's edges, a B-spline of
    several spans); the pieces of a run are laid out as one cubic
    B-spline, so an extrusion of the text has one face per run. Without
    `runs` each piece is a curve.
  - `"as_drawn": true`: the outlines are those the file drew the text
    with, its own widths and spacing, and stand for the font also on a
    computer that has it, while they fit the text (the `.sldprt` import
    sets it: its file lays a text out otherwise than the font would).
  - A stored glyph's `edges`: per contour a list of counts adding up to
    its pieces (`[[2, 1, 3]]`), taking that many pieces at a time as one
    edge of the letter's profile (one curve of them, smooth where they meet
    tangentially, one side face of a solid made from it), where an edge is
    otherwise a piece (the `.sldprt` import sets it to the file's curves,
    which it cuts into pieces). Edges that do not take a contour's pieces
    are refused.

#### Sketch commands > Sketch texts and QR codes > Explode Text

The outline pieces of a text or QR code are straight lines and quadratic
or cubic Bézier curves; each is exactly a sketch `line` or a `spline` of
degree 2 or 3 by its control points with the default clamped knots on
[0, 1], so the DXF export ([Texts in exported
files](#texts-in-exported-files)) and Explode Text lose nothing. The
mapping is one (`core/sketch/src/text_explode.rs`, `piece`).
`sketch.explode_text` replaces a text by plain sketch curves where it is
laid out at the command:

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
  piece's, in the order the old loop ran. The source of a later sketch's
  projection follows the same way. The result's `rewritten` lists
  the features changed; the rewrite is part of the one undo step.

#### Feature definitions > reference_faces, reference_edges > Sources of a reference

`sources` lists one entry per body. Each holds the body, its picks and,
for a body of another component, its link as a Derive's (`{"source":
<occurrence path>, "target": <path>}`); a body of the feature's own
component needs none. A source of a `reference_faces` holds one of:

- **`whole`** (default false, left out when false): the body as it is, its
  solids or surfaces copied whole and moved into the feature's coordinates
  by the source's link; source j's faces are named `<F>:inst<j+1>(<face>)`.
  A whole body takes no `faces` or `edges` of it besides.

- **`edges`** (beside or instead of `faces`): each edge copied as a free
  curve of the body (`Kernel::edge_copies`: its exact curve between its
  ends, apart from the other edges, also where they meet), moved by the
  link with the source's other members.

A source of a `reference_edges` holds `edges` only.

## Projected edges stored as splines

A body may store an edge that is a circle, an arc or a straight line as a
B-spline: a sheet that a later sheet feature builds again from its regions
stores the rims of its holes and its straight sides so. A sketch takes such
an edge as what it is:

- `sketch.project` of an edge, a face or an open edge gives a `circle`, an
  `arc` (with the edge's own ends) or a `line` for an edge that runs on one
  within 1e-6 mm, whatever the body stores, as the `edges` query with
  `geometry` reads it. `plane_geometry` lists it with that `kind`.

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

## Continuity analysis

| Query | Fields | Result |
|---|---|---|
| `edge_continuity` | `bodies`, `samples`, `gap`, `angle`, `curvature` (below) | the settings, `edges`, `counts` and `worst` (below) |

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

Gaps between bodies: with two or more bodies (each placement once; the
same body given twice in one placement counts once), the free edges of
different bodies are measured too, each body where the design places it
(`Kernel::check_gaps_between`), by the same rule as the gaps within a
body: the gaps a Stitch of the bodies meets. Each is a `gap` finding, a
`warning`, after the bodies' own findings (at most 200; `gaps_between`
counts every one found, `unlisted` those not listed): of the first body
(`body`, `name`, `occurrence`, its edge in `edges`), the other body in
`other` (`body`, `name`, `occurrence`, `edges`), `value`, `largest`,
`from` (on the first body's edge), `to`, `at`, `min` and `max` in design
coordinates, and `places`: first the `segment` between the closest points
in the first body's coordinates, then each body's edge (by name, or a free
edge by its opening as above, each with its own `body` and `occurrence`),
so that the view paints both edges.

#### Feature definitions > extrude > Extrude's Taper Edges

`taper_edges` leans only the walls of picked profile edges, each set of
them by the side's `taper` or by an angle of its own; every other wall
stays straight:

- A set holds `curves` (names of curves of the profiles' sketch, `c3`:
  each wall swept from a piece of the curve) or `edges` (edges of the
  `profile_face`'s body, found again after upstream changes as other edge
  picks are, which must bound the face), and an optional `taper` (an
  expression, radians as the side's). Without one the set leans by the
  side's `taper` (0 when the side has none). The angle is signed as
  `taper`: positive moves the wall away from the material as it runs away
  from the start.

- Thin walls take Taper Edges too; for a thin wall the angle moves each of
  its two faces away from the wall's material, as a taper does for all
  walls (the outside grows, a hole shrinks):
  - around a planar body face (`profile_face` with `thin`): `edges` of the
    face's body that bound the face; each stands for the boundary curve
    `c<k>` the walls are swept from (the k-th edge of the face's
    boundary), and that curve's walls on both sides (`outer(c<k>[…])` and
    `inner(c<k>[…])`) lean;
  - along body edges (`thin.edges`): `edges` among the edges the walls
    follow, each standing for the curve `c<k>` of the k-th edge listed;
    its walls `outer(c<k>)` and `inner(c<k>)` lean. An edge the walls do
    not follow fails in words (`a selected taper edge is not one of the
    edges the thin walls follow`);
  - along sketch curves (`thin.curves`): `curves` among those curves; each
    curve's walls `outer(<curve>)` and `inner(<curve>)` lean. A curve the
    walls do not follow fails as a curve that bounds no profile.

- Refused by the check: an extrusion that is a surface, a wrap, a profile
  of `curves`, `profile_curves` or `profile_edges`; `curves` with a
  `profile_face` or `edges` with sketch `profiles`; a side whose sets hold
  no edge; a curve in two sets; `side2` without `two_sides`. Its angle in
  Where Used is "edge taper" ("edge taper of side 2").

#### Feature definitions > extrude > Thin Extrude walls

- A planar body face: `profile_face` with `thin`. The face's boundary
  edges, as found on its body on every recompute, are joined into loops:
  the outer loop bounds one profile region in the face's plane and the
  loops inside it are its holes, so the walls lie as a sketch region's do
  (side 1 away from the face's area: outside the outer loop, into each
  hole; side 2 towards it; `center` and `both` as for profiles). The walls
  rise along the face's outward normal (reversed by `flip` or a negative
  distance) with every extent, start offset and `direction` a face's solid
  extrusion takes; no start object, `cut_scope`, sketch `curves` or
  `edges` beside it (`a thin extrusion of a body face follows the face's
  boundary: no curves or edges beside it`).

- `edges`: walls along edges of one body, `{"body": "F2.b0", "edges":
  ["E{…|…}", …]}` (each once, any order), instead of profiles, a face,
  profile curves or sketch `curves` (refused beside them: `thin walls
  follow sketch curves or body edges, not both`, `thin walls along body
  edges take no profiles, face or profile curves beside them`, `… have no
  surface, sketch curves or wrap`, `… work on the bodies of their own
  component, without cut_scope`, `… start in the edges' plane or offset
  from it`). The edges are joined end to end into chains, open or closed,
  and walled as sketch curves' chains are: a closed chain like a region's
  boundary, an open one so that it bends to its left with side 1 on its
  right, its ends square to it. The plane the walls lie in is that of the
  first planar face of the body (in the body's face order) whose plane
  holds every edge, with that face's outward normal, so walls along a
  face's boundary edges rise from the face as its extrusion does; when no
  planar face holds them, the plane the edges span, its normal turned away
  from the middle of the body's box. A straight run of edges lies in the
  planes of two faces of a box; the first of them is taken, and Flip turns
  the walls.

### Feature definitions > weld

- `edges`: the joint edges to weld, names on the first part; left out:
  found on the parts as they are at the weld's point of the timeline (per
  kind, below), so that the weld follows the parts when they change or
  move. An edge may be named by a whole face that lies in pieces (a round
  end crossed by the other part's closing line); the weld and the
  [`welds`](#welds) query have it by the part's own name for it, between the
  piece and the other face.

- `side`: `arrow` (default) welds the edges listed; `other` the joint
  edges across the first part from them (on the same contact face, running
  the same way, facing the other way: a tee's other side, a plate's far
  surface); `both` both, a groove then a double groove each `size` deep.
  Without `edges` a fillet welds every joint edge and `side` only says how
  its weld symbol reads; another kind starts from the longest edge. Spot
  and stake welds have no other side.

| `kind` | `size` | What it makes |
| --- | --- | --- |
| `fillet` | the leg | a triangular bead in the corner between the parts, its legs `size` along `d2` and `leg2` along `d1`, reaching `penetration` under the first part; without `edges`, every joint edge where a fillet fits (all round a profile's end; an edge facing into a hollow the part closes round, such as a tube's bore, is left out); a continuous fillet is wrapped round the joint's convex corners (its section revolved about the corner) |
| `groove` | the depth | a butt joint's preparation: a V of the included `angle` or of the two bevel angles (all 0 for a square groove, which without a root gap is as wide as the gap between the parts) opened by `root_gap`, half on each side of the contact face, or by `root_gap1` and `root_gap2`, `size` deep from the side face's surface; a solid groove weld cuts the preparation out of both parts (both must then be parts of the weld's own component; a square groove that only fills the gap between them cuts nothing and joins parts of other components too, by `links`) and its bead fills it; without `edges`, along the joint's longest edge; parts that do not meet face to face are welded across the gap between them ([below](#groove-welds-along-seams-and-gaps)) |
| `spot` | the nugget's diameter | resistance spots on a lap joint, nuggets `size` across and half as high centred on the faying surface, one diameter in from the joint edge, `pitch` apart, centred along it and at least one diameter from its ends; without `edges`, along the joint's longest edge |
| `stake` | the width | a weld through the second part into the first (a web welded through a flange from its far side): `size` wide, centred on the first part's thickness at the joint, through the second part and `size` into the first; without `edges`, along the joint's longest edge |

A straight weld is its section extruded along its joint edge, a round one
(a round tube's end) the section revolved about the circle's axis, one
along any other curve (a spline, an ellipse) the section swept along the
edge. The parts keep their ids and are not modified, but by a solid groove
weld's preparation and a solid fillet weld's `penetration`. A fillet wrapped
round a corner of the joint is wrapped there with its part outside the first
part. The weld's result keeps its joint edges, its welds
along them and their totals in its inputs (`feature_inputs` lists the
welds' runs as polylines in `edges`), which the [`welds`](#welds) query,
the lists and drawings read; welds are not kept in the result store (their
runs are made again on opening).

## Edges circular copies leave alone

A `circular_pattern` of features may name, for single copies, edges the
patterned fillets and chamfers do not round there (`unrounded_edges`).
F4 is a fin, F5 its fillet; the first copy keeps one edge:

- `element` is the copy's element number, `edges` the edges as the fillet
  or chamfer names them, on the original. That copy rounds the fillet's
  other edges; with none left it rounds nothing. Neither gives a warning.

- Refused: `edges left unrounded apply to a pattern of features only`,
  `edges left unrounded need the Adjust or Identical compute option` (the
  `optimized` option copies the original's faces), `element 0 is the
  original: its fillet names its edges`, `element <e> is listed more than
  once`, and an empty `edges`.

## Groove welds along seams and gaps

A `groove` [weld](#weld) needs no contact: it also joins two
faces that look at each other across a gap, the *lips* of a seam. They are
of two parts set apart by their root gap, or of one part named as both
`body` and `other`, such as a tube rolled of sheet:

- **The joint.** An edge of the first part between a lip and a side face. A
  ray from just inside the lip, along its normal and 0.1 mm below the side
  face (half the depth where that is less), must leave the lip and next
  enter the other part (or the part itself) through a face that looks back
  within 45 degrees; so at the edge's middle and at four more places along
  it. Where the lips open outwards, as a rolled sheet's do, and that ray
  passes over the other lip's edge, a ray deeper down finds the other lip and
  the first then runs midway between the two lips' normals. `edges` names
  such edges on either lip of one part, or on the first of two parts; the
  same seam named on both its lips is one weld.

- **Without `edges`** the weld runs along the longest seam there is. Of its
  edges as long, on each side of each lip, it takes one whose side face has
  nothing of the parts in front of it: a tube's outside, not its bore. Two
  parts that meet face to face along any edge are welded there, as before; a
  gap is looked for only where they do not.

## Wing Structure: ribs and spars

| Field | Meaning |
|---|---|
| `source` | the wing. A wing without `sections` has the one panel `p1` |
| `panels` | the ids of the wing's sections it reaches over; left out: all |
| `sides` | of a wing with both halves: `both` (left out), `first` or `mirrored` |
| `source_use` | `reference` (left out): the wing is only the shape, and its bodies are left out of mass, parts lists and every output that names no bodies. `physical`: they count as any body |
| `skin` | `upper_allowance`, `lower_allowance`: room for a skin, square to the wing's surfaces; left out: none |
| `ribs` | [rib groups](#rib-groups) |
| `overrides` | [single ribs' own values](#overrides-of-single-ribs) |
| `spars` | [spars](#spars-and-their-openings) |
| `minimum_material` | what an opening leaves to the rib's edge or to another opening at least before that is a warning; left out: 2 mm |
| `output` | `bodies` (left out), `components` (a component for each body) or `joined` (what touches is one solid) |
| `edges`, `skins`, `lightening`, `joints`, `controls` | [edge stock, skins, lightening openings, joints and control surfaces](#wing-edges-skins-joints); left out: none |

## New Bodies and New Components

**Answers.** `add_feature`, `edit_feature` and `preview` list the areas in
`areas`, one row each: `area` (its number), `profiles` (`sketch`,
`region`), `curves` (`sketch`, `curve`) or `edges` (`body`, `edge`),
`bodies` (uids; none for an area the sketch has no more), and with
`new_components` `component` and `occurrence`. The `timeline` query lists
the components in `made_components`.

#### Wing edges, skins, joints > More findings

`wing_structure_info` then also has `edges`, `skins`, `joints` and `controls`,
each entry with its `members`: `key`, `name`, `body`, `uid`, `mirrored`,
`material`, `stock`, and `outline`, `axis` or `hinge_line`. A rib has `stock`,
and `lightening` (`id`, `width`, `height`, `outline`) when it has such
openings; a finding has `parts`, the ids of the edge stock, skins, openings,
joints and control surfaces it is about, when there are some. `stock` is what a
part is made from: `form` (`sheet`, `bar`, `rod`, `tube`, `rectangular_tube`,
`block`, `shell`, `hardware`), its sizes, `length`, `end_angles` (radians, from
square), `grain` and `flat`. A refusal names what it is about in `parts`.

#### Feature definitions > loft > Loft sections

`sections`: two or more, in order, each listed once (`section 2: it is
listed more than once`):

- Curve sections, surface lofts only ([Surface lofts](#surface-lofts)):
  `curves` (sketch curves), `edges` (a chain of a body's edges, free edges
  too) and `feature_curve` (a curve feature's curve).

#### Feature definitions > loft > Loft end conditions

- `tangent` (`weight`; a face section, or a chain of a body's edges):
  at a face section, each face next to the section continued across its
  edge (G1), `weight` times the mean distance between the section's
  vertices and the matching ones of the next section long; a face section's
  `tangent` takes no `face` (`the start condition tangent takes a face only
  at a chain of a body's edges`). At an `edges` section (Tangent to Face):
  `{"type": "tangent", "weight": 1, "face": {"body": "F2.b0", "face":
  "F2:side(c2)"}}`: at every point of the section the takeoff lies in the
  face's tangent plane at right angles to the edge, pointing out of the
  face (the face continued across its edge, out of it), as long as the
  sections' corresponding vertices are apart, times `weight`. Without
  `face`, the face the edges all bound; where that is not one face it is
  refused as `perpendicular` is (`… give the one to continue tangentially
  as the start condition's face`). The chain must run along the face's
  boundary edges within 0.01 mm (`the start section does not run along the
  edges of the face it is to continue tangentially: pick a face beside the
  section's edges`). The surface holds the takeoff all along the section
  (its rows fitted until within 1e-7 of it, as `perpendicular`'s on a
  face), so its tangent plane is the face's within 1e-6 rad.

Which condition fits which section: `direction` a profile, a
`profile_curves` section or sketch curves; `tangent` a face or a chain of
edges; `smooth` a face; `point_sharp` and `point_tangent` a point;
`perpendicular` anything but a point; `free` any. Otherwise: `the start
condition direction does not fit a chain of a body's edges` at an `edges`
section, else `the start condition tangent does not fit a curves section`
(the section's kind: `profile`, `face`, `point`, `curves`, `edges`, `curve
feature`; `curve` for a point condition at a section that is not a
point: `the start condition point_tangent does not fit a curve section`).
A `perpendicular` end's `face` whose body or face is not there is refused
(`the start condition's face: …`).

#### Feature definitions > loft > Surface lofts

- `edges` (`{"type": "edges", "body": "F2.b0", "edges": ["E{…}", "E{…}"]}`):
  a loose chain of a body's or surface body's edges, named edges (each must
  name one edge) joined end to end, open or closed, in any order as a
  path's ([Paths](core.md#paths)); they need not be a whole face's boundary
  (three of a box's top edges, an edge round a cylinder's top and one down
  its side). Its curves are the edges' own; the faces they make are
  `side(<edge name>)`; it mixes with sketch-curve sections. Free edges of
  a surface body, which have no names, join the chain as `openings`,
  picked as the surface features pick them ([Free edges](#free-edges): an
  opening, the faces they bound, points that pick single edges), with
  `edges` or without (the last example above). The kernel gives their
  curves (`Kernel::opening_curves`); each is named after the face it
  bounds, so the loft's faces from them are `side(<face>)` (`#k` where
  several), and `perpendicular` without a `face` leaves the face they
  bound (with named edges, the face they all bound). Refused in words: an
  opening the body does not have (`body F5.b0 (from Extrude2) has no
  opening along the faces …`), openings that pick no free edges (`the
  section's openings pick no free edges of body F5.b0`), a free edge of a
  face without a name. The Surface Loft panel's Sections input takes such
  chains as picks: an edge, a free edge or an opening that meets the chain
  of edges picked just before it, of the same body, joins that section
  (app/COMMANDS.md, Surface Loft). At an `edges` section `direction` and
  `smooth` do not fit; `perpendicular` and `tangent` take the face as
  above.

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

- `sketch_curves`: sketch curves in the loop beside `edges` and
  `openings`, each entry `{"sketch", "curves"}` (curves of a planar or a 3D
  sketch, projected ones too, as a boundary surface takes them; `chain`
  adds the curves joined to them; not
  `reversed`), so that a line across an opening closes part of it with
  free edges (the last example: two top free edges of an open tube 20 x 10
  and a sketch line from corner to corner across its top, a triangle).
  Their order does not matter; each curve's ends must meet the ends of the
  loop's edges or of another curve within 0.01 mm (the kernel joins them
  there). The patch only passes through them (G0, as `edge_continuity`
  cannot name them); `continuity` is for the edges. The kernel gets them
  in model space as `PatchLoopSpec::curves`; the patch depends on their
  sketches.

- Refused when added, in words: neither regions nor a loop (`a patch needs
  sketch regions or a loop of edges`); `opening` with `edges` or
  `openings` (`a patch fills its edges or an opening, not both`); a loop
  without `edges`, `openings` or `opening`, also `sketch_curves` alone (`no
  edges or opening to fill selected`); `sketch_curves` with `opening` (`a
  whole opening is a loop by itself; sketch curves close a loop with
  single edges`); `reversed` curves (`the sketch curves of a patch have no
  direction`); curves their sketch does not have; points `at` without an
  `opening`; a continuity of an edge not in `edges` (`edge … has a
  continuity of its own but is not an edge of the loop`) or two
  continuities of one edge; a point that is not finite.

### Feature definitions > ruled_surface

A new surface body: strips `distance` wide (more than 0) off chains of the
body's edges (`edges` and the free edges of `openings` together, each run
of them joined end to end a chain, open or closed; none branches). Each
edge leaves the face beside it (`face` where an edge lies between two
faces), and the strip goes

### Feature definitions > extend_surface

The surface body's faces extended past free edges (`edges` by name, or
`openings`), by `distance` (mm, along the surface) or up to an object
(`to`); a negative `distance` sets the boundary back instead ([Extend: a
setback and To Object](#extend-a-setback-and-to-object)). The body keeps
its id and its faces their names: each extended face stays one face; the
faces are sewn again where they meet.

### Feature definitions > boundary_surface

A new surface body of one face `<feature>:boundary`, either a filled loop
(`boundary`, Boundary Surface's Type Fill a Loop) or a network (`u` and
`v`, Type Network). Each curve entry is one of:

- a chain of edges ([Chains of edges](#chains-of-edges): `body`, `edges`,
  `openings`, `face`);

Refused when added, in words:

- an entry of none or several kinds (`a boundary curve is sketch curves, a
  body's edges, a feature's curve or a point, one of them`); `curves`,
  `chain` or `portions` without `sketch` (`sketch curves of a boundary need
  their sketch`); `edges`, `openings` or `face` without `body` (`edges of a
  boundary need their body`); a feature that makes no curve;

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

```json
"openings": [{"opening": {"faces": ["F3:side(c1)", "F3:side(c2)"], "index": 1},
              "faces": ["F3:side(c1)"], "at": [[10, 0, 5]]}]
```

- `opening`: a loop of free edges as [patch](#patch)'s `opening` names it:
  the `index`-th, in the kernel's geometric order
  (`Kernel::open_boundaries`), of those whose edges bound exactly `faces`.
  Left out: every opening of the body.

- `faces`: only the free edges that bound these faces; left out: all of
  the opening's.

- `at`: of those, only the edge nearest each point (mm, the component's
  coordinates; with an `opening` only); left out: all. A surface of one
  face has one loop of free edges, all bounding that face: the points pick
  some of them, as an import's picks do.

#### Surface modelling > Free edges > Free edges as paths

A path of a body's edges ([Paths](core.md#paths)) also takes free edges of
a surface body, picked by their openings as a surface loft's section of
edges picks them: `{"body": "F5.b0", "openings": [{"opening": {"faces":
[...], "index": k}, "at": [[x, y, z], ...]}]}`, an entry per opening, a
point per free edge (the edge nearest it), or without `at` every free edge
of the opening. Named `edges` of the same body may stand beside them; the
named edges and the free edges are joined end to end into the one path as
any path's edges are (the named edges listed first). A free edge's piece
is named after the face it bounds, as in a loft's section, so the sweep's
faces from it are `side(<face>)`.

- **Written:** `edges` is left out when there are only free edges, and
  `openings` when there are none, so paths of named edges are written
  without `openings`. A turned design (`reorient`) turns the points with
  the rest.

#### Surface modelling > Free edges > Free edges as axes and along paths

- **Refused in words:** openings that pick several free edges (`the axis's
  openings pick more than one free edge: pick a single straight one`), a
  curved one (`the free edge picked as the axis is not straight`), none
  (`the axis's openings pick no free edge of the body`; `the axis picks no
  free edge` for an empty list), an opening the body does not have (`body
  … has no opening along the faces …`), named `edges` beside the openings
  (`an axis of open edges is one free edge, without named edges beside
  it`), a mesh body.

### Surface modelling > Chains of edges

Blend Surface, Boundary Surface and Match Surface take chains of a body's
edges: `body`, named `edges` and free edges of `openings` ([Free
edges](#free-edges)) that join end to end into one chain (open or
closed), and `face` (`target_face` for a match), the face beside the chain
where an edge lies between two faces (else each edge's one face; needed
for G1 and G2 only). The body may be a surface body or a solid; it is not
changed unless the feature says so.

## Form: one edit that turns and moves

`form.transform` scales a Form's picked cage vertices, edges and faces
along x, y and z, turns them and then moves them, as one undo step
`Transform in Form1` (Edit Form's Transform, whose handles do all three):

| Command | Fields | Result |
|---|---|---|
| `form.transform` | `form`, `vertices`, `edges`, `faces` (ids in the whole cage, as `form.move`), `factors` [x, y, z] (default 1 each), `angles` [x, y, z] (radians, right-handed, default 0 each), `by` [x, y, z] (mm, default 0 each), `origin` (default: the selection's centre), `preview` | `moved`: the stored vertices that moved; undo step `Transform in Form1` |

## Form: an edge or loop slid

`form.slide` moves an edge of a Form's cage, or a chain or loop of edges
that meet, towards the next edges without a change of the cage's
connectivity (Edit Form's Slide Edge):

| Command | Fields | Result |
|---|---|---|
| `form.slide` | `form`, `edges` ([a, b], ids in the whole cage: one edge, or one chain or loop), `by` (-0.99 to 0.99: the part of the way to the next edge), `preview` | `moved`: the stored vertices that moved; undo step `Slide Edge in Form1` |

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

### Feature definitions > sheet_corner_seam

- `edges` names one straight boundary of each wall (the boundary form a
  Flange takes, from `sheet_reference`): the ends of the two walls that
  face each other, the first wall first. The corner's line is where the
  planes of the walls' outside surfaces (each wall's surface away from the
  other wall) meet.

#### Feature definitions > sheet_convert > Convert to Sheet Metal: approximate development by triangulation

The feature informs how approximate the pattern is, for example `laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm`. The Flat Pattern
gives the same as its `approximation` (`method` `triangulation`,
`triangles`, `edges`, `across`, `seam`, `holes`, `folds`;
[flat_pattern](#flat_pattern)), and `export_flat_pattern_dxf` with
`"folds": true` writes the fold lines. The folded body stays as it was;
sheet features refuse the sheet (`the sheet is laid flat approximately, by
triangulation: …`), `flat_point` has no place on the body for it
([flat_point](#flat_point)), and ordinary features take its sheet meaning
away. The kernel samples each face over its parameters
(`Kernel::sheet_face_grid`, with `edge_steps` for the boundary).

- **Holes and faces cut out of their surfaces.** Faces may have holes and
  may be cut out of a larger surface (their outer boundary off their
  surface's parameter lines). Each point of a face's boundary, sampled with
  the face, is laid out with the triangle of its strip it lies in, keeping
  its place on the triangle's plane. A hole becomes a hole of the pattern;
  the edges of a face cut out of its surface make the pattern's outline
  with the other faces' edges, joined end to end (refused when they do not
  join: such a face must keep the whole edges it shares with the faces
  beside it). Every such edge is measured as the strip's edges are and
  counts in `edges`. Fold lines are kept only where there is material.

- **Faces meeting at an angle.** Where two faces meet at an angle, their
  points at the neutral surface behind the edge they share lie apart; the
  strip runs through their mean, the difference shared out evenly along
  each face, so the pattern near such an edge does not depend on the
  count, and `edges` falls with more triangles. `across` does not: on faces
  that are not developable a pattern keeping the rails and the rungs
  stretches the lines between the rails, and fewer, wider triangles hide
  part of that stretch, so `across` climbs with the count towards the
  faces' own stretch and settles there (a transition offset 1 mm behind
  its faces: 1.129 mm at 24 triangles, 1.346 at 48, 1.384 at 128).

- **Fans: edges that meet.** A strip whose two edges meet where it starts
  lays its first quadrilateral as one triangle (the pattern's y axis then
  runs to the next straight line's far end). Where the edges meet at a
  straight line across the strip that has shrunk to a point between its
  ends (two faces that meet at a point, such as a loft between two sections
  that touch there), the strip is split at that point into two fans: the
  one before ends at the point, the next starts from it, laid beside the
  first and turned about the point so that its corner there opens away from
  the first's. The pattern is one outline that passes through the point
  twice, touching itself there only; both fans are measured as any strip is
  and count in `edges` and `across`. The pattern is laid K t behind the
  faces: where the edges meet on the faces, the faces' points behind them
  are moved to one point by a shift shared out along each face, so the
  edges behind them stay smooth up to the point; the kernel's grid gives a
  fan's tip the surface's normal also where its side collapses to the point
  only within a rounding (the derivative across it is noise there). A
  meeting point inside one face is split only where a line of the face's
  grid across the strip runs through it; a line across shorter than 0.01 mm
  passes through the point, and two lines across that point more than a
  right angle apart pass on either side of it. Refused: edges that run
  together over a stretch (`the strip's edges meet along a stretch of it:
  …`), and edges that meet at a point inside one face that no line across
  the strip of that face's grid runs through (between two of its lines, or
  on a line that is not one of the strip's straight lines across), the face
  shown: `the face's edges meet at a point inside it that no line across
  the strip runs through: …; split the face at that point (…)`.

Code: `core/model/src/sheet/folded/triangulated.rs`. Tests:
`sheet/folded/triangulated_tests.rs` (a hole and a face cut out of a
cylinder; fans from one point and two fans meeting midway, their edges
against the faces' within the stated deviation; the transition's deviation
stepped from 24 to 128 triangles; a square-to-round of four planes and four
cones, the planes as the kernel gives them, laid flat in one strip; a strip
of a face cut out of its surface and an ordinary face, its outline joined;
`rails_meeting_inside_a_face_between_its_rungs_are_found`: one face whose
edges cross between two lines across, on a line that is no rung, on a rung,
seen either way along, the fans meeting at their ends not),
`geometry.sheet_face_grid`, the CLI fixture `sheet_convert_triangulated` (a
transition with a round hole through two faces; a duct tapered from a
rectangle with one rounded corner, its four planes and a cone in one strip;
a fan from one point and two fans meeting midway, made by a surface loft
between sections that meet at a point or at an inner joint of each,
thickened 2 mm, -2 mm and 2 mm symmetric, converted by triangulation,
`edges` under 0.5 mm; the square-to-round above, its Flat Pattern without
diagnostics and its DXF with the folds).

### Queries > sheet_bodies

Every sheet-metal body at the marker, for the browser's Sheet Metal folder:
`body`, `name`, `status`, `reason` (for a sheet a feature took away, which
feature and why, in words, as a sheet feature on the body is refused; else
null), `rules` and `rules_name`, the resolved `thickness`,
`bend_radius`, `allowance` (the rules' allowance method's type, such as
`k_factor`, `bend_table` or `equation`), `k_factor` (null for a method other
than a K-factor), `process` and `kerf`, the numbers of `panels`, `bends` and
`open` bends, and `flat_pattern`: null without a Flat Pattern item, else its
`status` (with `area` and `bends` when valid, `diagnostics` otherwise: the
reason in words, as [`flat_pattern`](#flat_pattern) gives it), `shown`,
`stationary`, `reference_side` and `face` (the face picked as the Fixed Face
on a lofted flange or a contour roll, else null). For a sheet laid flat by triangulation
([`sheet_convert`](#sheet_convert) with `development` `triangulated`) it gives
the Flat Pattern's `approximation` (`method`, `triangles`, `edges`, `across`,
`seam`, `holes`) without the `folds`. The browser's rules row names the
allowance method ("bend table", "unfold equation"). It is an MCP read-only
query.

### Queries > sheet_flange_corners

`edges` are the boundaries as the definition gives them (`boundary`, then
`boundaries`), on the sheet at the timeline marker. The answer is `{"body":
…, "corners": [{"edges": [0, 1], "at": [x, y, z]}, …]}`: each pair of the
edges that meet, by their indices, and the corner's point (the middle of
the two ends on the front surface; across a recorded corner gap, where the
two edges' lines come closest). Edges that meet none of the others have no
corner, nor have edges of one face that run on from each other in one
line: their run is one edge, named by its first index, and
its ends meet the others; more than two edges at one corner are refused in words (`More than
two of the flange's edges meet at one corner; …`). The panel takes a picked
corner (an edge or a vertex) as the corner nearest the pick. Tests:
`cli.sheet_flange_edges_existing`, the model's `sheet_edges_tests.rs` (the
corners found).

### Queries > flat_pattern

A valid answer also has:

- `approximation`, for a sheet laid flat by triangulation
  ([sheet_convert](#sheet_convert) with `development` `triangulated`):
  `method` (`triangulation`), `triangles`, `edges` (the largest difference, mm,
  of a length along the pattern's edges from the faces'), `across` (of a
  length across it: the faces' lines between the edges, the straight lines
  between them, the diagonals not laid), `seam` (opened at a seam), `holes`
  (the number of holes laid out) and `folds` (`start`, `end` in flat
  coordinates and `angle` in degrees, positive folded towards the side seen:
  where two triangles meet at 0.01° or more; kept only where there is
  material). A pattern split where its strip's edges meet is two fans touching
  at a point: the Flat Pattern builds a blank of each fan and shows them
  together, and its `area` and `volume` are both fans'.

### Sheet process profiles > sheet_bump_bend

Bump Bending makes a smooth turn on a press brake as a series of small
bends (hits), every bend line straight and parallel across the whole width
of one continuous sheet. The
designer gives the turn wanted; MitCad works out the number of hits, each
hit's angle, the bend lines' places and spacing, the flats between them
and the developed lengths. The target is one of two sources, kept as a
live reference (an edit of it rebuilds the hits):

| Field | Meaning |
|---|---|
| `body`, `bend` | An existing bend's sheet body and the bend (`{feature, slot}`). |
| `rules`, `sketch`, `curves`, `width`, `side`, `reverse` | A profile's rules, sketch, curves (in the order the chain runs: the first runs away from the second), the sheet's extent along the sketch normal, the material's side (`right`, default; `left`; `center`) and the width against the normal. |
| `tooling_radius` | **Tooling Radius**: every hit's inside radius; none: the rules' bend radius. |
| `min_radius` | **Minimum Inside Radius**: the smallest the tooling makes; a Tooling Radius below it is refused. |
| `count` | Manual: the **Number of Bends** of each turn, a whole number from 1 to 1000; none: Automatic. |
| `max_angle` | Automatic: the **Maximum Angle per Bend**, above 0 and below 180 degrees. |
| `deviation` | **Maximum Deviation** of the formed inside profile from the target's, mm; none: 0.5. |
| `compare` | Keeps the target's and the formed inside sections as two polylines (the [feature_inputs](core.md#feature-inputs) query's `edges`), shown while the feature is selected or hovered on the timeline. Off by default. |

### Mount Component on a flat face > Where it lies

- **`measure_from`** `{edge, reference}` with any of them: another straight
  edge to measure from. The component stays where the other fields put it,
  with its turn, and `edge` takes the place of `edge1` (`reference` 1) or
  `edge2` (2), the distances measured anew; without `reference` that of the
  one it runs with most nearly. An edge parallel to the reference that would
  stay is measured beside the one it replaces. A component on the face's
  middle, a round face's center or existing holes gets the two straight
  edges nearest to it first. The preview's `on_face` gives the new `edges`,
  `distances` and `fields` to send; `build_mount` takes it too and keeps
  only what came of it.

### Mount Component on a flat face > The preview's `on_face`

`on_face` is null on a profile's side, else, in the design's coordinates:

- `measured_from`: `edges`, `middle`, `circle` or `existing`;

- `edges` `[{geometry, ends}]`, `distances` (mm) and `ways` (the unit
  directions in which the distances grow; null on existing holes);

## Views

- `style`: `{"hidden_lines", "tangent_edges", "shaded", "polygonal",
  "edges"}`. A view other than a base view takes its parent's when left
  out, except an isometric view's Hidden Edges, which start off
  ([Lines of a view](#lines-of-a-view)); a section view shows no hidden
  edges. `shaded` fills the faces under the lines from the kernel's
  triangles, each body in its display colour (a face with an appearance
  of its own in that one's, a body without an appearance in the neutral
  body colour), lit smoothly across curved faces; `edges` (true unless
  given) false leaves a shaded view's lines out
  ([Shaded drawing views](#shaded-drawing-views)). `polygonal` projects a
  triangulation, as every view of bodies with free-form faces or many
  B-spline edges is projected anyway (`export_drawing`'s `exact`,
  [Exporting drawings](#exporting-drawings)).

### Views > Linked drawing views

A linked view whose view in its design is shaded with `edges` false
shows its faces alone on the sheet, in the PDF, the SVG and the print, as
there; DXF and DWG write its strokes as for a view of the design's own
bodies ([Shaded drawing views](#shaded-drawing-views)).

## Line styles in drawing views

| Command | Fields | Result |
|---|---|---|
| `edit_drawing_line` | `drawing`, `view`; what: `body`, `occurrence`, `edge` (as a pick names them: an edge of a body by its topological name, a body alone, or an `occurrence` alone: every body it and its occurrences place), or `at` (a sheet point on the view: the edge a click there picks, `drawing_pick`'s `"want": "edge"`) with `of` (`edge` (default), `body`, `component`: the occurrence that places the picked body); `width` (`thin`, `thick`, `extra_thick`) and `pattern` (`continuous`, `dashed`, `chain`, `phantom`), `shown` (false: its lines left out of the view) and `color` (`auto`, `red`, `yellow`, `green`, `cyan`, `blue`, `magenta`, `gray`), one or more (a new choice starts as its lines are drawn: as its body's or occurrence's choice, else wide, continuous, the sheet's ink and shown; an existing one keeps what is not given); or `reset: true` (of a body or an occurrence it also draws again the lines of its edges left out); instead of `at` or the names, `edges`: several edges, each `{"body", "occurrence", "edge"}`, given the same choice | `drawing`, `view`, `line` (the choice as kept, null after a reset), with `edges` `lines` (each one's); one undo step `Edit line in view 1 of Drawing1` or `Reset line in view 1 of Drawing1` (`Edit lines …`, `Reset lines …` with `edges`; `Hide edge …`, `Show edge …` when edges are given `shown` alone: [Hide one edge of a view](#hide-one-edge-of-a-view)); a reset of what has no choice changes nothing |

Refused: `at` together with `body`, `occurrence` or `edge`; `of` without
`at`; no edge at `at`; `of` `component` for a body in no component of
the view; an edge without its body; neither a body nor an occurrence; a
body, occurrence or edge the view does not show or the body has not; no
width, pattern, color or `shown` (and no reset); any of them with
`reset`; a color that is not one of those listed; `edges` together with
`at`, `of`, `body`, `occurrence` or `edge`; a cut sheet.

### Shaded drawing views > Shaded views without their edges

A view's style takes `edges` (Edges in the application): whether a shaded
view draws its projected model strokes over its faces. It is true unless
given, and written in the file only when false, so a file without it
reads with it on.

- **Where it applies.** Only where the view is shaded
  (`ViewStyle::draws_edges`): an unshaded view, and a cross-section, which
  is never shaded, draw their lines whatever `edges` says. A detail and
  the views that take their parent's style take its `edges` with the rest
  of it.

- **What stays.** The projection is made with the style's `hidden_lines`
  and `tangent_edges` (kept as they were set) whatever `edges` says: the
  view's box, its picks and its annotations' references to its edges do
  not depend on it. `edges` true again draws the strokes.

- **DXF and DWG.** `export_drawing` to `.dxf` or `.dwg`, which hold no
  shading, writes the strokes in the view's line work as with `edges` on
  (`Composed::kept_strokes`, `Composed::line_work_sheet`).

A view of a linked design's drawing placed on a sheet
([Linked drawing views](#linked-drawing-views)) whose view in that design
is shaded with `edges` false shows its faces alone on the sheet, in the
PDF, the SVG and the print, as there; `export_drawing` to `.dxf` or
`.dwg` writes its projected strokes in the line work as with `edges` on,
as for a view of the design's own bodies. The linked design's sheet keeps
the strokes it left off (`Composed::kept_strokes`); they travel with what
is drawn there (`LinkedDrawn::kept_strokes`), move with the view to its
place under its group's id `L<id>` (`placed_kept_strokes`) and join the
sheet's own, which `Composed::line_work_sheet` puts back for the two
formats. A Base View of this design that shows a linked component is
drawn as the design's own views are.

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
`tools/cli/drawing-sheet-picks-reported-test.py`
(`cli.drawing_sheet_picks_reported`: a reported U-shaped support rebuilt
over MCP, 3 mm, a `sheet_face` of lines, arcs, circles, rounded slots and
a free-form cut-out folded twice at 105 degrees, with a mirrored copy
beside it, its front, top, right and Flat Pattern views at 1:7.5: holes'
diameters, slot ends' and a bend arc's radii and the angle of a base edge
and a flange edge on the support and on the copy, each click worked out
from the `edges` and `flat_pattern` answers; where an edge lies exactly
behind another, as a hole's bottom rim behind its top one or a flange's
far edge behind its near one, the near one is picked, with hidden lines
off and on; the free-form edge is not picked for an angle and an angle on
it is refused; every dimension the same after saving and opening again,
the angles following an edit of both folds to 100 degrees with the picks'
names kept).

## Hidden lines and center marks

A view can leave out single lines, the lines of a body or of a
component's bodies, and single automatic centre marks and centrelines
(in a knurled or busy area, a few centrelines among many),
and draw lines in a color of their own; several edges take one choice at
once. These are the view's [line styles](#line-styles-in-drawing-views),
kept by the model's names, so they follow the model; no layers. Lines
are left out, colored and edited several at once with `edit_drawing_line`'s
`shown`, `color` and `edges`
([Line styles in drawing views](#line-styles-in-drawing-views)).

- **Several edges.** `edges` gives each listed edge the same fields in
  one undo step (`Edit lines in view 1 of Drawing1`); with `reset`, each
  choice goes.

## Hide one edge of a view

An edge given `shown` alone in `edit_drawing_line` is left out of one view,
or drawn there again, and nothing else of its lines is chosen (the
application's Hide Edge and Show Edge…):

- **Undo steps.** `Hide edge in view 1 of Drawing1`, `Show edge in view 1 of
  Drawing1`; for two or more `edges` `Hide edges …` and `Show edges …`.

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

#### Annotations on drawing views > Picks on drawing views > What a click picks

Code: `core/model-api/src/drawing_annotations.rs` (`pick_at_from`,
`pickable`, `candidates_and_outlines`, `extreme_candidates`,
`ClickDrawn`, `Undrawn`, `round_face_pick`, `PickQuery`,
`DrawingAnnotationsLocal::pick_choices`, `same_choice`, `resolve_found`,
`resolve_drawn`, `seen_edge`), `drawing_annotations/` (`detail_cuts.rs`,
`line_ends.rs`, `edge_crossings.rs`, `tangents.rs`, `cross_holes.rs`, `round_cuts.rs`,
`thread_picks.rs`, `pick_cache.rs`), `core/model-api/src/drawing_silhouettes.rs`,
`core/model-api/src/face_lists.rs`, `core/model/src/drawing/annotate_def.rs`
(`ViewPick`, `PickPoint`, `EdgeCrossing`, `Want`). Tests in
`core/model-tests/drawing-views/src/`: `click_drawn_tests.rs`,
`click_hidden_tests.rs`, `pick_list_tests.rs`, `tangent_tests.rs`,
`silhouette_tests.rs`, `detail_cut_tests.rs`, `edge_crossing_tests.rs`,
`cross_hole_tests.rs`, `fillet_radius_tests.rs`,
`edge_on_corner_7653_tests.rs`, `round_corner_7745_tests.rs`,
`sheet_pick_tests.rs`,
`chosen_dimension_tests.rs` (`a_click_on_a_rounded_tubes_long_line_dimensions_its_length`,
`a_corner_is_dimensioned_to_a_centre_marks_line`,
`the_corners_of_a_view_are_its_visible_edge_ends`), `pick_tests.rs`,
`pick_reuse_4888_tests.rs`, `extension_crossing_tests.rs`,
`center_end_tests.rs`; `core/model-tests/drawing/src/view_sketch_follow_tests.rs`
(`a_drawn_items_snap_takes_circles_quadrants_which_it_follows`);
`tools/cli/drawing-sheet-picks-reported-test.py`
(`cli.drawing_sheet_picks_reported`: a folded support's holes, slots and
bend arcs and the angle of two flanges by clicks worked out from the
`edges` and `flat_pattern` answers), `tools/cli/drawing-edge-crossing-reported-test.py`
(`cli.drawing_edge_crossing_reported`), `cli.drawing_pick_reuse_reported`,
`tools/cli/drawing-round-corner-reported-test.py`
(`cli.drawing_round_corner_reported`).

## Text styles and custom tables on drawings

Code: `core/model-leaves/src/drawing/text_style.rs` (`TextStyle`),
`core/model-leaves/src/drawing/custom_table_def.rs` (`CustomTable`,
`TableChange`, `CellEdit`), `SheetNote::style`, `SheetNote::table`,
`ViewAnnotation::style`, `SketchItem::Text`'s `style`,
`TemplateField::style` and `label_style`;
`core/model-drawing/src/sheet.rs` (`TextFace`, `face_of`,
`Group::text_in_style`, `style_texts`, `text_width_in`),
`custom_table.rs` (`lay_out`, `edges`, `cell_at`), `pdf.rs`
(`LATIN_FACES`), `svg.rs`, `dxf.rs`; `core/dxf/src/fonts.rs`
(`TextStyle::of_text`), `core/dxf/src/types.rs` (`TextFace`);
`core/model-api/src/drawing_annotations.rs`
(`CustomTableEdit`). Tests:
`core/model-drawing/src/text_style_5430_tests.rs` (the underline's
place on every anchor and angle, bold widths, a leader note's and a
sheet text's style, the PDF's fonts, the SVG's attributes, the DXF's and
the DWG's text styles, the reporter's table laid out),
`core/model-leaves/src/drawing/custom_table_def.rs` and `text_style.rs` (rows
and columns added and removed, a cell's own alignment, the file form),
`core/model-tests/drawing/src/text_style_5430_tests.rs` (a text's and a
title block field's styles drawn, edited, undone, saved and read, refused
on a line, exported to PDF, SVG and DXF; the reporter's 2 x 2 table built,
grown and shrunk, sized, filled, right-aligned and bold, moved, refusals,
saved and read, exported). The application:
[app/COMMANDS.md](../../../../app/COMMANDS.md#drawing-bold-italic-underline-and-custom-table-mitcad5430).

#### Import and export > FreeCAD import (.FCStd) > FreeCAD history

| FreeCAD | MitCad | Readings tried |
|---|---|---|
| Pad, Pocket | `extrude` join / cut (the Body's first solid: `new_body`; participants the Body's bodies) on the profile sketch's material regions; Length → `distance`, ThroughAll → `through_all`, UpToFirst / UpToLast → `to_object` body (`through` for the last), UpToFace → `to_object` face or plane, UpToShape (1.0) → `to_object` of its one face or plane, of a whole object's body, or without shapes of the Body's body; `Offset` → `offset`; Midplane / SideType Symmetric → `symmetric` (`full_length`), TwoLengths / SideType Two sides → `two_sides` (1.1's `Type2`); TaperAngle(2) → `taper`; a custom direction (`UseCustomVector`, `ReferenceAxis`: FreeCAD's `Direction`) along the normal; off the normal → `extrude` with that `direction` (the lengths along it: FreeCAD's over the cosine with `AlongSketchNormal`; one length, two or symmetric; TaperAngle(2) → `taper`, grown in the profile's plane) | the regions inside an even number of wires (1.1), else the outer ones with their holes (1.0); the pocket against the normal (`Reversed` turns it), else the other way; the taper's and the offset's signs |
| Revolution, Groove | `revolve` join / cut; the axis: a sketch's H or V axis (its axis line), `Axis<n>` (its n-th construction line), `Edge<n>` (that line), an origin axis, a datum line, a straight edge; 360° → `full`, Midplane → `symmetric` (half each way), TwoAngles → `two_sides`, UpToFace, UpToShape (one face, a plane, a body) and UpToFirst → `to_object`, UpToLast → `to_object` of the Body's body `through` it (FreeCAD has computed none), a groove's ThroughAll → `full` | the angle's sign; up to an object also about FreeCAD's axis (`Base`, `Axis`) either way; a groove of another type also by its angle (FreeCAD 1.0's grooves read only Angle, Midplane and Reversed) |
| Fillet | `fillet`, constant radius, on the edges and faces (an edge FreeCAD merged: MitCad's pieces along it, by the two faces each lies between where every edge between them is a piece); `UseAllEdges` → a set of `all_edges` (every edge of the body when the fillet is computed, so edges a sketch edit adds are rounded too) | |
| Chamfer | `chamfer` `equal_distance`, `two_distances` (Size, Size2), `distance_angle` (Size, Angle); edges as for Fillet (`UseAllEdges` → `all_edges`) | `flip` both ways |
| Hole | `hole` at the profile sketch's circles' and arcs' centres (`sketch_points`), Diameter, depth (DrillForDepth taken off) or through all, flat or angled point, counterbore, countersink, counterdrill, Tapered → `taper` (90° less TaperedAngle; FreeCAD's drill point is as high as the straight hole's: the tip angle from the wall's end that gives it); a cosmetic ISO metric, Unified (UNC, UNF, UNEF: `1/4-20 UNC`), Whitworth (BSW, BSF: `1/4-20 BSW`; BSP: `G 1/4`), NPT (`1/4-18 NPT`) or tyre valve (ISOTyre, `5V1`) thread over the hole's depth → a cosmetic `thread` on the walls (the size from the version's list for the thread type, `ThreadSize[ISOMetricProfile]` in `data/enums.json`; the hole keeps FreeCAD's diameter), other threads left out (`partial`); a modelled ISO metric or Unified thread → first as a groove cut along a helix: per hole a fixed `construction_plane` through the axis, a `sketch` of the groove's section (60° flanks, the root P/8 wide at the major diameter plus the class's clearance; 1.1's quadrilateral, the older hexagon) and a `helix` cutting it from a pitch above the top as deep as FreeCAD's thread runs (through all: two pitches past the body), then the `hole`; then a modelled `thread` (MitCad's basic profile cut from FreeCAD's bore); both stay 1.3e-6 to 2e-6 (the groove) off FreeCAD's thread, so these fall back; NPT ones and those FreeCAD did not model fall back at once, Whitworth ones (MitCad's 55° profile with flat crests and roots) and tyre valve ones (FreeCAD rounds their crests) after the thread is tried | `flip` both ways |
| Mirrored, LinearPattern, PolarPattern | `mirror`, `rectangular_pattern` (1.1's second direction too), `circular_pattern` of the originals' MitCad features (`identical`), or of the body (TransformMode whole shape: `combine`, the copies joined to it; of a Body of several solids also `combine_any`, each copy joined to every body it touches); planes and axes as above (a sketch's V axis as a mirror plane: the plane through it along the normal); extent or spacing | the distance's or angle's sign |
| MultiTransform | of the originals' features: one transformation as that feature; two LinearPatterns → one `rectangular_pattern` of two directions; two Mirrored → both `mirror`s, a `construction_axis` where their planes meet (`two_planes`) and a `circular_pattern` of 2 about it (the half turn); otherwise (any sequence of Mirrored, LinearPattern and PolarPattern) each transformation a `mirror` or pattern of the one before (patterns of patterns). A Scaled transformation: first (or alone) → a `scale_pattern` of the originals (Occurrences, Factor), the transformations after it patterns of it; after others → the `scale` (Factor) of the pattern or mirror before it, with `scale_groups` (Occurrences) unless it has as many elements: FreeCAD scales the copies before it in that many runs, each about its own centre; more runs than that one's elements → the same scale counted over all the copies before it (`scale_copies`) on that one and on the patterns before it (after two LinearPatterns also one `rectangular_pattern` of two directions with `scale`); several Scaled transformations → their scales on the patterns before each (`scales` where one scales already), the factors multiplying. FreeCAD 1.0 and 1.1 leave out every copy but the original whose factor is 1 once a Scaled transformation follows others (0.21 keeps them; measured): those readings, first for 1.0 and 1.1, give each pattern the `skipped_copies` of its own such copies (the patterns after it still copy them). Of the whole body (TransformMode whole shape, 1.0 and 1.1) → the first transformation a `mirror` or pattern of the body, each next one of the one before (a pattern of patterns of the body: the body as it was at every product of the elements, FreeCAD's product of the transformations), all with `combine`; Scaled ones there as above (`scale_pattern` of the body first; scales, runs and `skipped_copies` of the body's copies), with `scale_center` the Body's origin (FreeCAD's centre in body mode, carried with each copy). Its transformations are no features of their own | the signs of the directions |
| Scaled (alone, not in a MultiTransform) | `scale_pattern` of the originals' features (Occurrences, Factor) | |
| Boolean | `combine` join / cut / intersect of the Body's body with the other Bodies' bodies | |
| Draft | `draft` of the faces about the neutral plane (a pull direction taken as its normal) | `flip`, the angle's sign |
| Thickness | `shell` (Skin; Pipe and RectoVerso as Skin, which FreeCAD's solids give) | inside or outside, rounded |
| AdditiveLoft, SubtractiveLoft | `loft` of the profile and section sketches' regions or planar faces of bodies (`face` sections), Ruled, Closed | |
| AdditivePipe, SubtractivePipe | `sweep` along the spine sketch's edges, Standard → `perpendicular`, Fixed → `parallel`, Frenet → `frame` `frenet`, Auxiliary → `frame` `auxiliary` along the auxiliary spine sketch's edges (`curvilinear` from AuxilleryCurvelinear, 1.1: AuxiliaryCurvilinear; the spine AuxillerySpine, 1.1: AuxiliarySpine), Binormal → `frame` `constant_binormal`, FreeCAD's `Binormal` turned by the pipe's Placement; with sections (Transformation Multisection) → `loft` of the profile and the sections with the spine as its `centerline` and the mode's `frame`, the Fixed mode a `loft` with `orientation` `parallel`; a profile that is a planar face of a body → the sweep's `profile_face`, a section that is one → a `face` section | Frenet also as Standard |
| AdditiveHelix, SubtractiveHelix | `helix` of the profile's regions about the reference axis: the pitch and the turns as the Mode gives them (Height / Pitch, Height / Turns), LeftHanded → `left_handed`, Reversed → `flip`; a cone's angle → `growth` `Pitch * tan(Angle)`, height-turns-growth's Growth → `growth`, both with `"construction": "freecad"` (`"freecad_0_21"` in files FreeCAD 0.21 or older saved); a subtraction outside the profile (Outside) → `intersect` | the hand and the direction both ways |
| Additive / Subtractive Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | `box`, `cylinder`, `sphere`, `torus` on a fixed plane at the placement; a cone and parts of a turn (Cylinder's and Cone's Angle, Sphere's latitudes and Angle3, Torus's section sector and Angle3): a section in a fixed plane through the axis turned about it (a construction plane, a sketch and a `revolve`); a prism: its polygon `extrude`d from a sketch on a fixed plane; skewed (FirstAngle, SecondAngle; a cylinder too) → `sweep` along the skew, `parallel`; a wedge: a ruled `loft` from its rectangle at Ymin to the one at Ymax (or a point); an ellipsoid: a `sphere` of Radius2 at the origin (a part of one: its section in the XZ plane turned about the z axis, Angle1 to Angle2 and Angle3 round), `scale` non-uniform (Radius3 / Radius2, Radius1 / Radius2), `move` to the placement and `combine` with the Body's body | |
| Plane, Line, Point (datums) | `construction_plane` (`offset` from an origin plane or a planar face when attached flat with only a normal offset; attached flat to an origin plane and turned a quarter or not at all, `offset` from the origin plane parallel to it by the offset's coordinate along its normal; turned about a line in its support's plane through its origin (its x or y axis or between) by a bound angle, `angle` from the support about that line; else `fixed`), `construction_axis`, `construction_point` (`fixed` at the placement); coordinate systems are skipped | |
| Part Box, Cylinder, Sphere, Torus, Cone, Prism, Wedge, Ellipsoid | the primitives as above, new bodies | |
| Part Extrusion of a sketch | `extrude` new body: LengthFwd (else, when LengthRev is zero too, the direction's length), LengthRev → `two_sides` (alone: one side against the direction), Symmetric, Reversed, TaperAngle(Rev); along the normal or a custom direction along it; a custom direction or an edge's (DirMode Custom, Edge: `Dir`) off the normal → `extrude` with that `direction` (the lengths along it, the tapers too); into faces (Solid off) → a surface `extrude` (`surface`, `curves`: the sketch's curves that are not construction), off the normal along the `direction`, tapered a surface `extrude` of the regions | the direction, the taper's sign |
| Part Extrusion of another object's faces | per face of the base's bodies (all of them; where another object uses the base too, the copy of its first body and its others) an `extrude` new body with `profile_face`, the lengths and TaperAngle(Rev) as above, along the face's normal, or off it along `Dir` with `direction` (a curved face only so, untapered; Solid on or off: a solid either way), then a base feature without bodies that removes the faces' bodies | the direction, the taper's sign |
| Part Extrusion of an object's edges | an object without faces that only Part extrusions use (a Part Circle, RegularPolygon, Polygon or Line, a Draft wire; any type the import has no translation of) is `included`; each extrusion makes a `construction_plane` (`fixed`: the object's placement where its edges lie in it, else the plane through its straight edge and `Dir`) and a `sketch` of the edges as fixed geometry on it, extruded as a sketch is (Solid on: its material regions, any number of loops; off: a surface extrusion of its curves); edges in no one plane (Solid off) → per plane they lie in a fixed plane, a sketch and a surface `extrude` of its curves along `Dir` (`direction`); a helix (a Part Helix from its Pitch, Height, Radius, LocalCoord, or one helix edge; Solid off) → a fixed plane, a sketch of a line from the helix's start along `Dir` and a surface `sweep` of it along a fixed `helix` path, `parallel`; a conical Part Helix, a helix among other edges, a spline in no plane (Solid off) → the walls of the planar edges as above and per curve in no plane such a sweep along its own fixed `helix` or `fixed_curves` path (the stored curve; a conical Part Helix its stored curves); `partial` (the object's own sizes are not carried over); what FreeCAD fails itself (a curved face, a helix or non-planar edges along the base's normal, tapered, or with Solid on) falls back with that reason | as for a sketch |
| Part Face of sketches | `patch` of each sketch's regions inside an even number of wires (FaceMakerClass Bullseye, Cheese, Extrusion; Simple where no wire lies in another; of nested wires a face filling each wire: a region without holes patched, one with holes patched, its outer opening patched (`boundary`) and the region's patch removed) | |
| Part Revolution of a sketch | `revolve` new body about a fixed axis (Base, Axis); 360° → `full`, Symmetric | the angle's sign |
| Part Sweep of sketches along a sketch | new body: one section → `sweep` along the spine's edges, several → `loft` with the spine as its `centerline`; Frenet → `frame` `frenet`; Solid off → `surface` | Frenet also at right angles to the spine |
| Part Sweep along or of other objects | a cylindrical Part Helix spine → a fixed `helix` path (Pitch, Height, Radius, LocalCoord, the placement); edges of an object with a body → the body's `edges`; edges of an object without one → one straight edge a fixed line, else a `construction_plane` (`fixed`) and a `sketch` of the edges as fixed geometry, the path its curves; a section of an object's closed planar edges → such a sketch's region, of one vertex → a fixed `point` section; the objects of edges or a vertex only Part extrusions and sweeps use are `included`; `partial` | as for sketches |
| Part Sweep, the remaining inputs | a conical Part Helix spine (Angle) → its stored curves as a `fixed_curves` path; edges in no plane of an object without a body → a `fixed_curves` path; one section of an open planar wire → a surface `sweep` of its fixed sketch's `curves`, of a wire in no plane → a surface `sweep` of `fixed_curves` (neither has caps); spines and sections of PartDesign features' results → their Body's body's `edges` and faces (the Body replayed for them); the spine and sections make no copy of a body and use none up; several sections of open wires or wires in no plane, and a section of several wires, fall back with that reason | as for sketches |
| Pad, Pocket, Revolution, Groove of several faces (`AllowMultiFace`) | one `extrude` or `revolve` per face (`profile_face`), the first with the feature's operation, the others joined to it (named " (face 2)", …), as many as there are | as for one face |
| Part Cut, Fuse, MultiFuse, Common, MultiCommon | `combine` (the first operand the target) | |
| Part Fillet, Chamfer | `fillet` / `chamfer` of the edge list: a fillet's edges of one radius a `constant` set, each edge of two radii a `variable` set of its own from the first radius at the vertex where FreeCAD's edge starts (`start_vertex`) to the second; unequal chamfer sizes `two_distances` | `flip` both ways; a fillet edge without a start vertex here (closed) its radii either way |
| Part Mirroring | `mirror` of the source's body (plane Base, Normal or 1.0's MirrorPlane), then a base feature without bodies that removes the source's body | |
| others (binders, Draft objects, plain shapes, …) | a base feature of the stored shape (scripted objects and plain shapes: `fallback_group` `no_counterpart`) | |

#### Import and export > FreeCAD import (.FCStd) > The FreeCAD import's result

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

#### CAM: an operation's fields > Automatic Bottom in milling > Auto Bottom of a contour on picked edges

A milling Contour with side `inside` or `outside`, every input of kind
`edges` (closed outlines or open ones), an empty `depths.bottom` and
`auto_bottom_from_selection: true` resolves its Bottom from the opening
beside the edges, the same in `cam_generate`, the toolpath queries,
`cam_auto_bottom` and `cam_operation_auto` (one function):

- The outlines are looked at in several places along each piece (one per
  5 mm, 3 to 12 a piece; the middle of each piece only when the outlines
  have more than 64 pieces). At each place a vertical line 0.05 mm to
  either side of the outline, from 0.05 mm above the edge down to below
  the stock, is crossed with every picked body, each placed by its
  occurrence in the setup's work coordinates (a placement that is not a
  rigid motion or a mirror is refused). A side is the part when it starts
  in material or meets it within 0.05 mm of the edge's height; else it is
  open, with the first material it meets as its floor, or none (through).

- One side open: its floor, which must be met at the same height 0.15 mm
  from the edge too (level; a fillet or slope at the wall's foot is
  refused), gives `picked_floor`; an opening through gives the stock's
  bottom, `stock_cutout`. The open side must be the one the contour cuts
  (inside the outline for `inside`, outside for `outside`), else "The
  opening beside the picked edges is on the other side of the contour.
  Choose the other side, or set Bottom explicitly for this selection."

- The part on both sides (the lower edge of a wall, on a floor): the
  edge's own height, `picked_floor`.

- Every place must give the same depth (within 1e-6 mm), below the cut's
  top and not below the stock's bottom; the source is `stock_cutout` when
  all places cut through, else `picked_floor`. Otherwise, and when both
  sides are open: "Auto Bottom finds no single depth under the picked
  edges. Set Bottom explicitly for this selection."

- An open outline (one edge or an open chain) has no inside: cut
  `outside`, the tool runs on its side away from the part, the opening's,
  and takes the depth there; cut `inside`, it runs on the part's side and
  is refused with the other-side message. Each outline is checked on the
  side it is cut on, a flipped one (`flipped_outlines`) on its flipped
  side; a lone outline's own side decides, so a flipped exterior is no
  cut-out.

- On the Line, faces, sketch picks and mixed picks follow the general
  rules above; an explicit Bottom, the Drill's rule and saved operations
  without `auto_bottom_from_selection` are not affected.

### CAM: an operation's fields > Select Chain: the outline of an edge

With `any_height`, `across` (left out when there are none) names those of
`edges` that lead down a wall and up again, straight across a bay for one,
where another way between the same ends stays nearer their height and
encloses something else seen from above. They are taken all the same: the
caller says so. Only a leaning wall gives such a way: an upright edge has no
length seen from above and is in none, so a bay with upright walls is gone
round. The query stops when its job is canceled.

## CAM: 2D Chamfer

**Along a sloped edge chain.** A 2D Chamfer's `edges` inputs may chain
into an outline whose height varies along it (a wall's top edge up a
ramp): the chamfer mill runs beside it at every point at that point's
height, the chamfer as wide across the edge as asked (docs/cam.md
"Operations", "Along a sloped edge chain"). The operation's fields are
those of a level one, and `cam_generate`, `cam_toolpaths`,
`cam_simulate`, `cam_post` and `cam_contour_outlines` (the arrow at the
chain's height halfway along its longest segment) take it as they take a
level one.

## CAM: Deburr

- `edges`: what the `edges` inputs are: `picked` (left out) only those, every
  sharp edge without any; `all_but` every sharp edge but those.

- Inputs: `edges` and `body`, none for all of the setup's bodies.

## CAM: 3-axis operations

- **Inputs:** `{"kind": "body", "body", "occurrence"}` for each body
  machined (the setup's bodies when none is given), and faces or sketch
  profiles (`face`, `region`) as the **boundary**, the area the tool's
  center stays in (the stock's outline when none: for roughing and raster
  finishing; waterline finishing runs round everything). Edges too
  (`edges`), but for Horizontal Finishing: those of all the inputs
  together, whatever their heights, bound the areas they close seen from
  above ("The edges picked as the Boundary do not close seen from above:
  pick the edges still missing round the area, or use Select Chain on one
  of them." when they do not). Edges over each other, as the upper and the
  lower rim of an upright wall, are one. Picks that bound nothing, as
  upright edges alone, are refused ("The Boundary picked closes no area
  seen from above: pick the edges round it, or use Select Chain on one of
  them."): only none picked is the whole stock. Curves and points are
  refused for them, and
  bodies for the other kinds.

## Router Edge: `router_edge`

| Field | |
| --- | --- |
| `body`, `face` | the body and the planar face the router sits on |
| `edges` | edges of the face the bearing runs along ([along edges](#router-edge-along-edges)) |
| `path` | sketch curves (a path as Sweep's) the bit's centre follows, instead of `edges` ([along a path](#router-edge-along-a-path)) |
| `profile`, `diameter`, `radius`, `angle`, `length`, `quirk`, `bearing`, `tip_diameter`, `points` | the bit ([router bits](#router-bits)); `angle` is in radians (a value with its unit: `"14 deg"`), lengths in millimetres |
| `profile_sketch` | a custom profile drawn in a sketch instead of `points`: `{"sketch", "curves"}` ([a profile drawn in a sketch](#a-router-bits-profile-drawn-in-a-sketch)) |
| `depth` | how deep the cutter's lowest point goes below the face; left out: the profile's height, which is what a roundover, cove, ogee or bead is set to; a straight or dovetail bit's `length` is the depth when left out, and one of them is needed |
| `ends` | a path's ends: `through` (default: both run out through the body), `stopped` (both end with the bit's round), `stopped_start`, `stopped_end` |
| `cutter` | the tool the sizes were taken from, for the panel only ([a feature's cutter](#a-features-cutter)) |

### Router Edge: `router_edge` > Router Edge's face names, preview and refusals

- **Refused** with the reason: both `edges` and `path`, or neither;
  `ends` with edges ("only a path's cut has stopped ends"); points with
  another profile than `custom`; a bit the sizes do not make
  ([above](#router-bits)); a cut deeper than the bit's cutting length
  ("the cut is deeper than the router bit's cutting length"); a face that
  is not planar; an edge that is neither straight nor round in a plane
  parallel to the face, or not on it; a round edge tighter than the
  profile is wide, a round inside edge tighter than the bearing; an
  inside corner the bearing cannot reach into (the moved-out edges do not
  cross: "the router bit's bearing cannot reach into an inside corner of
  the edges"); an edge between (or beside) inside corners too short for
  the bearing ("an edge beside an inside corner is too short for the
  router bit's bearing"); a free end against a side that is neither
  straight nor round ("Router Edge cannot stop the profile against a side
  that is neither straight nor round"); a path that is not lines and arcs
  parallel to the face or not joined end to end; a path curve tighter
  than the bit's radius; a profile drawn in a sketch that breaks the
  rules [above](#a-router-bits-profile-drawn-in-a-sketch).

## Dogbone: `dogbone`

- `edges`: inside corner edges, taken whatever their direction. Each must
  be straight and an inside corner: an edge that is not fails the feature
  with the reason (`edge E{F1:side0|F1:side1} is not an inside (concave)
  corner`, `edge E{F4:side0|F4:top} is not straight`).

- Neither `edges` nor `faces`: every straight inside corner edge of the
  body parallel to the tool axis. Picks that give no corner fail (`the
  body has no inside corner along the tool axis`).

## CAM: Trace

- Inputs: sketch `curves`, model `edges`, a `face`'s or `region`'s
  outlines, a whole `sketch` (its curves that are not construction, open
  ones too, and its texts), a whole sketch text (the region `r{t<n>}`) and a
  typed `text`, as a V-Carve's. Every line must be level in the work; each
  is cut from its own height.

### CAM: Helical Bore > A Helical Bore's holes and their bottoms

- Inputs: `point` inputs at a hole's wall (a cylindrical face), a circular
  edge or a sketch circle (`{"sketch": "F3", "curve": "c1"}`); also
  `edges` and `curves` that are whole circles, and a `face` or `region`
  whose outline is one circle. A hole is as wide as what is picked.

## Support Regions: support_regions

**Shown in the view.** The build keeps the outlines of the marked areas
(each state's apart, the borders between a marked triangle and one not
marked alike) as the feature's inputs: `feature_inputs` answers them as
`edges` (polylines in the body's component's coordinates), which the
view draws while the feature is selected or hovered on the timeline
([Feature inputs](core.md#feature-inputs)). A preview of the
feature answers them as `support_outlines` (the same polylines; only for
a Support Regions feature), which its panel draws while it is open.

## Infill Zones: infill_zones

**Shown in the view.** The build keeps contour lines of the zones as the
feature's inputs (`feature_inputs`, `edges`), of every zone but the first
when there are several (the first is most often the whole part); a preview
gives them as `support_outlines`. The timeline's entry has `infill_zones`
(`{body, densities}`).

### Panels in the cut list and wood grain > A panel's grain in the view and edge banding

**Edge banding.** `build_edit` takes `edge_banding` for a panel:

| Field | Value |
| --- | --- |
| `edges` | the banded edges: `width_1` and `width_2` along the panel's width (its design's x) at its lower and upper y, `height_1` and `height_2` along its height (y) at its lower and upper x; kept each once in this order |
| `thickness` | the band's thickness, mm, more than 0 and at most 10; 1 when left out |

### Image references > Trace Image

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

## Simulation: Show Mesh and the report

- **Show Mesh** (`simulation_mesh`): the outside of the session's mesh of
  the study, each boundary face of an element as four flat triangles of
  its own valued by the element's **radius ratio** (three times the
  inscribed sphere's radius over the circumscribed one's: 1 for a regular
  tetrahedron, near 0 for a flat one), undeformed, in the form
  `simulation_field` answers (`points`, `values`, `triangles`, `min`,
  `max`; `quantity` `element_quality`, no unit), with `edges` (the element
  edges on the outside, corner to mid-edge node to corner, two point
  indices each, every edge once), `worst` (the `worst` elements of the
  lowest radius ratio, 10 when left out, at most 100, worst first: `body`,
  `radius_ratio`, `min_dihedral` and `max_dihedral`, the interior angles
  between its faces in degrees, and `at`, its corners' middle in mm) and
  `mesh` (as `simulation_results` gives it, each body's checks after
  meshing). `solved: false` without results in the session; `current` as
  `simulation_results`'.

| Query | Fields | Result |
|---|---|---|
| `simulation_mesh` | `study`, `worst` (how many of the worst elements, 10 when left out, at most 100) | `study`, `solved`, `current`, `quantity` (`element_quality`), `unit`, `scale` (0), `min`, `max`, `points`, `values`, `triangles`, `edges`, `worst`, `mesh` |
| `simulation_report` | `study`, `units` (`metric` or `inch`), `probes` (points, mm), `pictures` (`{title, src}`) | `study`, `solved`, `current`, `title`, `html` |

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
