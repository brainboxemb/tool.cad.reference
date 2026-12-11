{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "feature_curves",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/feature_curves.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/feature_curves.json)

Intersection Curve

## Native reference text

## Intersection Curve

**The feature.** `intersection_curve` makes the 3D curve whose views
along two sketches' normals are curves of those sketches: each chain is
swept along its own sketch's normal, through the other chain's extent, and
the curve is where the two surfaces cross.

```json
{"type": "intersection_curve",
 "first": {"sketch": "F1", "curves": ["c1"], "chain": true},
 "second": {"sketch": "F2", "curves": ["c1"]}}
```

- `first`, `second`: curves of one sketch each, in the form of a sweep's
  path (`{"sketch", "curves", "chain"}`, [Paths](commands.md#paths)); each must be a
  chain that does not branch. The two are curves of different sketches.
  Since mitcad#1777 both may instead be faces and bodies, `{"geometry":
  [...]}` ([Curve tools](#curve-tools-helix-curve-intersection-curve-of-faces-and-bodies-surface-helix-mitcad1777)).
- The curve's pieces come from the geometry kernel (`Kernel::intersection_curves`,
  `geometry/src/intersection_curve.cpp`: the chains swept both ways past
  the box of both, crossed by OCCT's section), and are joined here into
  one curve, in order, each running along it, from the end nearer to where
  the first chain starts; its pieces are named `F5:curve1`, `F5:curve2`,
  ... in that order.
- The curve follows both sketches: an edit, a dimension or a parameter of
  either evaluates it again, and the features that take it with it.
- It makes no body. It has a light bulb as construction geometry has
  (`set_feature_visible`; View › Show's construction hides it too), and
  its results are not kept in the result store.

**Refusals** say why: the two chains of one sketch (`both chains are
curves of Sketch1`); sketches in parallel planes (`Sketch1 and Sketch2 lie
in parallel planes: curves swept along the same normal cross in no
curve`); no crossing (`the curves do not cross`); a result that branches
(`the curve branches at (x, y, z)`, each point where more than two pieces
meet); a result in pieces apart (`the curves cross in 2 separate
stretches (from (…) to (…); a closed loop through (…))`).

**As a path.** `{"feature": "F5"}` is a [path](commands.md#paths) wherever one is
taken: a sweep's path and guide rails, a pipe's path, a loft's centre line
and rails, a path pattern's path (copies moved along it, and with
`along_path` turned as its tangent turns), and the path of a construction
plane or point along a path. The feature it names must be an
Intersection Curve before the feature, in the same component. A path
pattern and the construction along a path measure it along its length
(`CurveChain`): along its exact pieces, each piece's speed integrated
(Gauss-Legendre between samples, within a B-spline's knot spans) and a
length's parameter found by Newton's method on the same integral, so a
point at a length or a fraction lies on the curve at that length to
rounding (mitcad#1417; within 1e-6 mm on a curve of 1 m, where chords
were some 2e-8 of the length off).

**Ribs and webs** (mitcad#1417) grow from it when it lies in one plane:
`"curves": {"feature": "F5"}` ([rib, web](commands.md#rib-web)).

**In another component** (mitcad#1417). The curve is in its component's
coordinates, as sketches and construction geometry are: a feature of
another component that names it without a link is refused (`… is in
Motor; a feature of Frame cannot use it`). A construction plane, axis or
point takes it through its `datum_links` (`{"F5": {"source": "O1",
"target": "O2"}}`), and a sketch's projection through the occurrence that
shows it (`sketch.project` with `occurrence`, and `context`): the curve is
moved into the feature's coordinates by the placements at its point of
the timeline and follows when the occurrences move.

**Projected into a sketch.** `sketch.project` with `"source": {"feature":
"F5"}` projects the curve along the sketch's normal, its ends with it; with
`"section": true` the points where the sketch's plane crosses it instead.
Linked (the default for Project and Intersect), the projection records the
source `{"feature": "F5"}` and follows the curve; the Intersection Curve
comes before the sketch, in its component, or in another one through
`occurrence` (and `context`) as another component's sketch geometry is
(mitcad#1417; the projection records the `link`). It takes no `body`. The
sketch's Project and Intersect pick it in the view, on its Browser row or
on the timeline (`app/COMMANDS.md`, "Intersection Curve").

**Drawn.** The `feature_curves` query lists the curves of the Intersection
Curves before the marker: `[{"uid", "name", "points"}]`, each curve one
polyline in its component's coordinates (a line's ends, other pieces cut
by how they turn and bend, at most 8 192 points a curve: "Drawn curves
follow their shape", mitcad#3181). The view draws them as the construction geometry's lines;
a click picks the feature, which path inputs take (`app/COMMANDS.md`,
"Intersection Curve").

**Previewed** (mitcad#1496). The `preview` of an Intersection Curve (added
or edited) adds its `curve`: `{"points": [[x, y, z], …]}`, the polyline the
`feature_curves` query gives the finished curve, in its component's
coordinates (`Document::preview_curve`). A preview that fails (`status`
`error`, e.g. curves that do not cross) and the previews of other features
have none.

Tests: `core/model/src/features/intersection_curve.rs` (joining and
measuring), `core/model-tests/features-curves/src/intersection_curve_tests.rs`
(the mock kernel: the curve of an arc on XZ and a line on XY, a circle
swept along it following a dimension of each sketch, construction along
it, projection, the refusals; mitcad#1417: a rib and a web grown from it
following it, a curve off any plane refused, construction along a 1 m
curve of a line and an arc within 1e-6 mm, a construction point and a
section in another component through Motor:1; mitcad#1496: the preview's
`curve`, added and edited, as `feature_curves` gives it, none for a
failure or a sweep), `geometry/tests/test_intersection_curve.cpp`
(`geometry.intersection_curve`: an arc and a line, two cylinders whose
crossing branches), `tools/ui-intersection-curve-test.sh` (mitcad#1417:
Project and Intersect take the curve, whole sketches as before).


## Isoparametric Curve

The pieces of all the curves, in order, are the feature's curve
(`F5:curve1`, `F5:curve2`, ...), as an [Intersection
Curve](commands-2.md#intersection-curve-mitcad1405)'s and a Helix Curve's are: the
`feature_curves` query lists it and the view draws it in the Construction
folder with a light bulb, Project and Intersect take its pieces, and one
curve in one piece is a [path](#paths) as `{"feature": "F5"}`. Curves
that do not join are drawn apart: the `feature_curves` query, and the
preview report's `curve`, give besides `points` (all pieces as one
polyline) `polylines`, one polyline for each run of pieces that join,
when there is more than one (`intersection_curve::curve_polylines`).

## Weld

- **`bead`**: `solid` (default) makes the bead a new body of the feature
  (the pieces of a weld united); `cosmetic` makes no body and changes no
  part: the weld's runs (a spot's circle) are the feature's curves, drawn
  in the view and listed by the `feature_curves` query as an Intersection
  Curve's are; drawing views draw the bead's outline (see [Welds along
  curves, cosmetic beads on drawing views](#welds-along-curves-cosmetic-beads-on-drawing-views-mitcad2745)).

## Blend Curve between sketch curve ends

- The curve is the feature's curve (`F5:curve1`), as a Helix Curve's is:
  the `feature_curves` query lists it, the view draws it in the
  Construction folder with a light bulb, it is a [path](#paths) as
  `{"feature": "F5"}` (Sweep, Pipe, a loft rail, Pattern on Path, a
  construction plane or point along a path), and Project and Intersect
  take it in a later sketch. The design file keeps the definition as
  above.

## Reference Faces and Reference Edges

Faces or an edge chain of bodies of the design, also of bodies of other
components, reused as 3D geometry of the feature's component and linked
to their sources (`features/reference_geometry.rs`). Each source is one
body with its picks and, for a body of another component, its link as a
Derive's (`{"source": <occurrence path>, "target": <path>}`, mitcad#324):

- **`reference_edges`** makes the feature's 3D curve, as an Intersection
  Curve's (`feature_curves` lists it; paths, loft rails, Project and
  Intersect take `{"feature": "F5"}`): the edges of every source joined
  end to end into one chain, its pieces `<F>:curve1`, `<F>:curve2`, ...
  in order.

## Coordinate System to Coordinate System; moved feature curves

**Moved feature curves.** A `move` takes `curves` beside `bodies`: the
uids of earlier features of its component that make a 3D curve (a Helix
Curve, an Intersection Curve, an Isoparametric Curve, a Blend Curve, a
Reference Edges, a cosmetic weld; `FeatureDef::makes_curve`). `bodies`
may then be empty (or left out); without curves at least one body is
still needed. The curves are moved by the same transform (any motion,
not only `frame_to_frame`) and are the move's own curve, as a curve
feature's (`FeatureOutput::curve`): later features take it as
`{"feature": "<move>"}` (a Pipe's path, a projection), its pieces named
`<move>:curve1`, … in the listed curves' order, and the move makes a
curve (`makes_curve`, a light bulb, the `feature_curves` query). Without
`copy`, the `feature_curves` query no longer lists a curve the move moved
(while the move is before the marker and evaluates), so the view draws
it only where the move put it; with `copy` both are listed. A feature
that names the original curve still takes it where it was. Refused: a
feature that makes no curve (`one of the curves to move is a feature that
makes no curve: …`), a curve listed twice; a curve of another component
fails the feature, as a path of one does.

## Drawn curves follow their shape

The polylines the `feature_curves` query and a preview's `curve` give
for an Intersection Curve, a Helix Curve and an Isoparametric Curve
(`curve_polyline`, `core/model/src/features/intersection_curve.rs`) are
cut by each piece's shape, as the view cuts the lines of bodies
(`app/view/ViewEdges.hpp`): no step turns by more than 4 degrees or
leaves the curve by more than 0.001 mm. A line is its two ends; a circle,
an ellipse (by its sharpest end) and a helix (by how steeply it rises)
are cut in even steps; a B-spline (a tapered helix, the crossing of two
faces) in even steps over each knot span, as many as that span is found
to turn and bend. Before, every piece other than a line was cut in 64
steps whatever its length: a Helix Curve of four turns, one piece, was
drawn in 16 straight steps a turn.

## 3D Equation Curve

- It makes no body, has a light bulb as construction geometry, is listed
  in the Browser's Construction folder and by the `feature_curves` query,
  and its curve is made again rather than kept in the result store.

## Curves on faces, offset curves and plane sections

Curves that go with surfaces (GitHub mitcad/Mitcad#1166): two feature
types and a third input form of `intersection_curve`. Each makes a 3D
curve, the feature's curve (`FeatureOutput::curve`, one piece
`F5:curve1`): `makes_curve`, so it is a [path](#paths) as `{"feature":
"F5"}` (Sweep and Surface Sweep paths, Loft and Surface Loft rails, Pipe,
Pattern on Path), the `feature_curves` query lists it, Project and
Intersect take it, the preview's report carries its `curve`, and the
Browser files it in the Construction folder. Neither keeps a stored
result (`store.rs`): the curve is made again.

## Composite Curve

- The curve is the feature's curve, its pieces `F7:curve1`, `F7:curve2`,
  ... in order along it: the `feature_curves` query lists it, the view
  draws it in the Construction folder with a light bulb, and the design
  file keeps the definition as above (the curve is joined again, never
  stored). The 3D Equation Curve each piece comes from (the curve
  itself, a Move of it or a sketch curve projected from it, mitcad#3579)
  is kept with the curve, so that a Sweep's or a Pipe's path or a Loft's
  rail along the composite refuses a self-crossing equation curve's piece
  as it refuses the curve itself (`path::equation_sources`).

## Curve tools: Helix Curve, Intersection Curve of faces and bodies, Surface Helix

A helix that keeps its radius is exact (one `Curve3::Helix` piece,
`F5:curve1`); a growing one comes from the geometry kernel
(`Kernel::helix_curve`, `geometry/src/intersection_curve.cpp`: a line on
the cone its turns lie on, made 3D within 1e-7 mm), its pieces
`F5:curve1`, `F5:curve2`, ... in order. Everything the curve of an
[Intersection Curve](#intersection-curve-mitcad1405) does, the helix
curve does: it is a [path](commands.md#paths) as `{"feature": "F5"}` (Sweep, Pipe,
Loft's rails and centre line, Pattern on Path, construction along a
path), Project and Intersect take it, the `feature_curves` query lists it
and the view draws it in the Construction folder with a light bulb, and
the preview's report carries its `curve`. A rib or a web refuses it, as it
lies in no one plane. Refusals: a face neither cylindrical nor conical
without a `radius`, an axis without a face and without a `radius`.
