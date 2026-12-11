{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "check_geometry",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/check_geometry.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/check_geometry.json)

Check geometry

## Native reference text

## Check geometry

What is wrong with bodies' B-rep before Stitch, Shell or a boolean meets
them, for Inspect › Check Geometry (GitHub mitcad/Mitcad#951). It is an
analysis only: nothing in the design changes, nothing is kept. Each body
is checked on its exact geometry (`Kernel::check_geometry`,
`geometry/src/geometry_check.cpp`):

| `kind` | What it is | `severity` |
|---|---|---|
| `opening` | a loop of free edges (edges of one face, not a seam), `value` its length, `closed` whether its edges close up | `opening` in a surface body (its expected boundary), `invalid` in a solid |
| `gap` | two free edges that share no vertex, come within `gap` of each other and run alongside (the points a quarter, half and three quarters along the shorter are within `gap` of the other too; edges crossing at a point are no gap): `value` the smallest distance, `largest` the largest along the shorter edge, `from` and `to` the closest points | `warning` |
| `non_manifold_edge` | an edge of three or more faces | `invalid` |
| `non_manifold_vertex` | a vertex whose faces fall into separate fans (faces meeting at a point only) | `invalid` in a solid, `warning` in a surface body |
| `collapsed_edge` | an edge no longer than its tolerance (not a pole's degenerate edge), `value` its length | `invalid` |
| `small_edge` | an edge shorter than `small`, `value` its length | `warning` |
| `collapsed_face` | a face no wider than its tolerance, `value` its width (twice its area over its perimeter) | `invalid` |
| `small_face` | a face narrower than `small` (a sliver), `value` its width | `warning` |
| `self_intersecting_face` | a face whose boundary crosses itself or whose boundaries cross (the checker's `BRepCheck_SelfIntersectingWire`, `BRepCheck_IntersectingWires`), or whose surface folds over itself inside its boundary (mitcad#3307; an own check, the kernel's checker has none: the surface's normals on a 24 x 24 grid of its parameter range, neighbours turned against each other followed to where the normal turns over; a fold where it still turns by more than about 154° there, inside the face; `detail` `the surface folds over itself`, `at` the fold) | `invalid` |
| `intersecting_faces` | faces, edges or vertices of the body that cross where they share nothing, at least one a face (the kernel's non-destructive self-interference check; only with `intersections`); faces only touching along free edges, which the gaps report, are left out (edges crossing at a point do not count) | `invalid` |
| `orientation` | faces whose normals disagree across their edge (the edge runs the same way in both): one face when every neighbour disagrees with it (the face turned over), else the two | `invalid` |
| `inside_out` | a closed solid whose faces agree but point into it (negative volume), its faces | `invalid` |
| `invalid` | what else the kernel's checker finds, `part` where (`vertex`, `edge`, `face` or `shell`), `detail` its status names | `invalid` |

A valid sharp edge is no finding. The checker's statuses that another
finding already says (a shell not closed, free edges, a bad orientation,
an edge of several faces) are left out.

```json
{"query": "check_geometry",
 "bodies": ["F2.b0", {"body": "F3.b0", "occurrence": "O1"}],
 "gap": 1, "small": 0.01, "intersections": true}
```

| Field | Value |
|---|---|
| `bodies` | at least one: a uid or name, or `{"body", "occurrence"}` for one placement (the path from the root, by ids or names) |
| `gap` | mm, 0 or more (1): free edges this far apart are a candidate gap; 0 looks for touching ones |
| `small` | mm, 0 or more (0.01): edges shorter and faces narrower are small; 0 looks for none |
| `intersections` | whether faces are checked for crossing each other (true), the slowest part |

Result: the limits; `bodies` (each `body`, `name`, `occurrence` when
placed by one, `kind` `solid` or `surface`, `valid` (the kernel's
checker), `intersections_failed` (only when the crossing check could not
finish), `faces`, `edges`, `vertices`, `counts` (every finding found per
kind, also those not listed) and `listed`); `findings` (by body, then by
kind in the table's order; at most 200 of a kind per body): `body`,
`name`, `occurrence`, `kind`, `severity`, `part`, the `faces`, `edges`
and `vertices` it is about by name (free edges have none), `opening` (an
opening's name as Patch's `opening` takes it, `{"faces": [...], "index":
k}`, the index left out when 0), the measures above, `detail`, `unnamed`
(what it is about without a name), `at` (a point of it), `min` and `max`
(its box) and `places` (as a notice's, in the body's coordinates: its
faces, edges and vertices by name, an opening's loop as an edge named by
the opening, a free edge as an edge named `{"at": [x, y, z], "opening":
{...}}` as the application names a single free edge, a gap's `segment`
between its closest points, a `point` where something has no name);
`counts` (the findings listed per severity), `unlisted` and
`gaps_between`. Points and
boxes are in design coordinates. A body that is not there, a mesh body
("bodies[0] is a mesh body: it has no exact faces to check"), an empty
`bodies`, limits out of range and unknown fields are refused. The
application runs it as a model job with its Cancel; so do live MCP
clients (`core/mcp/src/query_jobs.rs`).

Gaps between bodies (mitcad#3307): with two or more bodies (each
placement once; the same body given twice in one placement counts once),
the free edges of different bodies are measured too, each body where the
design places it (`Kernel::check_gaps_between`), by the same rule as the
gaps within a body: the gaps a Stitch of the bodies meets. Each is a
`gap` finding, a `warning`, after the bodies' own findings (at most 200;
`gaps_between` counts every one found, `unlisted` those not listed): of
the first body (`body`, `name`, `occurrence`, its edge in `edges`), the
other body in `other` (`body`, `name`, `occurrence`, `edges`), `value`,
`largest`, `from` (on the first body's edge), `to`, `at`, `min` and `max`
in design coordinates, and `places`: first the `segment` between the
closest points in the first body's coordinates, then each body's edge
(by name, or a free edge by its opening as above, each with its own
`body` and `occurrence`), so that the view paints both edges.

A box, a cylinder and a knife edge of 1.7° have no findings. A box's five
faces as a surface body have one `opening` (`opening`, 40 mm round for a
10 mm cube); the same shell as a solid has it `invalid`.

In the application: Inspect › Check Geometry (`app/COMMANDS.md`, "Check
Geometry"). Code: `core/model-api/src/check_geometry.rs`,
`core/model-base/src/kernel.rs` (`GeometryCheckSpec`,
`GeometryCheckReport`, `GeometryFinding`, `OpeningName`,
`FreeEdgeName`; `BodyGapsReport`, `BodyGap`, `GapSide` of the gaps
between bodies), `core/ffi/src/kernel/geometry_check.rs`,
`core/cpp/bridge/geometry_check.cpp`,
`geometry/include/mitcad/geometry/geometry_check.hpp`. Tests:
`geometry.geometry_check` (`geometry/tests/test_geometry_check.cpp`:
clean bodies and a knife edge, an expected opening against a solid's
hole, gaps of 0.05 mm and 0, a box's six faces not stitched (six openings, twelve gaps of 0, nothing crossing), three fins on an edge, two triangles at one
corner, small and collapsed edges and a sliver, a bow-tie face, squares
and boxes through each other, a turned face, a solid inside out, the
body read only; mitcad#3307: two squares as two bodies 0.05 mm apart, one
gap between them, also placed by moves and by a mirror, none within
0.01 mm; a face folding over itself, at its fold, and no fold in a tight
hairpin bend, a sphere, a torus and a cylinder),
`geometry.geometry_check_imported`
(`geometry/tests/test_geometry_check_imported.cpp`, mitcad#3307: a
single-face surface model of OCCT's published test data read as the STEP
import reads it, from `MITCAD_OCCT_TEST_DATA`, skipped without it: its one
opening, 240 mm round, and nothing else; placed twice 70.05 mm apart, one
gap of 0.05 mm), the limits and places in `check_geometry.rs`,
`core/model-tests/analysis/src/check_geometry_tests.rs` (the mock
kernel; two surface patches 0.05 mm apart: a gap between them painting
both, none within 0.01 mm or for one body given twice), the application's `app/tests/check_geometry.cpp` and the UI
tests `tools/ui-check-geometry-test.sh`, `app.ui-windows-check-geometry`
and `app.ui-macos-check-geometry`.
