{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "contact_check",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/contact_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/contact_check.json)

Motion studies and contact sets

## Native reference text

Motion studies and contact sets

| Query | Fields | Result |
|---|---|---|
| `contact_check` | | `overlaps`: the pairs of the active sets that pass through each other at the marker (`set`, `volume`, `bodies`) |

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
