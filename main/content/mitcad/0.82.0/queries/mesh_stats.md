{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "mesh_stats",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/mesh_stats.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/mesh_stats.json)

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
