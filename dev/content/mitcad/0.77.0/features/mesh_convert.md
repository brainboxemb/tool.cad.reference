{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "mesh_convert",
  "type": "reference",
  "url": "/mitcad/0.77.0/features/mesh_convert.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.77.0/features/mesh_convert.json)

Convert Mesh

## Native reference text

## Convert Mesh

A `mesh_convert` feature (mitcad#462; `features/mesh_convert.rs`, the
conversion adapted from SolidCraft in
`third_party/solidcraft/mesh_convert.rs`; the application's Convert Mesh
panel, and Insert Mesh's Convert to solid, mitcad#1082; its [Faceted
solid](#faceted-solid-mitcad1082) mode below takes any closed mesh)
rebuilds a mesh body of one profile extruded straight (a constant-section part from an STL or OBJ
file) as a solid of planar and cylindrical faces, with `add_feature` and
`edit_feature`, ordinary parameters, preview, Undo and persistence.

```json
{"type": "mesh_convert", "body": "F3.b0", "tolerance": 0.05}
```

`body` is a mesh body ([Mesh bodies in surface
operations](commands.md#mesh-bodies-in-surface-operations)); `tolerance` (mm,
0.000001 to 1; slot `tolerance`) is how far the rebuilt faces may lie
from the triangles. The body keeps its uid, name and appearance; the mesh
it was stays as the features before this one left it (suppressed or
deleted, the mesh body is back). Default name `ConvertMesh<n>`.

- The mesh: its vertices within a ten-millionth of its size (at most a
  hundredth of the tolerance) are one; it must be closed and consistently
  oriented (two triangles at every edge), enclose a volume, and have at
  most 50000 triangles.
- The direction: the triangles' normals, those covering most area first
  (at most 16 are tried). Along a direction the triangles at the lowest and
  the highest level are the caps; every other triangle must stand upright,
  the two caps' boundaries projected across the direction must be the same
  loops (at most 50, 8192 corners), and every vertex between the caps must
  lie on them. So a twisted, tapered or stepped mesh is no prism.
- The section: a loop of 12 or more corners on one circle, each chord at
  most 30 degrees and within the tolerance of its arc, is that circle (a
  cylindrical face); other loops are polygons without their corners in a
  line (planar faces). A fitted circle may not reach across another loop,
  and the section's volume must agree with the mesh's within the tolerance
  times the boundary's length and the height.
- The solid is the kernel's extrusion of the section, so its faces are
  named as an extrusion's after the feature: `<feature>:side(<segment>)`,
  `start(<region>)` at the low cap and `end(<region>)` at the high one. The
  section's edges are curves `c1`, `c2`, … loop by loop: an outer loop
  counter-clockwise from its lowest corner (smallest x, then y, in a frame
  whose x axis is the model axis least along the direction), its holes
  clockwise, a circle one curve (`F4:side(c1[c4,c2])`, `F4:side(c5)`).
- Refused, with nothing converted: a body that is no mesh body (`body
  F2.b0 (from Extrude1) is not a mesh body; …`), a tolerance out of range
  (also when adding or editing the feature), an open or inside-out mesh, a
  mesh over the budgets, and a mesh that is no prism (`the mesh is not a
  supported constant-section prism (one profile extruded straight); no
  geometry was converted`).

The `.solidcraft` import maps the file's mesh conversions onto it
([.solidcraft import](commands.md#solidcraft-import)). Tests:
`core/model/src/features/mesh_convert/tests.rs` (`core.model`: the
conversion on meshes built there, the feature on the mock kernel),
`cli.mesh_convert` and `cli.mesh_convert_reopen`
(`tools/cli/tests/mesh_convert.json`: an STL file's plate through the OCCT
kernel), the `.solidcraft` test design `mesh-convert`
(`cli.import_solidcraft`) and `solidcraft::tests` (`core.import`).

### Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

```json
{"type": "mesh_convert", "body": "F3.b0", "mode": "faceted", "tolerance": 0.01, "angle": "0.5 deg"}
```

- `mode`: `analytic` (the default, written only when `faceted`: designs
  saved before keep their meaning) or `faceted`. `tolerance` (mm, 0.000001
  to 1; slot `tolerance`) is then the weld tolerance; `angle` (radians,
  more than 0 and at most 30 degrees; slot `angle`, 0.5 degrees when left
  out) is Faceted solid's only: an analytic definition with one is
  refused. The application's panel starts with 0.01 mm and 0.5 degrees.
- **Weld:** vertices within `tolerance` of a vertex kept before them are
  that vertex (the nearest; the first stays where it is). Triangles that
  welding made degenerate are left out.
- **Closed and manifold:** every edge must then be on exactly two
  triangles. Otherwise the feature fails with the counts, e.g. `the mesh
  has 3 open edges (edges of one triangle only) after welding within 0.01
  mm; Faceted solid needs a closed mesh in which every edge is on two
  triangles` (and `… non-manifold edges (edges of more than two
  triangles)`).
- **Orientation:** the triangles are turned to agree with their neighbours
  across every edge, each connected shell outwards; a mesh that cannot be
  oriented (a one-sided surface), a shell that encloses no volume and a
  shell inside another (a hollow part: `1 of the mesh's 2 shells lie
  inside other shells …`) are refused. Shells apart become one solid each
  in the one body.
- **Faces:** neighbouring triangles merge into one planar face while their
  normals lie within `angle` of the first one's (the largest triangle
  first) and their corners within `tolerance` of its plane. A face's
  loops follow its triangles' edges, the outer loop first; a run of edges
  between the same two faces whose inner corners lie within `tolerance`
  of a straight line is one edge.
- **Limit:** at most 500000 triangles (`MAX_TRIANGLES`): `the mesh has
  812345 triangles; Faceted solid takes at most 500000`.
- **The body:** the faces go to `Kernel::boundary_body` (the IFC import's
  builder: one solid per closed shell), adopted under the feature's face
  names `<feature>:import(<n>)` in the face order; the new body is
  `<feature>.b0` (`Body<n>`). The feature fails, converting nothing, when
  a face is left out or a shell is not closed, the kernel finds the solid
  invalid, or its volume differs from the mesh's by more than `tolerance`
  times the mesh's area.
- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`, mitcad#809) stays (mitcad#1157), but while a faceted
  conversion of the body is in the timeline (suppressed or not) it does
  not show the body, and the body's `warnings` (query `bodies`) say
  `show when: not followed while ConvertMesh1 replaces this mesh body`;
  once the feature is deleted, or edited to the analytic mode, the body
  follows the condition again.

Tests: `core/model/src/features/mesh_convert/faceted_tests.rs`
(`core.model`: a cube of 12 triangles is 6 faces, a block with a through
hole one solid of the expected volume, a mesh with one triangle removed
refused with its 3 open edges, vertices 0.005 mm apart welded at 0.01 mm,
the feature on the mock kernel with the mesh body hidden and Undo, a mesh
body's Show When condition kept, not followed while converted and
followed again after the delete) and `cli.mesh_convert_faceted` (`tools/cli/tests/mesh_convert_faceted.json`:
an STL file's plate and a torus's mesh through the OCCT kernel).
