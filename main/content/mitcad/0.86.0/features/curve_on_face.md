{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "curve_on_face",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/curve_on_face.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/curve_on_face.json)

Curves on faces, offset curves and plane sections

## Native reference text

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

**`curve_on_face`**: a free curve through fit points on one face.

```json
{"type": "curve_on_face", "face": {"body": "F1.b0", "face": "F1:side0"},
 "points": [[7.0710678118654755, -7.0710678118654755, 15], [10, 0, 15], [7.0710678118654755, 7.0710678118654755, 15]]}
```

- `face`: a face of a body of the feature's component, or of another
  component's body with `links` (the second round of mitcad#3532): `{"F7.b0":
  {"source": "O1"}}`, the body linked from the occurrence it was picked
  at, as an Isoparametric Curve's face (mitcad#2554). The body is read in
  its component and moved, with the points, into the feature's
  coordinates by the placements at its point of the timeline; only the
  face's body may be linked. Copy, Move to Component, Save as Component,
  Reparent and Replace Component carry the link as they carry an
  Isoparametric Curve's.
- `points`: 2 to 200 points in order, in the coordinates of the face's
  body (where the view's clicks give them: the linked component's for a
  linked face); none twice in a row, all finite. Reorient Design turns
  them with the design (with the linked component for a linked face).
- The kernel (`Kernel::curve_on_face`) takes each point to the face's
  point nearest to it and lays a spline through them in the face's own
  surface parameters (chord-length spaced, continuous across a periodic
  surface's seam), so the curve lies on the surface all along; the 3D
  curve is a B-spline within 1e-6 mm of it. A face of several pieces
  takes the piece nearest to the first point.
- Refusals in words: fewer than two points (`a curve on a face needs at
  least two points on the face`), two points at one place, a reference
  that is no face; at evaluation, a curve that runs outside the face
  between two points (`the curve leaves the face between its points: it
  would cross a hole or the face's boundary; move or add points so that
  it stays on the face`, placed on the face).

**`offset_curve`**: a curve at a distance from a source, measured along a
face.

```json
{"type": "offset_curve", "source": {"feature": "F6"},
 "face": {"body": "F1.b0", "face": "F1:side0"}, "distance": "d", "flip": true}
```

- `source`: a path ([paths](#paths): edges of a body, sketch curves, a
  curve feature's curve, a 3D sketch's curves), lying on the face within
  0.01 mm (the import's geometric tolerance, mitcad#224).
- `face`: the face the distance is measured along.
- `distance` (a length, a value or a parameter): positive to the left of
  the source's direction seen from outside the face (the face's normal
  out of the body crossed with the source's tangent), negative to the
  right; not zero. `flip` (left out when false) takes the other side.
- The kernel (`Kernel::offset_curve_on_face`) offsets the source in
  smooth runs, split where it turns at a corner (more than half a degree
  where two of its curves meet; a closed source with corners starts at
  one). Along each run it starts from places at most 0.5 mm apart (64 to
  2000 of them), goes from each across the face square to the source for
  the distance in steps of at most 0.05 mm, each step turned into the
  surface's tangent plane (a geodesic within the steps' accuracy, by the
  midpoint rule), and fits one spline in the face's surface parameters
  through the places reached. At a corner (the second round of
  mitcad#3532) the runs' offsets are cut where they cross when the source
  turns towards the offset's side, and joined by the corner's own
  offset, an arc at the distance round the corner (places at most five
  degrees apart), when it turns away; a closed source closes the same
  way. Each piece is a B-spline within 1e-6 mm of the surface, and the
  feature's curve is the pieces in order, `F5:curve1`, `F5:curve2`, …
  (one piece for a smooth source), one path.
- Refusals in words, at evaluation: a source off the face (`the offset
  curve's source does not lie on the face: pick a curve or an edge on
  it`), an offset that runs off the face or into a hole (`the offset runs
  off the face: the face cannot hold the curve at that distance on that
  side`), one that folds over itself where the source bends more tightly
  than the distance, and runs whose offsets never cross at a corner
  (`the offset's sides meet nowhere at a corner of the source: its parts
  there are too short for the distance`).

**Plane sections in `intersection_curve`.** An input of faces and bodies
(`{"geometry": [...]}`) may instead hold one origin plane, construction
plane or fixed plane by itself: `{"geometry": ["F9"]}`, `{"geometry":
["xy"]}`. The curve is then where the plane cuts the other input's faces
and bodies (`Kernel::section_curves` of each body, of its picked faces
where faces are picked, as a sketch's Intersect takes it), joined into one
curve from its end nearer to the origin, as the faces-and-bodies form's
is. It follows the plane and the bodies. Refused: a plane beside faces or
bodies in one input, both inputs planes (`both inputs are planes, which
meet in a straight line: …`), a construction feature that is no plane;
at evaluation a plane that cuts nothing (`the plane does not cut the faces
or bodies: they have no curve in common`). Sketch Intersect stays the way
to put a section into a sketch.

Code: `core/model/src/features/curve_on_face.rs` (`CurveOnFaceDef`),
`core/model/src/features/offset_curve.rs` (`OffsetCurveDef`),
`core/model/src/features/intersection_curve.rs` (`IntersectionCurveDef::section`),
`core/model-base/src/kernel.rs` (`Kernel::curve_on_face`,
`Kernel::offset_curve_on_face`), `geometry/src/curve_on_face.cpp`
(`geometry::curve_on_face`, `geometry::offset_curve_on_face`), the bridge
in `core/ffi/src/kernel/intersection_curve.rs`. Tests:
`core/model-tests/features-curves/src/curves_on_faces_3532_tests.rs` (the
mock kernel: the curve through its points, a Pipe and a Surface Sweep
along it, a Timeline edit and save/reopen, the refusals; an offset
following its parameter and Flip, through save/reopen, one off the face;
a construction plane's section following the plane, the refusals),
`geometry/tests/test_curve_on_face.cpp` (`geometry.curve_on_face`: arcs on
a cylinder across its seam, a trimmed B-spline face, a hole refused;
offsets along a cylinder, a box's top and a sphere, the refusals),
`tools/cli/tests/surface_curves_3532.json` and
`surface_curves_3532_reopened.json` (`cli.surface_curves_3532` and
`cli.surface_curves_3532_reopened`: the real kernel on a cylinder with a
window through its side, each curve a pipe's path, through Timeline edits
and save/reopen).
