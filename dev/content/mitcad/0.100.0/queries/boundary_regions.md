{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "boundary_regions",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/boundary_regions.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/boundary_regions.json)

Feature definitions \> boundary\_fill \> Boundary regions query

## Native reference text

Feature definitions > boundary_fill > Boundary regions query

| Query | Fields | Result |
|---|---|---|
| `boundary_regions` | `tools`, `planes`, `points` (as the feature's) | `regions` [{`point`, `min`, `max`}], `places` (one per point): `{"region": i}`, `{"on_face": true}` or `{"open": true, "gap": [...]}` |

#### Feature definitions > boundary_fill > Boundary regions query

The closed regions of tools and planes for the panel, at the timeline
marker, with points placed among them
(`core/model-api/src/boundary_regions.rs`):

```json
{"query": "boundary_regions", "tools": ["F2.b0", "F4.b0"], "planes": ["F9"], "points": [[10, 10, 15]]}
→ {"regions": [{"point": [10, 10, 15], "min": [0, 0, 5], "max": [20, 20, 25]}],
   "places": [{"region": 0}]}
```

Each region has a point inside it (its centre of mass where that is
inside), in the order of the points (x, then y, then z). The regions are
those of the faces (as with a surface or a plane among the tools) also
for solids alone, whose cell holding such a point may be larger.
