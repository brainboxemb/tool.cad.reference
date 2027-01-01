{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "thickness_analysis",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/thickness_analysis.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/thickness_analysis.json)

Thickness analysis

## Upstream example (not replay-verified)

```json
{
  "bodies": [
    "F2.b0"
  ],
  "minimum": 1.5,
  "query": "thickness_analysis",
  "rules": false,
  "triangles": false
}
```

## Native reference text

Thickness analysis

| Query | Fields | Result |
|---|---|---|
| `thickness_analysis` | `bodies` (every body at the marker when empty or left out), `minimum`, `maximum`, `rules`, `scale` as above, `deviation` (mm, the mesh; the 3MF export's 0.03 when left out), `triangles` (true; false: the numbers only) | `minimum`, `minimum_from`, `maximum` (null for none), `maximum_from`, `scale`, `low` and `high` (the colour scale's ends, mm), `thinnest` (mm) with `thinnest_at` (the sample point), `thinnest_to` (the other side), `thinnest_body` and `thinnest_body_name`, `thickest` likewise, `area` (mm²), `thin_area` and `thin_regions` (the walls under the minimum: their area and connected groups), `thick_area` and `thick_regions` (over the maximum; 0 without one), `bodies`: [{`body`, `name`, `area`, `thinnest`, `thinnest_at`, `thinnest_to`, `thickest`, `thickest_at`, `thickest_to`, `thin_area`, `thin_regions`, `thin_pieces`, `thick_area`, `thick_regions`, `thick_pieces`, `pieces` (their count), `mesh`: {`positions`: 9 numbers per piece, `values`: each piece's wall in mm, null where its ray met no other side}, `thin`: the walls under the minimum [[x, y, z, x, y, z, x, y, z], …]}] |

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
