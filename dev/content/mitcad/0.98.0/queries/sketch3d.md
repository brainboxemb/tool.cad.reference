{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sketch3d",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sketch3d.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sketch3d.json)

Queries \> sketch3d

## Native reference text

Queries > sketch3d

| Query | Fields | Result |
|---|---|---|
| `sketch3d` | `uid`; `path` (optional: {`curves`, `chain`, `reversed`}, a route, below) | `uid`, `name`, `type` (`spatial_sketch`), `support`, `frame` {`origin`, `x_axis`, `y_axis`, `normal`} (null when the support was not found), `points` [{`id`, `at` (local, solved), `position` (component), `determined`, `on_sketch_plane`}], `curves` (as in the definition, with `plane_bound`, `determined` and `geometry`: a line's `start`, `end`, `length`; an arc's or circle's `normal`, `radius` and an arc's `sweep` and `length`; an ellipse's `major`, `minor` and `normal`; a spline's `degree`, `knots`, `weights`, `control_points`, and an open fit-point spline's `end_tangents` [start, end] (C'(t), where its tangent handles are); a reference curve's, as found from its source before the solve, also when it failed: `kind` `line` (`start`, `end`), `conic` (`center`, `normal`, `x_axis`, `major`, `minor`, `start`, `end`, `closed`), `bspline` (`degree`, `poles`, `weights`, `knots`) or `helix` (`center`, `axis`, `x_axis`, `radius`, `pitch`, `start`, `end`), local coordinates), `constraints` (as in the definition, with `in_plane`, a tangency's solved `sense`, an attachment's `target` as found before the solve, `redundant`), `dimensions` (as in the definition with `value` the parameter's name, `driven`, `expression`, `measured`, `in_plane`, `redundant`), `references` (the [linked reference records](#linked-references-of-3d-sketches)), `chains` (below), `evaluated`, `status` {`dof`, `fully_constrained`, `determined` {`points`, `lines`, `curves`}, `redundant`, `measured` {`k3`: value}} (null when it did not solve), `warnings`; when there are any: `patterns` ([Mirrors and patterns](#mirrors-and-patterns-in-a-3d-sketch)), `texts` [{…, `id`, `plane` (`XY`, `YZ`, `ZX` or `rotated`), `outline` or `outline_error`}] (a text that follows parameters with the text and numbers they give now), `failure` (below), `planar` (the records a converted sketch keeps in the plane); when it has a planar view: `regions` (the profile regions' keys) and `plane_curves` (its curves in its sketch plane); when it solved: `flat` (whether `sketch3d.convert_to_2d` can turn it into 2D), `off_plane` and `off_plane_messages` (what lies out of the plane, when anything does); with `path`: `route` |

## A sketch's curves, listed alone

| Query | Fields | Result |
|---|---|---|
| `sketch_curves` | `uid` (a 2D sketch) | `uid`, `curves`: each `{"id": "c5", "type": "line"}`, with `"construction": true` for a construction curve and `"centerline": true` for a centre line; the curves the sketch's last evaluation solved, in the order of its definition, without its points and the lines that stand for its axes; none for a sketch that is not evaluated. A 3D sketch is refused (the `sketch3d` query lists its curves) |

# 3D sketches and curves

A 3D sketch is the feature type `spatial_sketch`, edited with the
[3D sketch commands](#3d-sketch-commands) (`sketch3d.*`) and read with the
[`sketch3d` query](#sketch3d). The curve features (`intersection_curve`,
`helix_curve`, `equation_curve`, `curve_on_face`, `offset_curve`,
`composite_curve`, `curve_through_points`, `isoparametric_curve`,
`silhouette_curve`) each make one 3D curve without a body ([Curve features](#curve-features)); the
[`feature_curves` query](#feature_curves) lists their curves.

### Feature definitions > spatial_sketch

A 3D sketch holds points with three coordinates and lines, arcs, circles,
splines, ellipses and texts through them, in a frame that follows its
support. Its own commands (`sketch3d.*`) and query (`sketch3d`) edit and
read it: the planar `sketch.*` commands and the `sketch` query refuse a 3D
sketch (`3DSketch1 (F2) is a 3D sketch: the sketch3d.* commands edit it`),
and the `sketch3d` commands and query refuse a planar one. The model side
is `core/sketch/src/spatial.rs` (definition, solver adapter, output),
`spatial_edit.rs` (its edits) and
`core/model/src/document/spatial_sketches.rs`; `docs/architecture.md`, "3D
sketches", says how they fit together.

#### Feature definitions > spatial_sketch > Support, frame and values of a 3D sketch

- Points are local coordinates `[x, y, z]` in millimetres: `x` and `y`
  along the support's axes, `z` along its normal. Lengths, radii and arc
  lengths are millimetres; values follow [Values](core.md#values) (a
  number, a parameter's name or an expression). The `sketch3d` query gives
  each point also as `position` in the component's coordinates and the
  frame as `origin`, `x_axis`, `y_axis` and `normal`.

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

#### Feature definitions > spatial_sketch > Curves of a 3D sketch that grow walls and surfaces

The curves are those of the sketch plane's planar form (`|z|` at most 1e-6
mm), with the ids the 3D sketch has; the feature grows in and along the
sketch plane as from a 2D sketch on the same plane (the rib's thickness
across it, a web's and a surface extrusion's along its normal), and follows
the 3D sketch's edits. Chain selection (`"chain": true`) adds the curves
joined end to end to the picked ones in the sketch plane (construction
curves left out), as in a 2D sketch. The `sketch3d` query's `plane_curves`
lists the curves that lie in the sketch plane now.

#### Feature definitions > spatial_sketch > 3D sketch curves as paths

- The `sketch3d` query's [`chains`](#sketch3d) lists what chain selection
  finds, and its `route` how a Pipe would run along given curves. The
  application lists a picked path's route with it while a path input is
  open (app/COMMANDS.md, "Pipe and Sweep along 3D sketches").

## 3D sketch commands

- **Results.** A command's result gives the ids it made: `entities` (new
  points and curves in the order they were made), `points`, `curves`,
  `constraints`, `dimensions`, `parameters` (created for new driving
  dimensions), `removed` (when anything was removed), `made` (the main
  item: the line, arc, circle, spline, point, relation or dimension) and
  `status` (as the `sketch3d` query's); take ids from there or from the
  query.

#### 3D sketch commands > Drawing in a 3D sketch > Shapes on a frame plane

The SKETCH tab's circle, ellipse, rectangle, polygon and text tools draw
in a 3D sketch on a frame plane, `plane` `xy`, `yz` or `zx` (the plane
square to Z, X or Y), through the first point given; new points of the
shape are put in that plane. Each command is one undo step with all it
makes, or refused with nothing changed; `sketch3d.add_circle` with `plane`
(and `through`) is the circles' command. What they store, as the planar
tools make them, in the shape's plane:

- A circle on a plane is bound to it (`plane` {`axis`, `sense`}). An
  ellipse (or an elliptical arc) is plane-bound with `normal` (`z` when
  left out): its major point and an arc's ends stay in the plane through
  its centre, and its **minor radius is solved**: `minor_radius` is where
  the last solve left it, a `point_on` relation holds a point on the
  ellipse, and the dimensions `major_radius` and `minor_radius`
  (`{"type": "minor_radius", "curve": "c5"}`) drive it. The `sketch3d`
  query's `geometry` of an ellipse is `major`, `minor` and `normal`.

#### 3D sketch commands > Relations and dimensions of 3D sketches > 3D relations and dimensions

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

### 3D sketch commands > Linked references of 3D sketches

**In the query.** The `sketch3d` query lists the records in `references`:
[{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or `face` for an On Face
relation), `source`, `body`, `occurrence` (the link's source path), `mode`
(`include` or `project`), `users` (the attached point, the relations with
the reference curve, or the point on the face), `status` (`ok`, `failed`
with its `message`, or `unknown` when the last evaluation stopped before
it)}]; an On Face relation is in `constraints` too.

### 3D sketch commands > Mirrors and patterns in a 3D sketch

- **The query.** `sketch3d`'s `patterns` lists each with `id`, `type`
  (`mirror`, `rectangular_pattern`, `circular_pattern`), `plane`,
  `directions` or `axes` (values by their parameters' names),
  `originals`, `copies` [{`index` [i, j, k], `entities` {original: copy},
  `deleted` [originals whose copy was deleted]}], `expressions` and
  `values` of its distances and angles, and `redundant` when it is.

### 3D sketch commands > Turning a planar sketch into a 3D sketch

One `on_sketch_plane` relation keeps the geometry in the sketch plane: it
lists the lowest id of each group of points whose elevations are tied
(by coincidences and plane-bound curves), so a fully constrained planar
sketch stays fully constrained (`dof` 0) and nothing becomes redundant. A
group that something else holds (an attached point, a point on a projected
curve) is not listed. `sketch3d.release_from_plane` frees a point's group
(DOF +1 per group: its elevation); relations and dimensions added after the
conversion are 3D ones (an in-plane length stays in plane until it is
removed and dimensioned again). The `sketch3d` query then flags in-plane
relations and dimensions (`in_plane`), plane-bound curves (`plane_bound`)
and the points kept on the sketch plane (`on_sketch_plane`).

**Kept in the plane.** What 3D sketches have no own form for is kept in
the 3D sketch's planar records (`planar` in the definition and the
`sketch3d` query; `planar` in the result names them) and acts in the
sketch plane as it acted in the planar sketch: patterns and offsets (their
copies and results bound in the plane; the curves of derived offsets, of
ellipses and splines, computed there after every solve), the placement on
the plane (an offset, a move, a rotation), the origin chosen on the plane
(`origin`, which the 3D sketch follows as the planar one did), a plane of
another component (found through its link), texts that follow text
parameters (`text_values`) and numbers of texts that follow parameters
(`text_numbers`), inactive
constraints and dimensions (kept in plane, holding nothing), and every
linked projection a reference record cannot stand for (a face's edges,
section curves, a chain of edges, a source as an earlier feature left it,
several curves of one source, a projected curve other than a line whose
centre is used or that a relation other than a point on it names): its
entities stay geometry held in the plane by in-plane fixes, moved to their
sources at every evaluation. The planar flags (projected entities, centre
lines, the sketch's axes, where the dimensions' values are shown) are kept
too, so the sketch turns back into the same planar sketch, but for what
follows.

### 3D sketch commands > Turning a 3D sketch back into 2D

`{"cmd": "sketch3d.convert_to_2d", "sketch": "F3"}` turns the 3D sketch F3,
whose geometry all lies in its sketch plane, into a planar sketch in place,
as one undo step (`Convert 3DSketch1 to 2D Sketch`). The `sketch3d` query's
`flat` says whether it can (`off_plane` names what lies out of the plane,
with the ids; `off_plane_messages` says the same in plain words).

### Queries > sketch3d

```json
{"query": "sketch3d", "uid": "F3",
 "path": {"curves": ["c6", "c3"], "chain": false, "reversed": false}}
```

## Curvature comb

An item is one of:

- `{"geometry3": {...}}`: a 3D curve's geometry in the form the `sketch3d`
  query gives a reference curve's (`kind` `line`, `conic`, `bspline` with
  `poles`, or `helix`), combed where it is (the 3D sketch editor's drag
  steps).

### Import and export > .solidcraft import

- 3D curves and frame members: a sketch's 3D curves are a
  `spatial_sketch` on the component's XY plane (the sketch itself when it
  has nothing else, else `<name> 3D` after it), ends that meet one point,
  format 58's 3D relations and dimensions its `sketch3d` relations and
  dimensions, the curves of a design of an earlier format fixed where the
  file has them; a frame member is one `pipe` per line (a round bar or
  tube along its centre, the diameter and wall the file's inputs) or per
  line a construction plane `along_path` at the line's start, the section
  sketched on it in the member's frame and a `sweep` along the line, its
  body named as the file names it
  ([details](../../../import-solidcraft/docs/solidcraft.md#3d-curves-and-frame-members-mitcad2157)).
