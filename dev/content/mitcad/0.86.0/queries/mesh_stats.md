{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "mesh_stats",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/mesh_stats.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/mesh_stats.json)

Mesh tools for reverse engineering \> The mesh\_stats query

## Native reference text

### The mesh_stats query

```json
{"query": "mesh_stats", "body": "F2.b0"}
```

A mesh body's counts after its corners are joined: `vertices`,
`triangles`, `open_edges` (edges of one triangle), `non_manifold_edges`
(of more than two), `holes` (loops of open edges), `area` (mm²) and
`closed` (no open and no non-manifold edge); for a closed mesh also
`volume` (mm³, the volume it encloses, mitcad#2515). Refused for a body
that is no mesh body.

Tests: `core/model/src/mesh_tools/tests.rs` (`core.model`: a noisy
cylinder and a noisy box written by the test, as a scanner gives them:
sections a circle, four lines and a slot's two lines and two arcs;
decimation to a count keeping the rims and within a tolerance flattening a
box; repair welding, orienting, filling and leaving a large hole open;
lasso and brush removal; six planes of a box, a cylinder and two planes of
a cylinder; cylinder, plane, sphere, cone and B-spline fits and their
boundaries), `core/model/src/features/mesh_tools_tests.rs` (`core.model`:
each feature on the mock kernel, the mesh body hidden in its undo step,
the refusals, a series of sections), `core/model-api/src/mesh_tools.rs`
(the command and the query), `cli.mesh_tools`
(`tools/cli/tests/mesh_tools.json`: STL meshes through the OCCT kernel)
and the UI test of every panel, `tools/ui-mesh-tools-test.sh` (the shared
`tools/ui-scripts/mesh-tools.mitcad-ui`, also `app.ui-windows-mesh-tools`
and `app.ui-macos-mesh-tools`).


### Mesh tools for reverse engineering > Decimate

Fewer triangles, to `triangles` (a whole number, at least 4) or within
`tolerance` (mm, more than 0 and at most 100), whichever comes first; one
of them is needed. Instead of `triangles`, `keep` (mitcad#3528) gives the
share of the mesh's triangles to keep, in percent (unitless, more than 0
and at most 100): the count is worked out of the mesh as the feature finds
it (its triangles with shared corners joined, as `mesh_stats` counts
them), rounded, at least 4, so the feature keeps the share as it was
entered (Decimate Mesh's Keep (%)). `keep` and `triangles` together are
refused ("Decimate takes a triangle count or a share of the triangles to
keep, not both"). Edges are collapsed one at a time, the cheapest first:
a vertex moves onto a neighbour (every vertex left is one of the mesh's),
the triangles on the edge go. The cost is the squared distance of the new
place from the planes of the triangles the vertex has carried (the
quadric error), so a collapse within the tolerance leaves every merged
triangle's plane within it.
