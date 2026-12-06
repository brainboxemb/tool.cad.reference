{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "mesh_triangles",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/mesh_triangles.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/mesh_triangles.json)

Mesh triangles picked one by one: the mesh\_triangles query

## Native reference text

## Mesh triangles picked one by one: the mesh_triangles query

```json
{"query": "mesh_triangles", "body": "F2.b0", "point": [8, 2, 10]}
```

```json
{"query": "mesh_triangles", "body": "F2.b0", "triangles": [17, 18]}
```

A mesh body's triangles, numbered as `mesh_remove`'s `triangles` takes
them (the mesh after its corners are joined: the stored order, triangles
without three corners left out). With `point` (in the coordinates of the
body's component, where a click hit the mesh): the triangle nearest to it,
with `distance` (mm) from the point; with `triangles`: those numbers, a
number past the mesh's triangles left out. One of the two, not both.
Result: `body`, `count` (the mesh's triangles) and `triangles`: [{`triangle`
(its number), `corners` (its three corners, [x, y, z] each, in the body's
coordinates), `distance` (with `point` only)}], empty for a mesh without
triangles. Refused for a body that is no mesh body. Code:
`core/model-api/src/mesh_tools.rs`, the nearest triangle
`mitcad_model::mesh_tools::region::triangle_at`.

The Remove Region panel's **Select With** **Triangles** asks it for each
click on the mesh and sends the triangles picked as `mesh_remove`'s
`triangles` (app/COMMANDS.md, "Remove Region's Triangles"); the feature
itself is unchanged.

Tests: `core/model-api/src/mesh_tools.rs`
(`mesh_triangles_by_a_point_and_by_numbers`, mock kernel: a point on a
face, a point off the mesh, numbers, the refusals) and
`core/model/src/mesh_tools/tests.rs`
(`a_click_names_its_triangle_and_picked_triangles_go_by_number`: clicks
inside triangles of a noisy box, two removed by number, filled).
