{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "point_cloud_points",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/point_cloud_points.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/point_cloud_points.json)

Point clouds

## Upstream example (not replay-verified)

```json
{
  "max_points": 10000,
  "name": "PointCloud1",
  "query": "point_cloud_points"
}
```

## Native reference text

Point clouds

| Query | Fields | Result |
|---|---|---|
| `point_cloud_points` | `name`, `max_points` (at least 1: the points thinned further, every n-th) | `name`, `count` (the points given), `cloud_count` (the cloud's points), `step` (every `step`-th point given), `points` (base64 of little-endian 32-bit floats, x, y, z per point from the origin; a full import's display sample), `linear` and `translation` (the transform into the design, the origin included), `colors` (base64 of r, g, b bytes per point, or null) |
