{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "curvature_comb",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/curvature_comb.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/curvature_comb.json)

Curvature comb

## Native reference text

Curvature comb

| Query | Fields | Result |
|---|---|---|
| `curvature_comb` | `items` (below), `teeth` (per curve, 2 to 1000; 50), `scale` (mm per 1/mm; left out: the longest tooth of all the combs is `size` times a quarter of the diagonal of the box round the teeth's points), `size` (1, above 0), `in_sketch` (false), `limit` (mm, above 0), `read` (`{"item", "at"}`) | `scale` (the one used), `teeth`, `inflections` (how many in all), `smallest`, `limit` (echoed), `reading`, `combs`: one per curve, in the items' order: {`item` (its index), `kind` (`sketch_curve`, `edge` or `geometry`), `closed`, `straight`, `undefined`, `length` (mm), `max_curvature` (1/mm), `min_radius` (mm; null when straight), `tightest`, `under` (with `limit`), `teeth`: [{`t` (the curve's parameter), `point`, `tip` ([x, y, z]), `curvature`, `under` (with `limit`)}], `inflections`: [{`t`, `point`}]}, or {`item`, `error`} for an item that cannot be combed |

## Analyses

Analyses kept in the document (`core/model/src/document/analyses.rs`): the
browser's Analysis folder. Each is a `def` with a `type`:

| `type` | Default names | What it is | The `analyses` query adds |
|---|---|---|---|
| `section` | `Section1`, … | [Section Analysis](#section-analysis) | `section` {`origin`, `normal`} |
| `print` | `Print1`, … | a [print analysis](printing.md#print-analysis): its bodies, bed face and settings | `down` (the print direction at the marker) |
| `draft` | `Draft1`, … | a [draft analysis](#draft-analysis): its bodies, pull direction, flip, angle and refinement | `pull_direction` (the unit pull at the marker) |
| `point_cloud_deviation` | `Deviation1`, … | a [point cloud deviation](import-export.md#point-cloud-deviation): its cloud, body, faces, tolerance, sample count, sign and colour limit | — |
| `min_radius` | `MinRadius1`, … | a [minimum radius analysis](#minimum-radius-analysis) | — |
| `minimum_distance` | `MinDistance1`, … | a [minimum distance](#minimum-distance): its two selections' picks and its clearance | — |
| `zebra`, `curvature`, `isocurve`, `environment` | `Zebra1`, `Curvature1`, `Isocurves1`, `Environment1`, … | a [surface quality analysis](#surface-quality-analyses): its bodies and faces and its settings | a Zebra's `stripe_direction` |
| `accessibility` | `Accessibility1`, … | an [accessibility analysis](#accessibility-analysis): its bodies, method, direction or plane, flip, tool radius and obstacles | `approach` (where the tool comes from at the marker) |
| `interference` | `Interference1`, … | an [interference check](#interference) | — |
| `thickness` | `Thickness1`, … | a [thickness analysis](#thickness-analysis) | `limits` |
| `manufacturing` | `Manufacturing1`, … | a [manufacturing check](#manufacturing-check) | — |
| `curvature_comb` | `CurvatureComb1`, … | a [curvature comb](#curvature-comb) | — |
| `symmetry` | `Symmetry1`, … | a [symmetry check](#symmetry-check) | `plane` {`origin`, `normal`} |
| `surface_type` | `SurfaceType1`, … | a [surface type analysis](#surface-type-analysis): its bodies and faces | — |
| `tolerance_stack` | `ToleranceStack1`, … | a [tolerance stack](#tolerance-stack): its chain of dimensions, direction, gap and target | — |

## Curvature comb

```json
{"query": "curvature_comb", "teeth": 2, "items": [{"sketch": "F2", "curve": "c27"}]}
→ {"combs": [{"item": 0, "kind": "sketch_curve", "straight": false, "undefined": false,
              "tightest": {"t": 0.41, "point": [-40.2, 17.3, 8.6], "curvature": 0.071, "radius": 14.1}, …}], …}
```

**Kept as an analysis** (`add_analysis`, `edit_analysis`; files):
`{"type": "curvature_comb", "curves": [...], "teeth": 50, "size": 1,
"limit": 5}`, named `CurvatureComb<n>`: `curves` sketch curves (`{"sketch",
"curve"}`, of 2D or 3D sketches) and edges (`{"body", "edge"}`), each
with its `occurrence` when its component is placed more than once;
`teeth` (2 to 1000) and `size` (above 0) left out of files at their
defaults, `limit` left out when none. It is drawn while shown (one shown
at a time, as every drawn analysis); the `analyses` query's `error` says,
in words, how many of its curves are not in the design at the timeline
marker (a sketch not computed there or without the curve, a body without
the edge, an occurrence that no longer places its component). A
reorientation keeps it; moving an occurrence into another component
rewrites its curves' occurrence paths.

In the application: Inspect › Curvature Comb for picked sketch curves and
edges, and sketch mode's Curvature comb option (app/COMMANDS.md
"Curvature Comb"). Code: `core/model-leaves/src/curvature_comb.rs` (`comb`,
`sketch_curve_comb`, `curve3_comb`, `auto_scale`; `Bendable`:
`tightest`, `under`, `nearest`, `reading`, `undefined`, `comb`;
`Comb::limit_by`, `Comb::undefined`),
`core/model/src/document/curvature_comb_analysis.rs`
(`CurvatureCombAnalysis`, `CombPick`, `Document::curvature_comb_check`),
`core/model-api/src/curvature_comb.rs` (the query, `comb_json`),
`core/model-api/src/analysis.rs` (`picked_edge_curves`,
`component_placement`). Tests: `core/model-leaves/src/curvature_comb.rs` (a
circle's teeth all 1/r times the scale outside it, a line and a straight
spline without a comb, an S-shaped Bézier's one inflection at t = 0.5, a
tilted circle edge, a helix, the automatic scale, a moved comb; the vertex
of a parabola found between sparse teeth, an end, a seam and a tie, knots
from either side against a dense walk, a limit's refined ends and
equality, a short bump under the limit without a tooth, opposite bends
alike, Read Radius bent, straight and undefined, a placed curve,
`a_curve_that_stands_still_has_undefined_curvature`),
`core/model-tests/analysis/src/curvature_comb_tests.rs` (the query on
sketch curves, an edge's B-spline and circle on the mock kernel, geometry
items),
`core/model-tests/analysis/src/curvature_comb_3636_tests.rs` (a 3D
sketch's fitted and control-point splines in an occurrence away from the
origin, density and scale independence, a line's reading, the kept analysis saved, edited,
shown one at a time and red once a curve is removed),
`core/model-tests/analysis/src/curvature_comb_3702_tests.rs` (still,
bent and straight splines by their geometry), the app unit test `curvature_comb` and
the UI tests `tools/ui-curvature-comb-test.sh`,
`app.ui-windows-curvature-comb` and `app.ui-macos-curvature-comb`.
