{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "point_cloud_points",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/point_cloud_points.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/point_cloud_points.json)

Point clouds

## Native reference text

Point clouds

| Query | Fields | Result |
|---|---|---|
| `point_cloud_points` | `name` | `name`, `count`, `points` (base64 of little-endian 32-bit floats, x, y, z per point from the origin), `linear` and `translation` (the transform into the design, the origin included), `colors` (base64 of r, g, b bytes per point, or null) |
