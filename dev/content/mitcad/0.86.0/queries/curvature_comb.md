{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "curvature_comb",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/curvature_comb.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/curvature_comb.json)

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

## Undefined curvature in the curvature comb

Each comb of the `curvature_comb` query ("Curvature comb", and its 3D
sketch curves and tightest bends of mitcad#3636) also says `undefined`:
true where the curve stands still somewhere (zero speed, as a spline
whose two control points lie at one place has at its end or at a knot) or
its derivatives are not numbers, read at its ends, exactly at each knot
and at every place of the walk the tightest bend is found on. There the
curvature has no value, so the curve's smallest radius cannot be told:
Measure's *Smallest radius of curvature* (app/COMMANDS.md "Measure's
sketch curves, chains and coordinates") reads its comb's `straight`
first (∞), then `undefined` (unavailable), else `tightest` (its radius and
point). Nothing else of the comb changes: its teeth, inflections,
`tightest` and `smallest` are as before, and Curvature Comb draws as
before.

```json
{"query": "curvature_comb", "teeth": 2, "items": [{"sketch": "F2", "curve": "c27"}]}
→ {"combs": [{"item": 0, "kind": "sketch_curve", "straight": false, "undefined": false,
              "tightest": {"t": 0.41, "point": [-40.2, 17.3, 8.6], "curvature": 0.071, "radius": 14.1}, …}], …}
```

Code: `core/model/src/curvature_comb.rs` (`Bendable::undefined`,
`Comb::undefined`), `core/model-api/src/curvature_comb.rs` (`comb_json`).
Tests: `core/model/src/curvature_comb.rs`
(`a_curve_that_stands_still_has_undefined_curvature`) and
`core/model-tests/analysis/src/curvature_comb_3702_tests.rs` (still,
bent and straight splines by their geometry; a 2D sketch's fit point
spline and a 3D sketch's spline).
