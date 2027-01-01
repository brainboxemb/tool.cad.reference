{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "draft_analysis",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/draft_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/draft_analysis.json)

Draft analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "pull": {
    "body": "F2.b0",
    "face": "F2:end_a"
  },
  "query": "draft_analysis",
  "triangles": false
}
```

## Native reference text

Draft analysis

| Query | Fields | Result |
|---|---|---|
| `draft_analysis` | `bodies` (all at the marker when empty or left out), `pull`, `occurrence`, `flip`, `angle` (1), `refinement` (`"medium"`) as above, `deviation` (mm; replaces the refinement's surface deviation), `triangles` (true; false: the areas only) | `pull` (unit, design coordinates), `angle`, `bodies`: [{`body`, `name`, `area`, `positive_area`, `under_area`, `negative_area` (mm²), `positive_share`, `under_share`, `negative_share` (0 to 1), `triangles`: {`positive`, `under`, `negative`: [[x, y, z, x, y, z, x, y, z], …]}, `triangle_faces`: {`positive`, `under`, `negative`: [the face each triangle lies on, by its place among the body's faces, …]}, `mesh` (true for a mesh body, whose one face has every triangle; else left out)}], and `area`, the three areas and the three shares of all of them |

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

## Silhouette Curve from a draft analysis

- A body or a pull reference that is gone answers `{"error": ...}`, as
  `draft_analysis` does.

## Linear and radial dimension of a body's faces

- The size a body has is `measure`'s `between.offset` of two faces and
  `a.circle.radius` of one ([Measure in the
  design](construction-measure.md#measure-in-the-design)). The draft of the
  edited faces along a pull direction is the `draft_analysis` query.
