{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "curvature_comb",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/curvature_comb.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/curvature_comb.json)

Curvature comb

## Native reference text

Curvature comb

| Query | Fields | Result |
|---|---|---|
| `curvature_comb` | `items` (below), `teeth` (per curve, 2 to 1000; 50), `scale` (mm per 1/mm; left out: the longest tooth of all the combs is `size` times a quarter of the diagonal of the box round the teeth's points), `size` (1, above 0), `in_sketch` (false) | `scale` (the one used), `teeth`, `inflections` (how many in all), `combs`: one per curve, in the items' order: {`item` (its index), `kind` (`sketch_curve`, `edge` or `geometry`), `closed`, `straight`, `length` (mm), `max_curvature` (1/mm), `min_radius` (mm; null when straight), `teeth`: [{`t` (the curve's parameter), `point`, `tip` ([x, y, z]), `curvature`}], `inflections`: [{`t`, `point`}]}, or {`item`, `error`} for an item that cannot be combed |

## Curvature comb

In the application: Inspect › Curvature Comb for picked sketch curves and
edges, and sketch mode's Curvature comb option (app/COMMANDS.md
"Curvature Comb"). Code: `core/model/src/curvature_comb.rs` (`comb`,
`sketch_curve_comb`, `curve3_comb`, `auto_scale`),
`core/model-api/src/curvature_comb.rs` (the query),
`core/model-api/src/analysis.rs` (`picked_edge_curves`,
`component_placement`). Tests: `core/model/src/curvature_comb.rs` (a
circle's teeth all 1/r times the scale outside it, a line and a straight
spline without a comb, an S-shaped Bézier's one inflection at t = 0.5, a
tilted circle edge, a helix, the automatic scale, a moved comb),
`core/model-tests/analysis/src/curvature_comb_tests.rs` (the query on
sketch curves in the design's and the sketch's coordinates, an edge's
B-spline and circle on the mock kernel, geometry items, refusals), the
app unit test `curvature_comb` and the UI tests
`tools/ui-curvature-comb-test.sh`, `app.ui-windows-curvature-comb` and
`app.ui-macos-curvature-comb`.

## Curvature comb: 3D sketch curves, tightest bends, a radius limit and a reading

The `curvature_comb` query ("Curvature comb" above) also combs a 3D
sketch's curves, gives each comb's tightest bend and the smallest radius
of all, the portions under a radius limit and the radius at one place;
and a Curvature Comb can be kept as an analysis.
