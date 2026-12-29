{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "feature_curves",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/feature_curves.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/feature_curves.json)

Queries \> feature\_curves

## Upstream example (not replay-verified)

```json
{
  "query": "feature_curves"
}
```

## Native reference text

Queries > feature_curves

| Query | Fields | Result |
|---|---|---|
| `feature_curves` | none | `[{"uid", "name", "points"}]` in timeline order: each [curve feature](#curve-features) before the timeline marker that evaluated (an Intersection, Helix, Equation, Isoparametric, Blend, Composite Curve, a Curve on Face, an Offset Curve, a Curve Through Points, a Silhouette Curve, a Reference Edges, a cosmetic weld, a Move of curves; `FeatureDef::makes_curve`), its curve as one polyline in its component's coordinates ([Drawn curves follow their shape](#drawn-curves-follow-their-shape)); a curve whose pieces do not all join also has `polylines`, one for each run of pieces that join, which the view draws instead. A curve that a Move before the marker moved without a copy is not listed: it is drawn where the Move put it, as the Move's own curve |

### Feature definitions > blend_curve

- **What it makes.** The curve is the feature's curve (`F5:curve1`), as
  a Helix Curve's is: the `feature_curves` query lists it, the view draws
  it in the Construction folder with a light bulb, it is a
  [path](core.md#paths) as `{"feature": "F5"}` (Sweep, Pipe, a loft rail,
  Pattern on Path, a construction plane or point along a path), and
  Project and Intersect take it in a later sketch. The design file keeps
  the definition as written.

#### Feature definitions > reference_faces, reference_edges > What a reference makes

- **`reference_edges`** makes the feature's 3D curve, as an Intersection
  Curve's (`feature_curves` lists it; paths, loft rails, Project and
  Intersect take `{"feature": "F5"}`): the edges of every source joined end
  to end into one chain, its pieces `<F>:curve1`, `<F>:curve2`, ... in
  order.

# 3D sketches and curves

A 3D sketch is the feature type `spatial_sketch`, edited with the
[3D sketch commands](#3d-sketch-commands) (`sketch3d.*`) and read with the
[`sketch3d` query](#sketch3d). The curve features (`intersection_curve`,
`helix_curve`, `equation_curve`, `curve_on_face`, `offset_curve`,
`composite_curve`, `curve_through_points`, `isoparametric_curve`,
`silhouette_curve`) each make one 3D curve without a body ([Curve features](#curve-features)); the
[`feature_curves` query](#feature_curves) lists their curves.

### Feature definitions > intersection_curve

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

### Feature definitions > equation_curve

- It makes no body, has a light bulb as construction geometry, is listed
  in the Browser's Construction folder and by the `feature_curves` query,
  and its curve is made again rather than kept in the result store.

### Feature definitions > isoparametric_curve

The pieces of all the curves, in order, are the feature's curve
(`F5:curve1`, `F5:curve2`, ...), a [curve feature's](#curve-features):
Project and Intersect take its pieces, and one curve in one piece is a
[path](core.md#paths) as `{"feature": "F5"}`. Curves that do not join are
drawn apart: the `feature_curves` query, and the preview report's `curve`,
give besides `points` (all pieces as one polyline) `polylines`, one
polyline for each run of pieces that join, when there is more than one
(`intersection_curve::curve_polylines`).

## Curve features

A curve feature makes one 3D curve and no body: `intersection_curve`,
`helix_curve`, `equation_curve`, `curve_on_face`, `offset_curve`,
`composite_curve`, `curve_through_points`, `isoparametric_curve` and
[`silhouette_curve`](#silhouette_curve) here,
and `blend_curve`, `reference_edges`, a cosmetic weld and a `move` of
curves elsewhere (`FeatureDef::makes_curve`). What they share:

- It has a light bulb as construction geometry has (`set_feature_visible`;
  View › Show's construction hides it too), the Browser files it in the
  Construction folder, and the [`feature_curves` query](#feature_curves)
  lists it; the view draws it as the construction geometry's lines, and a
  click picks the feature, which path inputs take (`app/COMMANDS.md`,
  "Intersection Curve").

- The `preview` of a curve feature (added or edited) adds its `curve`:
  `{"points": [[x, y, z], …]}` (and `polylines` when its pieces make more
  than one run), the polyline the `feature_curves` query gives the
  finished curve, in its component's coordinates
  (`Document::preview_curve`). A preview that fails (`status` `error`,
  e.g. curves that do not cross) and the previews of other features have
  none.

### Curve features > Drawn curves follow their shape

The polylines the `feature_curves` query and a preview's `curve` give for a
curve feature (`curve_polyline`, `core/model/src/features/intersection_curve.rs`)
are cut by each piece's shape, as the view cuts the lines of bodies
(`app/view/ViewEdges.hpp`): no step turns by more than 4 degrees or
leaves the curve by more than 0.001 mm. A line is its two ends; a circle,
an ellipse (by its sharpest end) and a helix (by how steeply it rises)
are cut in even steps; a B-spline (a tapered helix, the crossing of two
faces) in even steps over each knot span, as many as that span is found
to turn and bend.

## Curves in several runs

- **Drawn apart.** The `feature_curves` query and a preview's `curve` give a
  polyline for each run in `polylines`.

#### Feature definitions > move > Moved feature curves

A `move` takes `curves` beside `bodies`: the uids of earlier features of
its component that make a 3D curve (a Helix Curve, an Intersection
Curve, an Isoparametric Curve, a Blend Curve, a Reference Edges, a
cosmetic weld). The curves are moved by the same transform (any motion)
and are the move's own curve, as a curve feature's: later features take
it as `{"feature": "<move>"}` (a Pipe's path, a projection), its pieces
named `<move>:curve1`, … in the listed curves' order, and the move makes
a curve (a light bulb, the `feature_curves` query). Without `copy`, the
`feature_curves` query does not list a curve the move moved (while the
move is before the marker and evaluates), so the view draws it only
where the move put it; with `copy` both are listed. A feature that names
the original curve takes it where it was. Refused: a feature that makes
no curve (`one of the curves to move is a feature that makes no curve:
…`), a curve listed twice; a curve of another component fails the
feature, as a path of one does.

### Feature definitions > weld

- `bead`: `solid` (default) makes the bead a new body of the feature (the
  pieces of a weld united); `cosmetic` makes no body and changes no part:
  the weld's runs (a spot's circle) are the feature's curves, drawn in the
  view and listed by the `feature_curves` query as an Intersection Curve's
  are; drawing views draw the bead's outline ([Welds along curves, cosmetic
  beads on drawing
  views](drawing-views.md#welds-and-cosmetic-beads-on-drawing-views)).
