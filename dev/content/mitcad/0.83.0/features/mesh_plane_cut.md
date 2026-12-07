{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "mesh_plane_cut",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/mesh_plane_cut.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/mesh_plane_cut.json)

Mesh tools: Smooth, Combine, Offset and Shell, Align, Plane Cut \> Plane Cut

## Native reference text

### Plane Cut

```json
{"type": "mesh_plane_cut", "body": "F2.b0", "plane": "F8", "keep": "both", "cap": true}
```

The mesh cut by `plane` (an origin plane, a construction plane, a planar
face) into the piece above it (on the side its normal points to,
`<feature>.b0`, face `<feature>:import(0)`) and the piece below
(`.b1`, `import(1)`); `keep`: `both` (the default), `above` or `below`
(that piece only, `.b0`).

- A vertex within a billionth of the mesh's size of the plane lies in it
  and belongs to both pieces; a triangle across the plane is clipped, the
  point where an edge crosses the plane shared by the triangles of that
  edge; a triangle in the plane belongs to neither.
- `cap` (default true, written only when false): each piece's rims in the
  plane are closed by triangles in the plane, the rims nested as the
  section is (an outline with holes, islands in holes): each hole joined
  to its outline by a bridge from its rightmost corner, then ears
  clipped. A closed mesh gives closed pieces whose volumes add up to its
  own. A cut that runs across an opening of an open mesh cannot be capped
  and is refused with the holes painted (`… or cut without a cap`).
- Refused: a plane that does not cut the mesh (`the plane does not cut the
  mesh: the whole mesh lies above it`), a piece wanted with no triangle.
- Information: `Cut the mesh, the cut capped: kept the pieces above (6000
  mm³) and below (2000 mm³)`, `Cut the mesh, the cut left open: kept the
  piece below` (a whole message for each side, mitcad#3148). Default name
  `PlaneCut<n>`.

Tests: `core/model/src/mesh_tools/shape_tests.rs` (`core.model`, on
synthetic meshes: smoothing a noisy sphere halves its noise and keeps its
volume within a millionth, a noisy box keeps its corners and faces, a
region moves only its own vertices; an offset box's faces lie exactly the
distance out (the distance measured: 2 to 2√3 mm), an offset sphere within
2 percent of it; a shell with an opening and a hollow are closed walls of
the expected volume; a torus offset inward past its tube turns triangles
over; a box moved 25 degrees and 40 mm is brought back within 0.0001 mm
by three rough pairs and best fit, and by best fit alone from 3 degrees;
a sphere and a torus cut by planes, through vertices and not, give closed
pieces whose volumes add up to the mesh's; holes and crossings counted
with their places), `core/model/src/features/mesh_shape_tools_tests.rs`
(`core.model`: each feature on the mock kernel, the bodies hidden in its
undo step, the information and the refusals, an open and a crossing mesh
refused with their places), `cli.mesh_shape_tools`
(`tools/cli/tests/mesh_shape_tools.json`: boxes' STL meshes joined, cut
and intersected by the OCCT kernel to 14000, 6000 and 2000 mm³, cut by a
plane into 6000 and 2000 mm³, offset to a 24 mm cube, shelled with and
without an opening, aligned back, a cylinder smoothed) and the UI test of
every panel, `tools/ui-mesh-shape-tools-test.sh` (the shared
`tools/ui-scripts/mesh-shape-tools.mitcad-ui`, also
`app.ui-windows-mesh-shape-tools` and `app.ui-macos-mesh-shape-tools`).
