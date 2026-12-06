{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "point_cloud_points",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/point_cloud_points.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/point_cloud_points.json)

Point clouds

## Native reference text

Point clouds

| Query | Fields | Result |
|---|---|---|
| `point_cloud_points` | `name` | `name`, `count`, `points` (base64 of little-endian 32-bit floats, x, y, z per point from the origin), `linear` and `translation` (the transform into the design, the origin included), `colors` (base64 of r, g, b bytes per point, or null) |

## Survey point clouds

**Queries.** `point_clouds` gives a full import's `count` (every point),
`"stored": true` and `"missing": true` while its file is not found.
`point_cloud_points` gives a full import's display sample; `max_points`
thins any cloud's points further (`step`); `count` is the points given,
`cloud_count` the cloud's. Align Point Cloud, Point Cloud Deviation and
Reconstruct Mesh work on a full import's display sample within their own
limits. `filter_point_cloud` with only `crop_box` and/or `lasso` reads
every point a chunk at a time (with a kept-inside box only the chunks
whose box meets it) and makes a new full cloud; with outliers or
smoothing it works on an even sample of at most 20000000 points and makes
a cloud in the design (`sampled` gives the sample's size, 0 otherwise).
