{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_triangles",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/mesh_triangles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/mesh_triangles.json)

Mesh tools for reverse engineering \> Mesh queries: mesh\_stats, mesh\_triangles

## Native reference text

Mesh tools for reverse engineering > Mesh queries: mesh_stats, mesh_triangles

| Query | Fields | Result |
|---|---|---|
| `mesh_triangles` | `body`: a mesh body; `point` [x, y, z] (in the coordinates of the body's component, where a click hit the mesh) or `triangles` (numbers), one of the two, not both | `body`, `count` (the mesh's triangles), `triangles`: [{`triangle` (its number), `corners` (its three corners, [x, y, z] each, in the body's coordinates), `distance` (mm from `point`, with `point` only)}]; empty for a mesh without triangles. Refused for a body that is no mesh body |

### Mesh tools for reverse engineering > Mesh queries: mesh_stats, mesh_triangles

```json
{"query": "mesh_triangles", "body": "F2.b0", "point": [8, 2, 10]}
```

```json
{"query": "mesh_triangles", "body": "F2.b0", "triangles": [17, 18]}
```

`mesh_triangles` numbers a mesh body's triangles as `mesh_remove`'s
`triangles` takes them (the mesh after its corners are joined: the stored
order, triangles without three corners left out). With `point` it gives
the triangle nearest to the point, with its `distance`; with `triangles`
those numbers, a number past the mesh's triangles left out. The Remove
Region panel's **Select With** **Triangles** asks it for each click on
the mesh and sends the triangles picked as `mesh_remove`'s `triangles`
(app/COMMANDS.md, "Remove Region's Triangles"). Code:
`core/model-api/src/mesh_tools.rs`, the nearest triangle
`mitcad_model::mesh_tools::region::triangle_at`.
