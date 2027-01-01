{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "offset_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/offset_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/offset_curve.json)

Feature definitions \> offset\_curve

## Native reference text

### offset_curve

`offset_curve` makes a curve at a distance from a source, measured along a
face:

```json
{"type": "offset_curve", "source": {"feature": "F6"},
 "face": {"body": "F1.b0", "face": "F1:side0"}, "distance": "d", "flip": true}
```

- `source`: a path ([Paths](core.md#paths): edges of a body, sketch curves,
  a curve feature's curve, a 3D sketch's curves), lying on the face within
  0.01 mm (the import's geometric tolerance).
- `face`: the face the distance is measured along.
- `distance` (a length, a value or a parameter): positive to the left of
  the source's direction seen from outside the face (the face's normal
  out of the body crossed with the source's tangent), negative to the
  right; not zero. `flip` (left out when false) takes the other side.

The kernel (`Kernel::offset_curve_on_face`) offsets the source in smooth
runs, split where it turns at a corner (more than half a degree where two
of its curves meet; a closed source with corners starts at one). Along
each run it starts from places at most 0.5 mm apart (64 to 2000 of them),
goes from each across the face square to the source for the distance in
steps of at most 0.05 mm, each step turned into the surface's tangent
plane (a geodesic within the steps' accuracy, by the midpoint rule), and
fits one spline in the face's surface parameters through the places
reached. At a corner the runs' offsets are cut where they cross when the
source turns towards the offset's side, and joined by the corner's own
offset, an arc at the distance round the corner (places at most five
degrees apart), when it turns away; a closed source closes the same way.
Each piece is a B-spline within 1e-6 mm of the surface, and the feature's
curve is the pieces in order, `F5:curve1`, `F5:curve2`, … (one piece for a
smooth source), one path. It is a [curve feature](#curve-features).

Refusals in words, at evaluation: a source off the face (`the offset
curve's source does not lie on the face: pick a curve or an edge on it`),
an offset that runs off the face or into a hole (`the offset runs off the
face: the face cannot hold the curve at that distance on that side`), one
that folds over itself where the source bends more tightly than the
distance, and runs whose offsets never cross at a corner (`the offset's
sides meet nowhere at a corner of the source: its parts there are too
short for the distance`).

Code: `core/model/src/features/offset_curve.rs` (`OffsetCurveDef`),
`core/model-base/src/kernel.rs` (`Kernel::offset_curve_on_face`),
`geometry/src/curve_on_face.cpp` (`geometry::offset_curve_on_face`), the
bridge in `core/ffi-kernel/src/kernel/intersection_curve.rs`. Tests:
`core/model-tests/features-curves/src/curves_on_faces_3532_tests.rs` (an
offset following its parameter and Flip, through save/reopen, one off the
face), `geometry/tests/test_curve_on_face.cpp` (offsets along a cylinder,
a box's top and a sphere, the refusals), `cli.surface_curves_3532`.
