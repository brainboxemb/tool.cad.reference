{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_smooth",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/mesh_smooth.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/mesh_smooth.json)

Mesh tools for reverse engineering \> Smooth: mesh\_smooth

## Native reference text

### Smooth: mesh_smooth

```json
{"type": "mesh_smooth", "body": "F2.b0", "amount": 0.5, "passes": 5, "sharp_angle": "30 deg",
 "keep_volume": true, "region": {"brush": [[5, 5, 12]], "radius": "2 mm"}}
```

Taubin's two-step smoothing, `passes` times (a whole number, 1 to 1000):
each vertex that may move goes `amount` (more than 0, at most 1) of the
way to the middle of its neighbours, then back away from it by a little
more (`mu = 1 / (0.1 - 1 / amount)`), which takes out a scan's noise
without shrinking the shape.

- `sharp_angle` (radians, at most 180 degrees; left out: none): an edge
  whose triangles meet at more than it is sharp; a vertex on two sharp
  edges moves only along them (the middle of its two neighbours on them),
  one on one or on three or more stays (a box stays a box).
- A vertex on the rim of an open mesh or on an edge of more than two
  triangles stays; with `region` (`lassos`, `brush` with `radius`,
  `triangles`, `through`, as [Remove Region](#remove-region-mesh_remove)
  picks them) only the vertices of picked triangles that lie on no other
  triangle move.
- `keep_volume` (default true, written only when false): on a closed mesh
  the free vertices then move along their normals, all by one distance,
  until the mesh encloses the volume it had (to a billionth; within a
  millionth is stated as kept). An open mesh has no volume: a warning
  with its holes painted.
- Refused: nothing free to move (`no vertex of the mesh is free to move:
  each lies on a rim, a sharp corner or outside the region`), a region
  that picks nothing.
- Information, a line for each: `Smoothed 1200 vertices (passes: 5);
  moved up to 0.08 mm`, `24 vertices were smoothed along sharp edges`,
  `The volume was kept at 4188.79 mm³` (or `The volume went from … to …
  mm³`). Default name `Smooth<n>`.

Tests: `core/model-leaves/src/mesh_tools/shape_tests.rs` (smoothing a noisy
sphere halves its noise and keeps its volume within a millionth, a noisy
box keeps its corners and faces, a region moves only its own vertices);
`cli.mesh_shape_tools` (a cylinder smoothed).
