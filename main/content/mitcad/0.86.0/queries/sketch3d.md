{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch3d",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sketch3d.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sketch3d.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

## Native reference text

3D sketches: `spatial_sketch` and `sketch3d`

| Query | Fields | Result |
|---|---|---|
| `sketch3d` | `uid`; `path` (optional: {`curves`, `chain`, `reversed`}, mitcad#1527) | `uid`, `name`, `type` (`spatial_sketch`), `support`, `frame` {`origin`, `x_axis`, `y_axis`, `normal`} (null when the support was not found), `points` [{`id`, `at` (local, solved), `position` (component), `determined`, `on_sketch_plane`}], `curves` (as in the definition, with `plane_bound`, `determined` and `geometry`: a line's `start`, `end`, `length`; an arc's or circle's `normal`, `radius` and an arc's `sweep` and `length`; a spline's `degree`, `knots`, `weights`, `control_points`, and an open fit-point spline's `end_tangents` [start, end] (C'(t), where its tangent handles are, mitcad#1526); a reference curve's, as found from its source before the solve, also when it failed: `kind` `line` (`start`, `end`), `conic` (`center`, `normal`, `x_axis`, `major`, `minor`, `start`, `end`, `closed`), `bspline` (`degree`, `poles`, `weights`, `knots`) or `helix` (`center`, `axis`, `x_axis`, `radius`, `pitch`, `start`, `end`), local coordinates, mitcad#1524), `constraints` (as in the definition, with `in_plane`, a tangency's solved `sense`, an attachment's `target` as found before the solve, `redundant`), `dimensions` (as in the definition with `value` the parameter's name, `driven`, `expression`, `measured`, `in_plane`, `redundant`), `references` (the linked reference records, see "Linked references" below), `chains` (the chains chain selection finds, see "Pipe and Sweep along 3D sketch curves" below), `evaluated`, `status` {`dof`, `fully_constrained`, `determined` {`points`, `lines`, `curves`}, `redundant`, `measured` {`k3`: value}} (null when it did not solve), `failure` (when it failed), `warnings`, `texts` (a converted sketch's), `plane_curves` (its curves in its sketch plane, when it solved: see "Curves of 3D sketches that grow walls and surfaces" below), `route` (with `path`: see "Routes in the query" below) |

### Import and export > .solidcraft import

- 3D curves and frame members (mitcad#2157): a sketch's 3D curves are a
  `spatial_sketch` on the component's XY plane (the sketch itself when it
  has nothing else, else `<name> 3D` after it), ends that meet one point,
  format 58's 3D relations and dimensions its `sketch3d` relations and
  dimensions, a design before them fixed where the file has it; a frame
  member is one `pipe` per line (a round bar or tube along its centre,
  the diameter and wall the file's inputs) or per line a construction
  plane `along_path` at the line's start, the section sketched on it in
  the member's frame and a `sweep` along the line, its body named as the
  file names it ([details](../../import-solidcraft/docs/solidcraft.md#3d-curves-and-frame-members-mitcad2157)).

## Curvature comb: 3D sketch curves, tightest bends, a radius limit and a reading

- **3D sketch curves.** An item `{"sketch": "F3", "curve": "c2",
  "occurrence": "O1"}` of a `spatial_sketch` is its curve as the sketch's
  last evaluation solved it (a path piece: a line, an arc or a circle as a
  conic, a spline by its solved control net, an ellipse), or a reference
  curve's geometry as the evaluation found it (an included edge, another
  sketch's curve; a helix by its own radius and pitch). It is placed by
  the sketch's frame and its component's occurrence; with `in_sketch` it
  stays in the sketch's local frame. A 3D sketch that does not solve, or
  that has no such curve, is the item's `error`. An item `{"geometry3":
  {...}}` is a 3D curve's geometry in the form the `sketch3d` query gives
  a reference curve's (`kind` `line`, `conic`, `bspline` with `poles`, or
  `helix`), combed where it is (the 3D sketch editor's drag steps).

## 3D sketches: `spatial_sketch` and `sketch3d`

A 3D sketch holds points with three coordinates and lines, arcs, circles
and splines through them, in a frame that follows its support (an origin
plane, a construction plane or a planar face of the active component). It
is a feature type of its own, `spatial_sketch`, with its own commands
(`sketch3d.*`) and query (`sketch3d`): the planar `sketch.*` commands and
the `sketch` query keep their meaning and refuse a 3D sketch (`3DSketch1
(F2) is a 3D sketch: the sketch3d.* commands edit it`), and the `sketch3d`
commands and query refuse a planar one. A 3D sketch's closed loops in its
sketch plane bound profile regions as a planar sketch's do
([below](#profile-regions-of-3d-sketches-mitcad1550)). The model side
is `core/sketch/src/spatial.rs` (definition, solver adapter, output),
`spatial_edit.rs` (its edits) and `core/model/src/document/spatial_sketches.rs`;
`docs/architecture.md`, "3D sketches", says how they fit together.

**One edit, one undo step.** Every `sketch3d.*` command but
`sketch3d.create` names its sketch (`"sketch": "F2"`) and is one edit of
the model: a segment or arc with its new points, attachments, axis or
normal alignment, tangency and dimensions is solved with the support and
the sources where they are now and taken whole, as one undo step (`Add Line
in 3DSketch1`); one that does not solve, or whose input is invalid, is
refused with nothing changed (definition, parameters, ids, history). The
refusal says why in plain words for a person and, in its detail for
agents, names the relations involved (mitcad#1644, `docs/ui-conventions.md`
"What a message says": shown `3DSketch1: relations of the sketch
contradict each other`, detail `3DSketch1: the relations k2, k7 contradict
each other`, carried as the refusal's `[placed: ...]` tail); the
`sketch3d` query's `failure` gives a failed evaluation's `kind`
(`definition`, `support`, `reference`, `value`, `conflict`,
`not_converged`, `invalid_geometry`), `message` (plain words), `detail`
(the same with the ids, names and points, when it says more), `places` (a
source's vertex, edge or face, when it has one), `constraints` and
`entities` (the sketch's own places, by id). Refused input: a coordinate that is not
finite, a segment, radius or spacing of an arc's ends or of a spline's
successive points at most 1e-6 mm, three Three-Point points on one line, a
sense without an axis, a field of another mode, a driving spline length.
Consistent redundant relations are kept with one warning (`a relation is
redundant: ...`, its detail `k7 is redundant: ...`) and take no freedom;
the query marks them `redundant`.

### 3D sketches: `spatial_sketch` and `sketch3d` > 3D relations and dimensions

A relation's `plane` is `{"frame": "z"}` (the plane of the sketch's frame
square to that axis, through its origin: `z` is the sketch plane, `x` its
YZ plane and `y` its ZX plane), `{"construction": "F3"}` (a construction
plane of the sketch's component before it), `{"face": {"body": "F2.b0",
"face": "F2:top"}}` (a planar face of a body before the sketch, of
another component through `occurrence` and `context` as the linked
references' sources) or `{"sketch": "F4"}` (another sketch's plane: a
planar sketch's, or a 3D sketch's XY plane). A plane outside the sketch
is found before each solve where it is now (`SpatialInputs::surfaces`), so
the points follow a moved plane; one that is not found fails the sketch
with a reference failure, its face painted; a later feature as the plane
is refused as a link cycle. `sketch3d` lists the relation with its
`plane`.

### 3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `attach`
relation of `sketch3d.add_constraint` take every source: a curve source
puts the point on the curve. `sketch3d.detach` removes a point's
attachment or its relations with reference curves, and a record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted). The `sketch3d` query lists the records
in `references`: [{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or
`face` for an On Face relation, mitcad#1549),
`source`, `body`, `occurrence` (the link's source path), `mode` (`include`
or `project`), `users` (the attached point, or the relations with the
reference curve), `status` (`ok`, `failed` with its `message`, or `unknown`
when the last evaluation stopped before it)}].

### 3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `on_face`
relation of `sketch3d.add_constraint` (`{"type": "on_face", "point":
"p3", "source": {...}}`) put a point on a face. `sketch3d.detach` removes
a point's On Face relations with its other links. The `sketch3d` query
lists each On Face relation in `constraints` and in `references` with
`kind` `face`, its `body`, `occurrence`, `users` (the point) and `status`.

### 3D sketches: `spatial_sketch` and `sketch3d` > Pipe and Sweep along 3D sketch curves

**Chains in the query.** The `sketch3d` query's `chains` lists what chain
selection finds: [{`curves` (an open chain's in order from the free end of
the end curve with the smaller id, a closed one's from its smallest curve,
a branched one's in id order), `closed`, `branches` (the points where three
or more meet, when any), `path` (the typed path that takes the chain whole,
for an open or closed one without branches)}]; a curve without ends (a
circle, an ellipse, a closed spline) is a closed chain of its own;
construction curves and reference curves are in none.

### 3D sketches: `spatial_sketch` and `sketch3d` > Plane-bound shapes of 3D sketches

What they store, as the planar tools make them, in the shape's plane:

- A circle on a plane is bound to it (`plane` {`axis`, `sense`}). An
  ellipse (or an elliptical arc) is plane-bound with `normal` (`z` when
  left out): its major point and an arc's ends stay in the plane through
  its centre, and its **minor radius is solved**: `minor_radius` is where
  the last solve left it, a `point_on` relation holds a point on the
  ellipse, and the dimensions `major_radius` and `minor_radius`
  (`{"type": "minor_radius", "curve": "c5"}`) drive it. The `sketch3d`
  query's `geometry` of an ellipse is `major`, `minor` and `normal`.

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a planar sketch into a 3D sketch

**Kept in the plane** (mitcad#1550): what 3D sketches have no own form for
is kept in the 3D sketch's planar records (`planar` in the definition and
the `sketch3d` query; `planar` in the result names them) and acts in the
sketch plane as it acted in the planar sketch: patterns and offsets (their
copies and results bound in the plane; the curves of derived offsets, of
ellipses and splines, computed there after every solve), the placement on
the plane (an offset, a move, a rotation), a plane of another component
(found through its link), texts that follow text parameters, inactive
constraints and dimensions (kept in plane, holding nothing), and every
linked projection a reference record cannot stand for (a face's edges,
section curves, a chain of edges, a source as an earlier feature left it,
several curves of one source, a projected curve other than a line whose
centre is used or that a relation other than a point on it names): its
entities stay geometry held in the plane by in-plane fixes, moved to their
sources at every evaluation. The planar flags (projected entities, centre
lines, the sketch's axes, where the dimensions' values are shown) are kept
too, so the sketch turns back into the same planar sketch.

**Result.** `uid`, `name`, `type` (`spatial_sketch`), `kept` {`points`,
`curves`, `texts`, `constraints`, `dimensions`} (the planar ids kept),
`in_plane` (the constraints and dimensions kept in plane), `coincident`
(kept as 3D coincidences), `fixes` (the new in-plane fixes),
`on_sketch_plane` {`relation`, `points`}, `attachments` (made for linked
projections), `references` (projected curves made reference curves),
`dropped` (points of those curves that nothing else used), `rewritten`
[{`uid`, `name`}] and `status` (as an edit's). The `sketch3d` query then
flags in-plane relations and dimensions (`in_plane`), plane-bound curves
(`plane_bound`) and the points kept on the sketch plane
(`on_sketch_plane`).

### 3D sketches: `spatial_sketch` and `sketch3d` > Profile regions of 3D sketches

A solved 3D sketch's closed loops in its sketch plane (`|z|` at most 1e-6
mm: its On Sketch Plane geometry and any loop drawn there) bound profile
regions as a planar sketch's curves do, with the supporting face's edges,
its texts and derived offsets, and under the keys a planar sketch's same
curves have (`r{c1[c4,c2],...}`). Loops out of the plane bound none. Extrude,
Revolve, Sweep and Loft profiles and every other profile user take them as
`{"sketch": "F3", "region": "r{...}"}`; the `profiles` query lists them, and
the `sketch3d` query's `regions` names them.

### 3D sketches: `spatial_sketch` and `sketch3d` > Turning a 3D sketch back into 2D

`{"cmd": "sketch3d.convert_to_2d", "sketch": "F3"}` turns the 3D sketch F3,
whose geometry all lies in its sketch plane, into a planar sketch in place,
as one undo step (`Convert 3DSketch1 to 2D Sketch`). The `sketch3d` query's
`flat` says whether it can (`off_plane` names what lies out of the plane,
with the ids; `off_plane_messages` says the same in plain words,
mitcad#1644).

### 3D sketches: `spatial_sketch` and `sketch3d` > Curves of 3D sketches that grow walls and surfaces

The curves are those of the sketch plane's planar form (`|z|` at most 1e-6
mm), with the ids the 3D sketch has; the feature grows in and along the
sketch plane as from a 2D sketch on the same plane (the rib's thickness
across it, a web's and a surface extrusion's along its normal), and follows
the 3D sketch's edits. Chain selection (`"chain": true`) adds the curves
joined end to end to the picked ones in the sketch plane (construction
curves left out), as in a 2D sketch. The `sketch3d` query's `plane_curves`
lists the curves that lie in the sketch plane now.
