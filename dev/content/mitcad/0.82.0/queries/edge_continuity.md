{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "edge_continuity",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/edge_continuity.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/edge_continuity.json)

Continuity analysis

## Native reference text

## Continuity analysis

How smoothly a body's faces meet across its edges, for Inspect ›
Continuity Analysis. It is an analysis only: nothing in the design
changes, nothing is kept. Each edge is sampled along its length, its ends
included, between its two faces on the exact geometry
(`Kernel::edge_continuity`, `geometry/src/edge_continuity.cpp`): at each
sample the edge's parameter is taken on both faces through their curves on
the surfaces, and

| Value | What it measures | Class |
|---|---|---|
| `gap` | the distance between the two faces' points, mm | G0: the faces touch |
| `angle` | the angle between the faces' normals out of the material, degrees | G1: tangent |
| `curvature` | the difference of the faces' normal curvatures across the edge (square to it in the first face's tangent plane), 1/mm, compared only where the normals agree within the `angle` tolerance (elsewhere the edge is G0 at best; 0 when they agree nowhere); `curvature_percent` the same as a share of the larger of the two curvatures, or of 1 / the body's size (its box's diagonal) where both are flatter | G2: curvature continuous |

The worst value of each along the edge is kept, with where it is. An edge
reaches the highest class whose tolerance it keeps together with every
class before it: `g2` needs `g1` and `g0`, `g1` needs `g0`; `none` is a
gap wider than its tolerance. A seam (where a closed face meets itself)
is measured between its two sides. A free edge (one face) and an edge
none of whose samples has a normal on both faces (a pole) are
`unmeasured`. Degenerate edges are left out.

```json
{"query": "edge_continuity",
 "bodies": [{"body": "F2.b0", "occurrence": "O1", "edges": ["E{…|…}"], "faces": ["F5:fillet(…)"]}],
 "samples": 16, "gap": 0.01, "angle": 0.1, "curvature": 2}
```

| Field | Value |
|---|---|
| `bodies` | at least one: `body` (uid), `occurrence` (the path from the root that places it, by ids or names; left out, its only placement, none in the root), `edges` (edge names) and `faces` (face names: every edge of each, once); neither: every edge of the body |
| `samples` | samples along each edge, 1 to 1000 (16): the points are one more |
| `gap` | mm, 0 or more (0.01) |
| `angle` | degrees, from 0 to less than 90 (0.1) |
| `curvature` | percent, 0 or more (2) |

Result: the settings (`samples`, `gap`, `angle`, `curvature`), `edges`
(each edge measured, in each body's edge order: `body`, `name` (the
body's), `occurrence` (when placed by one), `edge` (its name), `sides`
(`shared`, `seam` or `open`), `class` (`none`, `g0`, `g1`, `g2` or
`unmeasured`), `samples` (those measured), `points` (the edge's points at
the samples, in order along it); measured ones also `gap`, `angle`,
`curvature`, `curvature_percent`, `gap_at`, `angle_at`, `curvature_at`),
`counts` (edges per class) and `worst` (`gap`, `angle`,
`curvature_percent` over the edges measured). Points are in design
coordinates. A body that is not there, an edge or face name that finds
nothing on it ("an edge asked about is not on the body"), settings out of
range and unknown fields are refused.

A box's edges are `g0` at 90°; a tangent rounding's edges along its
faces `g1` (0°, the curvature jumping by 1 / its radius: 100 %); a
curvature continuous rounding's `g2`; a cylinder's seam `g2`.

In the application: Inspect › Continuity Analysis (`app/COMMANDS.md`,
"Continuity Analysis"). Code: `core/model-api/src/continuity.rs`,
`core/model-base/src/kernel.rs` (`ContinuitySpec`, `EdgeContinuity`,
`ContinuityClass`), `core/ffi/src/kernel/edge_continuity.rs`,
`core/cpp/bridge/edge_continuity.cpp`,
`geometry/include/mitcad/geometry/edge_continuity.hpp`. Tests:
`geometry.edge_continuity` (`geometry/tests/test_edge_continuity.cpp`),
the settings in `continuity.rs`, the application's
`app/tests/continuity_analysis.cpp` and the UI tests
`tools/ui-continuity-analysis-test.sh`,
`app.ui-windows-continuity-analysis` and `app.ui-macos-continuity-analysis`.


### Patch, Stitch and Thicken > patch

- `sketch_curves` (mitcad#1972): sketch curves in the loop beside `edges`
  and `openings`, each entry `{"sketch", "curves"}` (curves of a planar or
  a 3D sketch, projected ones too, as a boundary surface takes them; not
  `chain` or `reversed`), so that a line across an opening closes part of
  it with free edges (the third example: two top free edges of an open
  tube 20 x 10 and a sketch line from corner to corner across its top,
  a triangle). Their order does not matter; each curve's ends must meet
  the ends of the loop's edges or of another curve within 0.01 mm (the
  kernel joins them there). The patch only passes through them (G0, as
  `edge_continuity` cannot name them); `continuity` is for the edges. The
  kernel gets them in model space as `PatchLoopSpec::curves`; the patch
  depends on their sketches.

- How the patch meets the face beside each edge: `continuity` `g0` (the
  default: through the edge), `g1` (tangent to the face) or `g2` (tangent
  and of the same curvature); `edge_continuity` sets single named edges
  of the loop otherwise. `g1` and `g2` need the one face beside the edge:
  an edge between two faces is refused with them (`unsupported: …`).
  `points` (mm, the component's coordinates) are points the patch passes
  through.
