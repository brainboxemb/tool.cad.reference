{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "intersection_curve",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/intersection_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/intersection_curve.json)

Feature definitions \> intersection\_curve

## Native reference text

### intersection_curve

`intersection_curve` makes a 3D curve from two inputs, `first` and
`second`. Each is either a chain of sketch curves in the form of a sweep's
path (`{"sketch", "curves", "chain"}`, [Paths](core.md#paths), of a planar
or a [3D sketch](#3d-sketch-curves-as-paths); a chain that does not branch)
or faces and bodies (`{"geometry": [...]}`, a list of `{"body", "face"}` and
`{"body"}` references, or one plane by itself), or, to be projected onto
faces or bodies, the whole curve of a curve feature (`{"feature": "F4"}`).
The pair decides what the
curve is:

| `first` and `second` | The curve |
|---|---|
| curves of two sketches | the 3D curve whose views along the two sketches' normals are the curves ([below](#two-sketches-curves)) |
| sketch curves or a curve feature's curve, and faces or bodies | the curves projected onto the faces or bodies, a Projected Curve ([below](#projected-curve-sketch-curves-projected-onto-faces)) |
| faces or bodies on both sides | where they meet ([below](#faces-and-bodies-that-meet)) |
| a plane and faces or bodies | where the plane cuts them ([below](#a-planes-section)) |

Its pieces are joined into a curve, in order, each running along it; the
pieces are named `F5:curve1`, `F5:curve2`, ... in that order. A result in
several separate runs is kept whole, and `keep` (a point `[x, y, z]`) keeps
one of them ([Curves in several runs](#curves-in-several-runs)). The curve is
the feature's curve as every [curve feature's](#curve-features): a path as
`{"feature": "F5"}` (a sweep's path and guide rails, a pipe's path, a
loft's centre line and rails, a path pattern's path, the path of a
construction plane or point along a path), Project and Intersect take it,
the `feature_curves` query lists it. It follows its inputs: an edit, a
dimension or a parameter of a sketch, a moved plane or an edited body
evaluates it again, and the features that take it with it.

- **Refusals** say why: the two chains of one sketch (`both chains are
  curves of Sketch1: take the second from another sketch, on a plane at an
  angle to the first`); a result that branches (`the curve branches at (x,
  y, z)`, each point where more than two pieces meet); each mode's own
  below.
- **Ribs and webs** grow from it when it lies in one plane: `"curves":
  {"feature": "F5"}` ([rib, web](sweeps-surfaces.md#rib-web)); a curve
  that lies in no one plane is refused. A curve of faces and bodies has no
  sketch normal to orient the plane by.
- **Measured along its length.** A path pattern and the construction along
  a path measure it along its length (`CurveChain`): along its exact
  pieces, each piece's speed integrated (Gauss-Legendre between samples,
  within a B-spline's knot spans) and a length's parameter found by
  Newton's method on the same integral, so a point at a length or a
  fraction lies on the curve at that length to rounding (within 1e-6 mm on
  a curve of 1 m).
- **In another component.** The curve is in its component's coordinates,
  as sketches and construction geometry are: a feature of another
  component that names it without a link is refused (`… is in Motor; a
  feature of Frame cannot use it`). A construction plane, axis or point
  takes it through its `datum_links` (`{"F5": {"source": "O1", "target":
  "O2"}}`), and a sketch's projection through the occurrence that shows it
  (`sketch.project` with `occurrence`, and `context`): the curve is moved
  into the feature's coordinates by the placements at its point of the
  timeline and follows when the occurrences move.
- **Projected into a sketch.** `sketch.project` with `"source": {"feature":
  "F5"}` projects the curve along the sketch's normal, its ends with it;
  with `"section": true` the points where the sketch's plane crosses it
  instead. Linked (the default for Project and Intersect), the projection
  records the source `{"feature": "F5"}` and follows the curve; the curve
  comes before the sketch, in its component, or in another one through
  `occurrence` (and `context`) as another component's sketch geometry is
  (the projection records the `link`). It takes no `body`. The sketch's
  Project and Intersect pick it in the view, on its Browser row or on the
  timeline (`app/COMMANDS.md`, "Intersection Curve").
- **The name.** A new Intersection Curve is `IntersectionCurve<n>`, a new
  Projected Curve `ProjectedCurve<n>` (`IntersectionCurveDef::PROJECTED_BASE_NAME`,
  `document.rs#name_base`); the type is `intersection_curve` for both.

Tests: `core/model/src/features/intersection_curve.rs` (joining and
measuring), `core/model-tests/features-curves/src/intersection_curve_tests.rs`
(the mock kernel: the curve of an arc on XZ and a line on XY, a circle
swept along it following a dimension of each sketch, construction along
it, projection, the refusals; a rib and a web grown from it following it,
a curve off any plane refused, construction along a 1 m curve of a line
and an arc within 1e-6 mm, a construction point and a section in another
component through Motor:1; the preview's `curve`, added and edited, as
`feature_curves` gives it, none for a failure or a sweep),
`geometry/tests/test_intersection_curve.cpp` (`geometry.intersection_curve`:
an arc and a line, two cylinders whose crossing branches),
`tools/ui-intersection-curve-test.sh` (Project and Intersect take the
curve, whole sketches as well).

#### Two sketches' curves

```json
{"type": "intersection_curve",
 "first": {"sketch": "F1", "curves": ["c1"], "chain": true},
 "second": {"sketch": "F2", "curves": ["c1"]}}
```

Each chain is swept along its own sketch's normal (a 3D sketch's: its
support plane's normal), through the other chain's extent, and the curve
is where the two surfaces cross. The pieces come from the geometry kernel
(`Kernel::intersection_curves`, `geometry/src/intersection_curve.cpp`: the
chains swept both ways past the box of both, crossed by OCCT's section)
and are joined from the end nearer to where the first chain starts. The
two are curves of different sketches. Refused: sketches in parallel planes
(`Sketch1 and Sketch2 lie in parallel planes: curves swept along the same
normal cross in no curve`); no crossing (`the curves do not cross`).

#### Projected Curve: sketch curves projected onto faces

A chain of sketch curves (of a planar or a 3D sketch) or a curve feature's
curve as one input and faces or bodies as the other make a Projected Curve,
along one direction or, with `normal`, normal to the faces:

```json
{"type": "intersection_curve",
 "first": {"sketch": "F2", "curves": ["c1"], "chain": true},
 "second": {"geometry": [{"body": "F1.b0", "face": "F1:side0"}]},
 "direction": "z", "both_sides": false, "flip": true}
```

```json
{"type": "intersection_curve", "first": {"feature": "F4"},
 "second": {"geometry": [{"body": "F1.b0", "face": "F1:side0"}]},
 "normal": true}
```

- **The curves** are sketch curves in the form of a path, or `{"feature":
  "F4"}`: the whole curve of a [curve feature](#curve-features) (a Blend
  Curve, a Composite Curve, a Curve on Face, another Projected Curve), in
  one run.
- **The curve along a direction.** The chain is swept along the direction, far enough to
  pass through the faces and bodies from every point of the curves (as a
  split's tool sweeps, `face_refs::sweep_length`), into a surface
  (`Kernel::extrude_sheet`), and the surface is sectioned with the faces
  picked, or with the whole body where a body is picked
  (`Kernel::shape_section`). The pieces are joined into a curve
  (`joined_curve`'s rules and tolerance), which runs from its end nearer
  to where the chain starts. Where the direction meets the faces twice
  (both sides of a cylinder) the curve has a run on each
  ([Curves in several runs](#curves-in-several-runs)).
- **`direction`** (optional, a reference): an axis, a straight edge or a
  sketch line (its direction), or a plane or a planar face (its normal),
  resolved as Emboss's projection direction. Absent: the sketch's normal
  (a 3D sketch's support plane's); a curve feature's curve has none and
  needs a `direction`. A direction in a planar sketch's own
  plane is refused: "the projection direction lies in the sketch's plane".
- **`both_sides`** (default true): false sweeps only along the direction,
  from where the curves lie. **`flip`** (default false) reverses the
  direction. Both are written only when they differ from the default.
- **`normal`** (default false, written only when true): each point of the
  curves goes to the point of the faces and bodies nearest to it, along
  their normals, and not along one direction (`Kernel::nearest_curves`,
  `geometry/src/nearest_curve.cpp`). The result follows the curves without
  the stretching a direction gives where a face turns away, runs as they
  do and is one curve in one run, within 1e-6 mm of the nearest points. It
  is in several pieces where it turns or changes its speed at once: over an
  edge between faces, at a corner of the curves. Over a sharp edge that
  stands out it runs along the edge while the curves are nearest to it.
  `direction`, `both_sides` and `flip` are refused with it.
- **Refusals**, in words, naming no face: a direction, one side or a flip
  on an intersection curve that is no projection (`a direction, one side
  only or a flip is taken only when sketch curves are projected onto faces
  or bodies`); a plane as the faces (`sketch curves are projected onto
  faces or bodies, not onto a plane: pick the faces or bodies to project
  onto`); curves that miss the faces (`projected along the direction, the
  curves do not meet the faces or bodies`, one way: `project the other way,
  or both ways`); a result that branches; a curve feature without a
  `direction` or `normal`, and one beside a sketch or another curve feature
  (`a curve feature's curve is only projected onto faces or bodies`).
  With `normal`: a point of the curves with no nearest point along the
  faces' normals (`it lies past the faces' edges, or in the middle of a
  round face`; 0.01 mm past an edge is taken), a nearest point that jumps
  from one place on the faces to another, curves that fold back over
  themselves, and curves that come to one point.
- **The app.** Solid › Create › Curves › Projected Curve
  (`solid.projected_curve`, after Intersection Curve; a repeat in the
  Surface tab's Curves group), app/COMMANDS.md "Projected Curve".

Code: `core/model/src/features/intersection_curve.rs`
(`IntersectionCurveDef::projected`, `nearest`, `projects`, `Unjoined`),
`face_refs.rs` (`sheet_spec`, `sweep_length`). Tests of `normal` and of
curve features: `projected_curve_normal_6977_tests`,
`geometry.nearest_curve`, `cli.projected_curve_normal_6977`. Tests along a
direction:
`projected_curve_4962_tests` (`model-tests/features-curves`, the mock
kernel), `cli.projected_curve_4962`
(`tools/cli/tests/projected_curve_4962.json`: the real kernel, a circle on
a cylinder's side and a spline on a half cylinder, edited, saved and
reopened).

#### Faces and bodies that meet

`first` and `second` may each be faces, surface bodies or solid bodies:

```json
{"type": "intersection_curve", "first": {"geometry": [{"body": "F5.b0"}]},
 "second": {"geometry": [{"body": "F6.b0", "face": "F6:side0"}]}}
```

The two sides meet as they are: the geometry kernel's section of them
(`Kernel::shape_section`, OCCT's section of the shapes, approximated),
joined into one curve as the sketches' crossing is, from its end nearer to
the component's origin. A whole body picked takes all its faces. Faces and
bodies that do not meet are refused (`the faces or bodies do not meet: they
have no curve in common`), as is a result that branches.

#### A plane's section

An input of faces and bodies may instead hold one origin plane,
construction plane or fixed plane by itself: `{"geometry": ["F9"]}`,
`{"geometry": ["xy"]}`. The curve is then where the plane cuts the other
input's faces and bodies (`Kernel::section_curves` of each body, of its
picked faces where faces are picked, as a sketch's Intersect takes it),
joined into one curve from its end nearer to the origin, as the
faces-and-bodies form's is. It follows the plane and the bodies. Refused: a
plane beside faces or bodies in one input, both inputs planes (`both inputs
are planes, which meet in a straight line: cut faces or bodies with the
plane, or make a construction axis where two planes meet`), a construction
feature that is no plane; at evaluation a plane that cuts nothing (`the
plane does not cut the faces or bodies: they have no curve in common`).
Sketch Intersect is the way to put a section into a sketch.

Code: `core/model/src/features/intersection_curve.rs`
(`IntersectionCurveDef::section`). Tests:
`core/model-tests/features-curves/src/curves_on_faces_3532_tests.rs` (a
construction plane's section following the plane, the refusals).
