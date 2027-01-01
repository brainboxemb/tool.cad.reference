{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_plane_cut",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/mesh_plane_cut.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/mesh_plane_cut.json)

Mesh tools for reverse engineering \> Plane Cut: mesh\_plane\_cut

## Native reference text

### Plane Cut: mesh_plane_cut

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
- Information, a whole message for each side: `Cut the mesh, the cut
  capped: kept the pieces above (6000 mm³) and below (2000 mm³)`, `Cut
  the mesh, the cut left open: kept the piece below`. Default name
  `PlaneCut<n>`.

Tests: `core/model-leaves/src/mesh_tools/shape_tests.rs` (a sphere and a torus
cut by planes, through vertices and not, give closed pieces whose volumes
add up to the mesh's); `cli.mesh_shape_tools` (cut by a plane into 6000
and 2000 mm³).
