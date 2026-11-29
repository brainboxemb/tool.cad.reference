{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "draft_analysis",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/draft_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/draft_analysis.json)

Draft analysis

## Native reference text

Draft analysis

| Query | Fields | Result |
|---|---|---|
| `draft_analysis` | `bodies` (all at the marker when empty or left out), `pull`, `occurrence`, `flip`, `angle` (1) as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the areas only) | `pull` (unit, design coordinates), `angle`, `bodies`: [{`body`, `name`, `area`, `positive_area`, `under_area`, `negative_area` (mm²), `positive_share`, `under_share`, `negative_share` (0 to 1), `triangles`: {`positive`, `under`, `negative`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and the three shares of all of them |
