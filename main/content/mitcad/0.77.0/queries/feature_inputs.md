{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "feature_inputs",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/feature_inputs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/feature_inputs.json)

Feature inputs

## Native reference text

Feature inputs

| Query | Fields | Result |
|---|---|---|
| `feature_inputs` | `uid` (the feature) | `uid`, `name`, `stored` (whether the feature's last build kept inputs), `edges` (the picked edges, one polyline each: `[[x, y, z], …]`, millimetres in the feature's component; empty when none are kept) |

## Weld

Joint edges are straight lines or circular arcs (a round tube's end): a
straight weld is its section extruded along the edge, a round one the
section revolved about the circle's axis. The parts keep their ids and
are not modified, but by a solid groove weld's preparation. The weld's
result keeps its joint edges, its welds along them and their totals in
its inputs (`feature_inputs` lists the welds' runs as polylines in
`edges`), which the `welds` query, the lists and drawings read; welds are
not kept in the result store (their runs are made again on opening).
