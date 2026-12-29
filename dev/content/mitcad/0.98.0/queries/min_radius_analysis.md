{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "min_radius_analysis",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/min_radius_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/min_radius_analysis.json)

Minimum radius analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "limit": 1,
  "query": "min_radius_analysis",
  "triangles": false
}
```

## Native reference text

Minimum radius analysis

| Query | Fields | Result |
|---|---|---|
| `min_radius_analysis` | `bodies`, `faces` as above (every body at the marker but a [reference wing](solid-features.md#wing-structure-ribs-and-spars-made-to-a-wing) when both are empty or left out), `limit` (mm; none when left out), `deviation` (mm, the marked faces' mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `smallest` (mm, the smallest radius of all, null when no face bends), `at` (where it is, design coordinates), `body`, `body_name`, `face` (its face's name), `limit`, `under_count` and `under_area` (the faces under the limit, their exact area in mm²), `bodies`: [{`body`, `name`, `faces` (how many were analysed), `smallest`, `at`, `face`, `under_count`, `under_faces` (their names), `under_area`, `triangles`: the marked faces' triangles [[x, y, z, x, y, z, x, y, z], …]}] |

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
