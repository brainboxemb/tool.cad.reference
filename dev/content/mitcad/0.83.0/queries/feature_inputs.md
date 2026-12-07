{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "feature_inputs",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/feature_inputs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/feature_inputs.json)

Feature inputs

## Native reference text

Feature inputs

| Query | Fields | Result |
|---|---|---|
| `feature_inputs` | `uid` (the feature) | `uid`, `name`, `stored` (whether the feature's last build kept inputs), `edges` (the picked edges, one polyline each: `[[x, y, z], …]`, millimetres in the feature's component; empty when none are kept) |

## Weld

A straight weld is its section extruded along its joint edge, a round
one (a round tube's end) the section revolved about the circle's axis,
one along any other curve (a spline, an ellipse) the section swept along
the edge (mitcad#2745, below). The parts keep their ids and
are not modified, but by a solid groove weld's preparation. The weld's
result keeps its joint edges, its welds along them and their totals in
its inputs (`feature_inputs` lists the welds' runs as polylines in
`edges`), which the `welds` query, the lists and drawings read; welds are
not kept in the result store (their runs are made again on opening).

## Welds along curves, cosmetic beads on drawing views

- **Cosmetic beads on drawing views.** A cosmetic bead has no body for
  the view to project, so the weld keeps its outline (`feature_inputs`'
  `weld.bead`: polylines in the first part's coordinates: each corner of
  a weld's section carried along it, but the corner on the joint edge,
  which is the part's own edge; the section at each end of a weld, not
  where a corner's wrap goes on or the weld closes round; the corners'
  wraps; the spots' circles), and every view that shows the first part
  draws it, placed as that part is: with the visible pen where it is seen,
  dashed where the parts hide it (only in a view that shows hidden lines),
  and not at all where a section view cuts it away. A piece of a line (1 mm
  on the sheet at most) is hidden when the segment from its middle towards
  the eye crosses a shown body's faces (a toe lying on a face that faces
  the eye is seen). A weld whose first part is of another component is
  drawn where the view shows that part through the occurrences its link
  names below the weld's component. Solid beads are drawn as the bodies
  they are, as before.
