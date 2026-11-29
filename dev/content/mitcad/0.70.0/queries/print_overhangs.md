{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "print_overhangs",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/print_overhangs.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/print_overhangs.json)

Print analysis

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_overhangs` | `bodies`, `down` ([x, y, z], any length) or `bed_face` (a face reference; not both; neither: [0, 0, −1]), `angle` (45), `deviation` (mm; the 3MF export's 0.03 when left out) | `down` (unit), `angle`, `bodies`: [{`body`, `name`, `area` (mm²), `overhang_area` (mm²), `share` (0 to 1), `triangles`: [[x, y, z, x, y, z, x, y, z], …]}], `overhang_area`, `area` and `share` of all of them |

## Print analysis

- **Cancellation:** run inside a model job (`Document::attach_job`, the
  job's `RecomputeMonitor`, [Progress and
  cancellation](#progress-and-cancellation)), `print_overhangs` and
  `print_thickness` check the job between bodies and the rays check it
  every 256 triangles; a cancelled one is rejected with `the computation
  was cancelled` and keeps nothing. Without a job (`mitcad-cli`) they run
  to the end.
