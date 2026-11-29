{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "print_thickness",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/print_thickness.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/print_thickness.json)

Print analysis

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_thickness` | `bodies`, `minimum` (0.8), `deviation`, `triangles` (true; false: the summary only, mitcad#689), `max_triangles` (at most this many pieces per body) | `minimum`, `bodies`: [{`body`, `name`, `thinnest` (mm, or `null` when no ray met the other side: an open mesh), `at` (the point of the thinnest wall on the surface, or `null`), `to` (the point on its other side), `regions` (connected groups of the thin pieces), `thin_triangles` (how many pieces), `triangles` (where the walls are under the minimum, as above: a thin triangle of the mesh whole, or the thin pieces of one thin only in part; left out with `"triangles": false`), `truncated` (true when `max_triangles` left some out)}], `thinnest`, `at`, `regions`, `thin_triangles` (and `truncated`) of all of them. Over MCP `triangles` is false unless the query gives it |

## Print analysis

- **Cancellation:** run inside a model job (`Document::attach_job`, the
  job's `RecomputeMonitor`, [Progress and
  cancellation](#progress-and-cancellation)), `print_overhangs` and
  `print_thickness` check the job between bodies and the rays check it
  every 256 triangles; a cancelled one is rejected with `the computation
  was cancelled` and keeps nothing. Without a job (`mitcad-cli`) they run
  to the end.
