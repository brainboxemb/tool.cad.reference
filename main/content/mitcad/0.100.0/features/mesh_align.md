{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_align",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/mesh_align.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/mesh_align.json)

Mesh tools for reverse engineering \> Align: mesh\_align

## Native reference text

### Align: mesh_align

```json
{"type": "mesh_align", "body": "F4.b0", "target": "F2.b0", "best_fit": true,
 "pairs": [{"from": [10, 10, 0], "to": [0, 0, 0]}, {"from": [30, 10, 0], "to": [20, 0, 0]},
           {"from": [10, 30, 0], "to": [0, 20, 0]}]}
```

The mesh `body` moved by a rigid move onto `target` (another body: a mesh
body, or a solid or surface body by its faces' triangles within 0.01 mm),
as a new mesh body:

1. `pairs` (none, or three or more not all on one line): `from` a point
   on the mesh, `to` where it belongs on the target, both in the
   coordinates of the feature's component (the bodies are its own; not
   the design's where an occurrence places the component); the rotation
   and shift that bring the `from` points nearest to the `to` points
   (least squares, Horn's unit quaternion method).
2. `best_fit` (default true, written only when false): iterative closest
   points, point to plane: an even sample of the mesh's vertices (at most
   8000), each paired with the target's nearest point (a tree of boxes
   over its triangles), pairs farther apart than three times the median
   left out, the small rotation and shift that most reduce the distances
   along the target's normals applied, or along the way to the nearest
   point where that lies on an edge or a corner of the target; until the
   move is below a billionth of the size (at most 200 iterations;
   stopping there warns).

Point pairs, best fit or both; refused: fewer than three pairs, pairs on
one line, the target the mesh itself, too few points near the target for
a best fit. The deviation left is measured over all the vertices: the
largest distance to the target and the root mean square. Information:
`Moved 14.1421 mm and turned 0°; the mesh lies within 0 mm of the target,
0 mm on average (root mean square)`. Default name `MeshAlign<n>`. A point
cloud's alignment shares the algorithm (`mesh_tools::align::align` takes
points; [Align a point cloud](#align-a-point-cloud)).

Tests: `core/model-leaves/src/mesh_tools/shape_tests.rs` (a box moved 25 degrees
and 40 mm is brought back within 0.0001 mm by three rough pairs and best
fit, and by best fit alone from 3 degrees; a box of 8 corners 0.06 mm off
along any axis); `cli.mesh_shape_tools`
(aligned back).
