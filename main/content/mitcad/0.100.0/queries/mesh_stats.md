{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "mesh_stats",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/mesh_stats.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/mesh_stats.json)

Mesh tools for reverse engineering \> Mesh queries: mesh\_stats, mesh\_triangles

## Native reference text

Mesh tools for reverse engineering > Mesh queries: mesh_stats, mesh_triangles

| Query | Fields | Result |
|---|---|---|
| `mesh_stats` | `body`: a mesh body | its counts after its corners are joined: `vertices`, `triangles`, `open_edges` (edges of one triangle), `non_manifold_edges` (of more than two), `holes` (loops of open edges), `area` (mm²), `closed` (no open and no non-manifold edge); for a closed mesh also `volume` (mm³, the volume it encloses). Refused for a body that is no mesh body |

### Mesh tools for reverse engineering > Decimate: mesh_decimate

Fewer triangles, to `triangles` (a whole number, at least 4) or within
`tolerance` (mm, more than 0 and at most 100), whichever comes first; one
of them is needed. Instead of `triangles`, `keep` gives the share of the
mesh's triangles to keep, in percent (unitless, more than 0 and at most
100): the count is worked out of the mesh as the feature finds it (its
triangles with shared corners joined, as `mesh_stats` counts them),
rounded, at least 4, so the feature keeps the share as it was entered
(Decimate Mesh's Keep (%)). `keep` and `triangles` together are refused
("Decimate takes a triangle count or a share of the triangles to keep,
not both"). Edges are collapsed one at a time, the cheapest first: a
vertex moves onto a neighbour (every vertex left is one of the mesh's),
the triangles on the edge go. The cost is the squared distance of the new
place from the planes of the triangles the vertex has carried (the
quadric error), so a collapse within the tolerance leaves every merged
triangle's plane within it.

### Mesh tools for reverse engineering > Mesh queries: mesh_stats, mesh_triangles

```json
{"query": "mesh_stats", "body": "F2.b0"}
```

Tests: `core/model-api/src/mesh_tools.rs` (the query `mesh_stats`;
`mesh_triangles_by_a_point_and_by_numbers`, mock kernel: a point on a
face, a point off the mesh, numbers, the refusals) and
`core/model-leaves/src/mesh_tools/tests.rs`
(`a_click_names_its_triangle_and_picked_triangles_go_by_number`).
