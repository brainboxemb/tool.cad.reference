{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "mesh_convert",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/mesh_convert.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/mesh_convert.json)

Feature definitions \> Convert Mesh: mesh\_convert

## Native reference text

### Convert Mesh: mesh_convert

A `mesh_convert` feature (`features/mesh_convert.rs`, the conversion
adapted from SolidCraft in `third_party/solidcraft/mesh_convert.rs`; the
application's Convert Mesh panel, and Insert Mesh's Convert to solid)
rebuilds a mesh body as a solid, with `add_feature` and `edit_feature`,
ordinary parameters, preview, Undo and persistence. In its default, the
analytic mode, it takes a mesh of one profile extruded straight (a
constant-section part from an STL or OBJ file) and rebuilds it as a solid
of planar and cylindrical faces; its [Faceted solid](#faceted-solid) mode
takes any closed mesh.

```json
{"type": "mesh_convert", "body": "F3.b0", "tolerance": 0.05}
```

`body` is a mesh body ([Mesh bodies in surface
operations](#mesh-bodies-in-surface-operations)); `tolerance` (mm,
0.000001 to 1; slot `tolerance`) is how far the rebuilt faces may lie
from the triangles; `mode`: `analytic` (the default) or `faceted`. In the
analytic mode the body keeps its uid, name and appearance; the mesh it was
stays as the features before this one left it (suppressed or deleted, the
mesh body is back). Default name `ConvertMesh<n>`.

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
  line (planar faces), in which a run of three or more chords on one
  circle, each at most 30 degrees and within the tolerance of the arc and
  all turning the same way, is one arc
  (`features/mesh_convert/outline.rs`): a rounded corner between two
  straight edges, or a slot's round end, is one cylindrical face. The arc's
  circle passes through the run's first, middle and last corners, so it
  meets the edges on either side at their corners. A fitted circle or arc
  may not reach across another loop, and the section's volume must agree
  with the mesh's within the tolerance times the boundary's length and the
  height.
- The solid is the kernel's extrusion of the section, so its faces are
  named as an extrusion's after the feature: `<feature>:side(<segment>)`,
  `start(<region>)` at the low cap and `end(<region>)` at the high one. The
  section's edges are curves `c1`, `c2`, … loop by loop: an outer loop
  counter-clockwise from its lowest corner (smallest x, then y, in a frame
  whose x axis is the model axis least along the direction), its holes
  clockwise, a circle one curve (`F4:side(c1[c4,c2])`, `F4:side(c5)`), an
  arc one curve between its neighbours like a line (a rounded rectangle's
  section is `c1`…`c8`, its rounds and straight edges in turn: 4 planar
  and 4 cylindrical side faces and the two caps).
- Refused, with nothing converted: a body that is no mesh body (`body
  F2.b0 (from Extrude1) is not a mesh body; …`), a tolerance out of range
  (also when adding or editing the feature), an open or inside-out mesh, a
  mesh over the budgets, a mesh that is no prism (`the mesh is not a
  supported constant-section prism (one profile extruded straight); no
  geometry was converted`), and an invalid rebuilt solid (`the rebuilt
  solid is not valid (…)`, the kernel checker's findings in words as for
  Faceted solid).

The `.solidcraft` import maps the file's mesh conversions onto it
([.solidcraft import](#solidcraft-import)); the `.f3d` import tries a
conversion step of the file as it within 0.05 mm (so that a mesh's chords
across a round, which lie further than 0.01 mm from it, become one arc),
then within 0.01 mm, then in the Faceted solid mode, each confirmed by the
file's history.

Tests: `core/model/src/features/mesh_convert/tests.rs` (`core.model`: the
conversion on meshes built there, the feature on the mock kernel),
`outline_tests.rs` beside it (a rounded rectangle, a slot, a plate with
rounded corners and a slot through it, arcs that would reach across a
wall), `cli.f3d_reported_enclosure_meshes` (a reported design's converted
meshes: the analytic one with rounded corners and slots has the file's
faces), `cli.mesh_convert` (`tools/cli/tests/mesh_convert.json`: an STL
file's plate through the OCCT kernel), the `.solidcraft` test design
`mesh-convert` (`cli.import_solidcraft`) and `solidcraft::tests`
(`core.import`).

#### Faceted solid

With `"mode": "faceted"` the feature takes any closed mesh (a printed
part's STL file, not only a straight-extruded profile) and makes a **new
solid body** of planar faces (`features/mesh_convert/faceted.rs`):

```json
{"type": "mesh_convert", "body": "F3.b0", "mode": "faceted", "tolerance": 0.01, "angle": "0.5 deg"}
```

- `mode` is written only when `faceted` (a definition without it is
  analytic). `tolerance` (mm, 0.000001 to 1; slot `tolerance`) is then the
  weld tolerance; `angle` (radians, more than 0 and at most 30 degrees;
  slot `angle`, 0.5 degrees when left out) is Faceted solid's only: an
  analytic definition with one is refused. The application's panel starts
  with 0.01 mm and 0.5 degrees.
- **Weld:** vertices within `tolerance` of a vertex kept before them are
  that vertex (the nearest; the first stays where it is); vertices at the
  same point always weld alike. Triangles that welding made degenerate
  are left out. Where that would leave an edge on other than two
  triangles in a mesh whose every edge is on two as it is (close corners
  that no edge joins, as a fine tessellation has them), the mesh keeps its
  topology instead: only edges no longer than `tolerance` collapse,
  shortest first, each while its two corners have no neighbour in common
  but the third corners of the two triangles on it (so every edge stays on
  two triangles), no triangle turns over, and every vertex stays within
  `tolerance` of the one it welded into. `tolerance` is then the most a
  vertex moves. A mesh that is open or not manifold before welding keeps
  the nearest-vertex weld and its counts below.
- **Duplicates:** of triangles on the same three welded vertices one
  stays, either way round (a triangle written twice). Where such a
  triangle that the file has both ways round makes an edge of more than
  two triangles, it is a wall of no thickness (two bodies that touch
  written to one file, or a thin fin that the weld pressed flat) and is
  left out, with every such triangle joined to it across an edge it left
  open: two touching boxes become one solid.
- **Closed and manifold:** every edge must then be on exactly two
  triangles. Otherwise the feature fails saying which, with the counts:
  `the mesh is open (it has holes) after welding within 0.01 mm: edges of
  one triangle only: 3; Faceted solid needs a closed mesh in which every
  edge is on two triangles; Repair Mesh with Fill Holes closes holes up to
  its Largest Hole across` (an open mesh's refusal names that next step),
  `the mesh is not manifold after welding
  within 0.1 mm: edges of more than two triangles: 1 (parts of the
  surface meet at an edge, or lie closer than the weld distance; a
  smaller weld distance keeps such parts apart); …`, or both in one.
- **Orientation:** the triangles are turned to agree with their neighbours
  across every edge, each connected shell outwards; a mesh that cannot be
  oriented (a one-sided surface) and shells that enclose no volume are
  refused, the first with the number of edges across which the triangles
  disagree (`the mesh cannot be oriented: across 3 edges its triangles do
  not agree on a side (a surface with one side only); Repair Mesh removes
  the triangles where the surface turns over onto its other side`), the
  second with their number (`2 pieces of the mesh enclose no volume (double
  layers of triangles with nothing inside); Repair Mesh removes such pieces
  where they are flat, and a smaller Weld Tolerance keeps thin walls
  apart`), or as `the mesh encloses no volume: …` when no shell has any.
  Shells apart become one solid each in the one body.
- **Cavities:** a shell inside another (a hollow part) is a cavity of the
  innermost shell around it, turned to face into the cavity whichever way
  the file had it; a shell inside a cavity is a solid again. So a hollow
  part converts into one solid that exports to STEP. The neutral boundary
  (`boundary::BoundaryBody`) lists them in `cavities` (`[cavity, outer]`
  shell indices), and the OCCT kernel builds each outer shell and its
  cavities as one solid. Shells that cross each other (a corner of one
  inside the other, the rest outside) are refused: `shells of the mesh
  cross each other …`.
- **Slivers:** a triangle whose corner lies within `tolerance` of its
  longest edge (no area within the tolerance, as a coarse weld or a file's
  filled T-junction leaves them) is left out and its neighbour across that
  edge split at the corner, unless that would make an edge of more than
  two triangles, turn a triangle over or make another sliver (four corners
  near one line make a sliver either way round; they are not split back
  and forth). The surface moves by at most the sliver's width. A needle
  (a sliver no wider than the 0.0001 mm within which the geometry kernel
  takes two edges for one) that does not face its neighbour's way within
  `angle` leaves also where the triangles made are slivers, as long as each
  is wider than that; where its corner lies on the neighbour's next edge
  too, the triangle beyond that edge is split as well. Left as a face of
  its own, its sides are one line to the kernel and the solid is not valid.
- **Faces:** neighbouring triangles merge into one planar face while their
  normals lie within `angle` of the first one's (the largest triangle
  first) and their corners within `tolerance` of its plane. Faces are
  planar only: a curved region of the mesh (a round, a hole's wall) stays
  its planar facets, one face per facet that the angle does not merge (no
  cylinder is fitted to a group of faces). The face's plane lies midway
  between its corners along that normal or the triangles' mean normal,
  whichever they spread less along, so that every corner lies within
  `tolerance` of it. A face whose loops of mesh edges cross or touch each
  other in its plane other than at a shared corner, or nest the wrong way
  (the largest loop clockwise seen from outside, another
  counter-clockwise), is folded over a triangle turned against it (a
  sliver turned over by a file's rounded coordinates, a 3MF file's six
  decimals or an STL file's single precision, or by the weld, which the
  sliver step could not split away; left so, the geometry kernel would
  find `a face's boundary crosses itself` or `a face's boundary loops
  cross or lie outside one another`). The triangles on those loops' edges
  become faces of their own, and the rest of the face one face per part
  joined across edges, until no face is folded (a triangle without area
  stays in its face). A face's loops follow its triangles' edges, the
  outer loop first; a run of edges between the same two faces whose inner
  corners lie within `tolerance` of a straight line is one edge, unless
  that edge would cross or touch another edge of either face in its plane,
  join the same two corners as another edge of the face, leave a loop of
  fewer than three edges, or turn its loop the other way round in the
  face's plane than its mesh edges go, each edge taken in the loop's
  direction (a narrow face); it is then the run's mesh edges again.
- **Limit:** at most 500000 triangles (`MAX_TRIANGLES`): `the mesh has
  812345 triangles; Faceted solid takes at most 500000`.
- **The body:** the faces go to `Kernel::boundary_body` (the IFC import's
  builder: one solid per closed shell), adopted under the feature's face
  names `<feature>:import(<n>)` in the face order; the new body is
  `<feature>.b0` (`Body<n>`). The feature fails, converting nothing, when
  a face is left out or a shell is not closed, the kernel finds the solid
  invalid, or its volume (less its cavities') differs from the mesh's by
  more than `tolerance` times the mesh's area.
- **Refusals in words:** faces the builder does not build into a closed
  solid are refused with why, no face or edge numbers: `the 120 planar
  faces of the mesh do not build a closed solid (3 left out; it is open:
  an edge is on one face only; an edge could not be built); no geometry
  was converted`. An invalid solid is refused with what the kernel's
  checker found, e.g. `the faceted solid is not valid (a face's boundary
  crosses itself); no geometry was converted`. The reasons are what the
  checker finds in what was built (`Kernel::validity_problems`:
  `<sub-shape kind> <problem>` keys) and what the builder could not build,
  read from its notes (`face <n>: …`, `edge <n>: …`, `curve <n>: …`,
  `surface <n>: …`), each phrase once (`features/mesh_convert/validity.rs`,
  `notes_in_words`). The builder's first note itself, which numbers faces
  and edges, is the failure's detail for agents only
  (`FeatureError::detail`: `… (the geometry kernel's first note: face 12:
  …)`), and an invalid solid's refusal gives the agents the kernel's
  findings by face (`<feature>:import(<n>)` is face `n`) and those faces'
  measures.
- **The mesh body** stays as it was. `add_feature` (also at a timeline
  position) hides it in the same undo step (`document/mesh_convert.rs`),
  and refuses a faceted conversion that fails with `ConvertMesh1: <the
  reason>`, so that nothing changes and the mesh body stays shown.
  Editing, suppressing or deleting the feature later leaves the mesh
  body's visibility as it is. A Show When condition on the mesh body
  (`visible_when`) stays, but while a faceted conversion of the body is in
  the timeline (suppressed or not) it does not show the body, and the
  body's `warnings` (query `bodies`) say `show when: not followed while
  ConvertMesh1 replaces this mesh body`; once the feature is deleted, or
  edited to the analytic mode, the body follows the condition again.

Tests: `core/model/src/features/mesh_convert/faceted_tests.rs`
(`core.model`: a cube of 12 triangles is 6 faces, a block with a through
hole one solid of the expected volume, a mesh with one triangle removed
refused with its 3 open edges, vertices 0.005 mm apart welded at 0.01 mm,
the feature on the mock kernel with the mesh body hidden and Undo, a mesh
body's Show When condition kept, not followed while converted and
followed again after the delete; duplicate triangles, a wall of no
thickness between two cubes, a cube inside another as a cavity and an
island in it, crossing shells refused, a sliver at a T-junction, the open
and the non-manifold refusal, the checker's problems in words; four
corners near one line not split back and forth, a straight edge that
would cross a slot of its face found, a loop left with two edges found, a
stepped top's plane midway between its corners; a sliver turned over by
rounding split away, a face folded over a turned triangle unfolded into
faces whose loops neither cross nor nest the wrong way, the folded
triangles found from a face's loops, a straight edge that would turn a
narrow face's loop round found whichever way its run goes, a square's
straight edges against their runs kept;
`faces_that_do_not_close_are_refused_in_words`,
`builder_notes_are_said_in_words`, the mock kernel's `boundary_left_out`
giving the builder's report).
`cli.mesh_convert_faceted` (`tools/cli/tests/mesh_convert_faceted.json`:
an STL file's plate and a torus's mesh through the OCCT kernel; a box
with a box inside it and two boxes in the same place written to one STL
file each, converted at a weld of 0.1 mm into a hollow solid and a box
that export to STEP and read back with their volumes).
`cli.mesh_convert_faceted_3mf` (`tools/cli/tests/mesh_convert_faceted_3mf.json`):
a block with rounded top edges, a small hole, a narrow slot and a shallow
dimple written to a 3MF file and to an STL file, each read back and
converted at the defaults (0.01 mm, 0.5 degrees) into a valid closed
solid with the design's volume and box; the 3MF mesh with its upward
triangles taken away is refused as open, in words, and stays as it was.
