{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "draft_analysis",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/draft_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/draft_analysis.json)

Draft analysis

## Native reference text

Draft analysis

| Query | Fields | Result |
|---|---|---|
| `draft_analysis` | `bodies` (all at the marker when empty or left out), `pull`, `occurrence`, `flip`, `angle` (1) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the areas only) | `pull` (unit, design coordinates), `angle`, `bodies`: [{`body`, `name`, `area`, `positive_area`, `under_area`, `negative_area` (mm²), `positive_share`, `under_share`, `negative_share` (0 to 1), `triangles`: {`positive`, `under`, `negative`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and the three shares of all of them |

## Long live queries as model jobs

A live `model_query` (docs/mcp.md) reads the window's document on its UI
thread. The analyses that check exact geometry across many bodies or many
positions run on the model's worker as a model job instead, as the
application's own analyses do: `interference`, `assembly_path`,
`contact_check`, `print_overhangs`, `print_thickness`, `print_min_gap`,
`draft_analysis`, `point_cloud_deviation`, `min_radius_analysis`,
`accessibility_analysis` (mitcad#2638) and `thickness_analysis`
(`mitcad_mcp::query_jobs::JOB_QUERIES`; the bridge's `mcp_query_job`
names the job of a checked query, empty for one read inline). Their
result is the same as read inline; quick reads stay inline, since a job
stops the background evaluation while it runs.
