{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "point_cloud_deviation",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/point_cloud_deviation.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/point_cloud_deviation.json)

Point clouds

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "cloud": "PointCloud1",
  "query": "point_cloud_deviation",
  "tolerance": 0.1,
  "worst": 5
}
```

## Native reference text

Point clouds

| Query | Fields | Result |
|---|---|---|
| `point_cloud_deviation` | as [Point Cloud Deviation](#point-cloud-deviation) below | the statistics |

## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis`, `thickness_analysis` and `manufacturing_check`
(unless its `check` is `false`)
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). So does
`sheet_folding` when it looks for a collision (`"collision": true`); a
stage alone is read inline. Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |
