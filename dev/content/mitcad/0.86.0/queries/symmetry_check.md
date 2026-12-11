{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "symmetry_check",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/symmetry_check.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/symmetry_check.json)

Symmetry Check

## Native reference text

Symmetry Check

| Query | Fields | Result |
|---|---|---|
| `symmetry_check` | `bodies` (every solid body at the marker when empty or left out), `mode`, `references`, `occurrences`, `tolerance` as above, `deviation` (mm; the 3MF export's 0.03 when left out), `triangles` (true; false: the faces and areas only) | `plane` {`origin`, `normal`}, `tolerance`, `bodies`: [{`body`, `name`, `faces`: [{`face` (its name, or null), `class`, `area`}], `area`, `symmetric_area`, `asymmetric_area`, `unique_area` (mm²), `symmetric_share`, `asymmetric_share`, `unique_share` (0 to 1), `symmetric` (every face `symmetric`), `triangles`: {`symmetric`, `asymmetric`, `unique`: [[x, y, z, x, y, z, x, y, z], …]}}], and `area`, the three areas and shares of all the bodies together (weighted by their areas) and `symmetric` (every body's) |

## Symmetry Check

In the application: Inspect › Symmetry Check (app/COMMANDS.md "Symmetry
Check"). Code: `core/model/src/document/symmetry_analysis.rs`
(`SymmetryAnalysis`, `Document::symmetry_plane`,
`Document::symmetry_classes`), `core/model-api/src/print.rs`
(`SymmetryOps`), `geometry/src/symmetry_check.cpp` (`symmetry_check`,
`faces_centroid`), `core/cpp/bridge/symmetry_check.cpp`. Tests:
`core/model-tests/analysis/src/symmetry_check_tests.rs` (the definition,
the three plane modes, refusals, the query's classes, areas and status on
the mock kernel's boxes, two bodies of different areas, lost and repaired
references, a failed computation, the lifecycle, saved and read back) and
`geometry.symmetry_check` (`geometry/tests/test_symmetry_check.cpp`, the
real kernel: a centered box about its middle and its face x = 10, the plane
moved 0.0025, 0.005 (exactly at the tolerance) and 0.01 mm, blind holes of
radius 2 and 0.02 and a nearly flush bottom, a sphere centered and moved
0.02 mm, a cylinder about its axis, a split face, boxes apart from the
plane, coarse and fine meshes, refused tolerances).
