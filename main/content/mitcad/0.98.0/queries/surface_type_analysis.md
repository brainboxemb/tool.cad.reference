{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "surface_type_analysis",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/surface_type_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/surface_type_analysis.json)

Surface type analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "query": "surface_type_analysis",
  "triangles": false
}
```

## Native reference text

Surface type analysis

| Query | Fields | Result |
|---|---|---|
| `surface_type_analysis` | `bodies` (all at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) when empty and no `faces`), `faces`, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `bodies`: [{`body`, `name`, `faces`, `area` (mm²), `classes`: [{`class`, `faces`, `spline_faces`, `area`, `share` (0 to 1)}, … all seven in the order above], `triangles`: {class: [[x, y, z, x, y, z, x, y, z], …], one list per class}}], and `faces`, `area` and `classes` of all of them |
