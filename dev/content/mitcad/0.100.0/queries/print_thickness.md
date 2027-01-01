{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "print_thickness",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/print_thickness.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/print_thickness.json)

Print analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "minimum": 0.8,
  "query": "print_thickness",
  "triangles": false
}
```

## Native reference text

Print analysis

| Query | Fields | Result |
|---|---|---|
| `print_thickness` | `bodies`, `minimum` (0.8), `deviation`, `triangles` (true; false: the summary only), `max_triangles` (at most this many pieces per body) | `minimum`, `bodies`: [{`body`, `name`, `thinnest` (mm, or `null` when no ray met the other side: an open mesh), `at` (the point of the thinnest wall on the surface, or `null`), `to` (the point on its other side), `regions` (connected groups of the thin pieces), `thin_triangles` (how many pieces), `triangles` (where the walls are under the minimum, as above: a thin triangle of the mesh whole, or the thin pieces of one thin only in part; left out with `"triangles": false`), `truncated` (true when `max_triangles` left some out)}], `thinnest`, `at`, `regions`, `thin_triangles` (and `truncated`) of all of them. Over MCP `triangles` is false unless the query gives it |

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

## Thickness analysis

The walls under the minimum are Print Analysis' thin walls for that
minimum (`print_thickness`' pieces and regions: pieces that touch, and
the two sides of one wall); the walls over the maximum are the pieces
whose wall is above it, their regions the triangles holding them that
share a corner, and the two sides of one wall. A wall equal to a limit is
within it. A body is analysed where Print Analysis analyses it (its first
shown occurrence, else its first), so places and pieces are in design
coordinates. A body that is gone or a mesh the kernel cannot make answers
`{"error": ...}`; limits out of range or an unknown field are refused.
It runs as a model job; the rays stop when the job is cancelled. The
walls are kept by the body's shape, its placement, the mesh tolerance and
the minimum, and the answer also by the maximum (the print cache), so a
new maximum or scale casts no ray (the walls near a new maximum are
measured on the exact faces) and showing an analysis again computes
nothing. `model_render`'s `thickness_analysis` overlay (docs/mcp.md,
Overlays) draws the same walls.

## Manufacturing check

A `thin_wall`'s and a `narrow_slot`'s `measured` is the wall's or slot's
own, measured on the exact faces: the same number as `print_thickness`
gives ([Print analysis](printing.md#print-analysis)).

## Print analysis

- **Cancellation:** run inside a model job (`Document::attach_job`, the
  job's `RecomputeMonitor`, [Progress and
  cancellation](core.md#progress-and-cancellation)), `print_overhangs` and
  `print_thickness` check the job between bodies and the rays check it
  every 256 triangles; a canceled one is rejected with `the computation
  was canceled` and keeps nothing. Without a job (`mitcad-cli`) they run
  to the end.
