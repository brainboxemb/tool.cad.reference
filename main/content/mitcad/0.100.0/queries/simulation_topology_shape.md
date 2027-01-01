{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "simulation_topology_shape",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/simulation_topology_shape.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/simulation_topology_shape.json)

Topology studies

## Upstream example (not replay-verified)

```json
{
  "query": "simulation_topology_shape",
  "study": "Bracket",
  "threshold": 0.5
}
```

## Native reference text

Topology studies

| Query | Fields | Answer |
|---|---|---|
| `simulation_topology_shape` | `study`, `threshold`, `smoothing` (the study's when left out) | `{"solved": false}` before a solve; else `current`, `threshold`, `points` and `triangles` (flat lists, counter-clockwise from outside), `volume` (mm³), `dropped` (pieces smaller than eight voxels left out) |
