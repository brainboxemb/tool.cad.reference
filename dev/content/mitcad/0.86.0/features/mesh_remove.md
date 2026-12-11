{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mesh_remove",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/mesh_remove.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/mesh_remove.json)

Mesh tools for reverse engineering \> Remove Region

## Native reference text

### Remove Region

```json
{"type": "mesh_remove", "body": "F2.b0",
 "lassos": [{"normal": [0, 0, 1], "points": [[0, 0, 20], [30, 0, 20], [30, 30, 20]]}],
 "brush": [[5, 5, 12]], "radius": "2 mm", "triangles": [17, 18], "through": false, "fill": true}
```

The triangles picked are removed; at least one of these picks them:

- `lassos`: polygons of at least 3 points drawn on a plane square to the
  view (in the component's coordinates), `normal` towards the viewer: the
  triangles whose centre, seen along the normal, lies inside (even-odd
  rule), of those facing the viewer (their normals within 85 degrees of
  `normal`), or all of them with `through`.
- `brush` with `radius` (mm): the triangles whose centre lies within the
  radius of a point.
- `triangles`: numbers in the mesh after its corners are joined (the
  stored order, triangles without three corners left out).

With `fill` the holes the removed triangles leave are filled (any size; a
hole the mesh had before stays). Refused: nothing picked (`the region
picks no triangle of the mesh`), everything picked (`… nothing would be
left`), a brush without radius, a lasso of fewer than 3 points.
Information, a line for each count: `Removed 48 triangles from the mesh`,
`Filled 1 hole in the mesh`. Default name `RemoveRegion<n>`.
