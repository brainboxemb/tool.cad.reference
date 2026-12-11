{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "composite_curve",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/composite_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/composite_curve.json)

Composite Curve

## Native reference text

## Composite Curve

`composite_curve` joins existing curves of several sources end to end
into one curve feature (GitHub mitcad/Mitcad#1327): curves of planar and
3D sketches, named and free edges of one body or several, and whole
curve features (an Intersection, Helix, Blend, Isoparametric or 3D
Equation Curve, another Composite Curve, any feature that makes a
curve). Later features take it as a [path](#paths) with `{"feature":
"F7"}`, as every curve feature: Sweep's path, guide rail and second
rail, Pipe's path, a Loft's rails and center line, Pattern on Path, a
construction plane or point along a path, and Project and Intersect in a
sketch, each with its own checks.

```json
{"type": "composite_curve",
 "curves": [{"sketch": "F2", "curve": "c3"},
            {"feature": "F3"},
            {"body": "F1.b0", "edge": "E{F1:bottom|F1:side0}"}],
 "chain": false, "reversed": false}
```

- `curves`: the picks in the order picked, each a curve of a sketch or a
  3D sketch (`{"sketch", "curve"}`), a named edge of a body (`{"body",
  "edge"}`), free edges of a surface body by their opening as a path's
  `openings` entry picks them (`{"body", "free_edges": {"opening",
  "faces", "at"}}`) or a whole curve feature (`{"feature"}`: all of its
  pieces, in its own order). Picks of one sketch, one body or one feature
  make one source. Empty: `pick the curves to join`; the same pick twice:
  `a curve is picked more than once: remove the repeated pick`; a feature
  that is no sketch or makes no curve: `a composite curve joins sketch
  curves, edges and curve features: …`. Whether a sketch still has a
  curve, or a body an edge, is the evaluation's, as for a Blend Curve.
- `chain` (Chain Selection): within each source, on every recompute, what
  that source's paths add: a planar sketch's curves joined end to end
  (construction curves only when picked), a 3D sketch's at its joints,
  a body's named edges met end to end where only one edge continues the
  chain (`Kernel::edges` and `curves_of`; an end where two or more meet
  stops it), a free edge's whole opening. A curve feature adds nothing.
  A piece reached twice within its source is taken once. It never looks
  into another source.
- `reversed`: runs the chain the other way; a closed chain keeps its
  start.
- The pieces are checked before they are joined, each refusal in words
  with the place marked (`places`, points): the same piece twice by what
  it is (the sketch and curve, the body and edge, the feature and its
  piece) or by its geometry, also through a nested Composite Curve or a
  chained pick (`the same curve is taken more than once: remove the
  repeated pick`); a closed piece among others (`a closed curve can only
  be a composite curve by itself: …`); two pieces where two or more
  points inside one lie on the other (`two of the curves overlap at the
  marked place: …`; one such point is a crossing, which is no join and is
  left to the feature that uses the curve); an end within the join
  tolerance of two points where ends meet that are apart (`ends of the
  curves lie too close together at the marked point to tell which of
  them join`); three or more ends at a point (`the curves do not make one
  chain: three or more of them meet at the marked point`); a gap wider
  than the join tolerance (`the curves do not make one chain: there is a
  gap between them at the marked ends`, the two nearest free ends marked;
  separate closed loops: `… they make separate loops`). Ends join within
  `curves::join_tolerance`, as every path's do (mitcad#3563). Nothing is
  bridged, trimmed, split or smoothed: each piece keeps its geometry and
  only turns as the chain runs; sharp corners stay.
- The chain runs as every path does (`path::chain_within`, [Paths](#paths)):
  from the free end of the first piece of the first pick when that piece
  ends the chain, else along that piece's own direction; a closed chain
  from that piece's start. A chained pick keeps its seed as its first
  piece, a curve feature its own first piece. The chain is joined again
  on every recompute, so the same picks give the same start and
  direction, also after saving and opening.
- A source that is gone fails the feature: `a picked sketch curve is
  gone: it was deleted from its sketch, or the sketch was suppressed or
  failed; pick the curves again`, `a picked edge is no longer on its
  body: pick the edges again` (the edge marked), `a picked free edge is
  no longer on its body: …`, `a picked curve feature has no curve: it was
  suppressed, removed or failed`, `the body of a picked edge has no
  result: …`. The messages a person reads name no ids or coordinates;
  the agents' detail does. Edges of bodies of other components are not
  taken (the feature's own component's, as a path's edges).
- The curve is the feature's curve, its pieces `F7:curve1`, `F7:curve2`,
  ... in order along it: the `feature_curves` query lists it, the view
  draws it in the Construction folder with a light bulb, and the design
  file keeps the definition as above (the curve is joined again, never
  stored). The 3D Equation Curve each piece comes from (the curve
  itself, a Move of it or a sketch curve projected from it, mitcad#3579)
  is kept with the curve, so that a Sweep's or a Pipe's path or a Loft's
  rail along the composite refuses a self-crossing equation curve's piece
  as it refuses the curve itself (`path::equation_sources`).
- A preview of a `composite_curve` reports its chain under
  `composite_curve`: `length` (mm, along its pieces), `closed`, `start`,
  `direction` (the unit tangent at the start), `end` and `pieces`; none
  when the chain failed. The panel's result line and Start, Direction
  and End markers read it.

Code: `core/model/src/features/composite_curve.rs` (`CompositeCurveDef`,
`compose`, `curve_run`), `core/model/src/features/path.rs`
(`curve_sources`), `core/model/src/document/datums.rs`
(`preview_composite_run`).
Tests: `composite_curve.rs` (the first-piece rule with an interior and a
last pick first, the same geometry in any order, a closed chain reversed
at an in-tolerance seam, gaps on both sides of the tolerance, branches,
overlaps, repeats, a crossing that is no join, ambiguous ends, a closed
piece, the definition's forms) and
`core/model-tests/features-curves/src/composite_curve_3866_tests.rs`
(mock kernel: a sketch line, a Blend Curve and a box edge swept and piped
along end to end; pick orders and Reverse; a source moved, the design
file, the source deleted; a pipe route of an XY and an XZ sketch; edges
of two boxes as a point's and a plane's path and projected in a sketch;
a Helix Curve with a straight 3D sketch leg piped; a closed 3D sketch
square by Chain Selection, reached twice, reversed; a nested Composite
Curve and a repeat through it; the refusals and their places; a free
edge and its whole opening; the preview's readout; a self-crossing 3D
Equation Curve refused through the composite as through itself) and
`core/model-tests/features-curves/src/composite_curve_consumers_3904_tests.rs`
(mitcad#3904, mock kernel: a composite of two bodies' edges as a Loft's
center line and rail and as Pattern on Path's path, both pieces taken;
composites as a Sweep's guide rail and second rail; Intersect in a
sketch crossing the second piece; a gap just inside the join tolerance
joined with the pieces unmoved and one just outside refused with its two
ends marked; a crossing inside two pieces that is no join, alone and
within a chain; ends too close to tell which join refused in words with
the end marked).
