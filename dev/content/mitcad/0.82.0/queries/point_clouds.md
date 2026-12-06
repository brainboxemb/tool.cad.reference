{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "point_clouds",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/point_clouds.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/point_clouds.json)

Point clouds

## Native reference text

Point clouds

| Query | Fields | Result |
|---|---|---|
| `point_clouds` | — | per cloud, in the order inserted: `name`, `visible`, `occurrence`, `placement` ({`linear` row by row, `translation`}), `origin`, `file_name`, `file_points`, `count`, `colored`, `bounds` ([min, max] in design coordinates at the marker) |

## Point clouds

In the design file: `point_clouds` (`file/mod.rs`). The `.serp` import
brings a file's point clouds in as such items, and so does the
`.solidcraft` import (`core/import-solidcraft/docs/solidcraft.md`). A
design turned by Reorient turns each cloud's placement with its
component. When the cloud's occurrence, or one above it, is moved to
another parent ([Moving an occurrence to another
parent](commands-2.md#moving-an-occurrence-to-another-parent), mitcad#2265), the
cloud's `occurrence` follows it in the same undo step (`updated` names
the cloud), so it stays where it is in the design and a deviation kept of
it measures the same points.

## Point cloud tools

The point cloud tools (mitcad#2516; `core/model/src/point_cloud_tools`,
`core/model/src/document/point_cloud_tools.rs`, `api/point_clouds.rs`)
place a scan on the design, clean it and build a mesh of it. Each leaves
the cloud it works on as it is, except Align, which moves it. The places
they take (point pairs, a region, a crop box or lasso) are in the
design's coordinates at the marker, as the `point_clouds` query's
`bounds` are. Run inside a model job they report their progress and stop
when the job is cancelled. Refusals are in words.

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
