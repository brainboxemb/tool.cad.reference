{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "mesh_repair",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/mesh_repair.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/mesh_repair.json)

Mesh tools for reverse engineering \> Repair: mesh\_repair

## Native reference text

### Repair: mesh_repair

```json
{"type": "mesh_repair", "body": "F2.b0", "tolerance": 0.01, "max_hole": 10}
```

A new mesh body repaired, in this order:

1. **Weld:** vertices within `tolerance` (mm, 0 to 1; 0 welds none) of a
   vertex kept before them are that vertex (the nearest). Where that
   would leave an edge on other than two triangles in a mesh whose every
   edge is on two as it is (walls thinner than `tolerance`), the mesh
   keeps its topology instead, as Convert Mesh's Faceted solid welds it:
   only edges no longer than `tolerance` collapse, so a closed mesh stays
   closed.
2. Triangles left with two corners the same go (without area), and of
   triangles on the same three vertices all but the first (lying on
   another).
3. **Manifold:** at an edge of more than two triangles the two largest
   stay; a vertex where separate fans of triangles touch becomes one
   vertex per fan.
4. **Orient:** the triangles are turned to agree with their neighbours
   across every edge, a closed shell outwards, an open surface the way
   most of its area already faced. A piece that cannot be oriented (a
   one-sided surface) is oriented from its largest triangle, and across
   each edge where it then turns over onto its other side the smaller of
   the two triangles is removed; the rest is oriented again, the holes
   left are filled in step 5, and every closed shell is then turned
   outwards. A piece still left one-sided is left as it was, with a
   warning.
5. **Holes** up to `max_hole` across (mm; the diagonal of the box of the
   hole's rim) are filled: ears clipped in the rim's plane, or a fan to
   its centre where no ear is free (at most 4096 edges round). A rim that
   passes a corner twice is filled as the loops it makes there. No new
   triangle lies on an edge the mesh has, also not between corners at the
   same points as that edge's (copies of a corner that step 3 separated,
   which a later weld joins again), so the mesh stays manifold after a
   second Repair and in Convert Mesh. Without `max_hole` no hole is
   filled.

   Welded again at `tolerance` (as Convert Mesh's Faceted solid welds it)
   the result keeps every edge on at most two triangles: the
   holes are found and filled with step 3's copies of a corner joined
   again, so a hole that passes a point where surfaces touch is filled as
   the loops it makes there, and the corners where separate fans still
   touch are separated again afterwards. A fan's centre within `tolerance`
   of a vertex (a hole about the weld tolerance across) would be welded
   into it, so none is made: the fan is one from a corner of the hole
   whose new edges are all free, and without one the hole is left open
   and said. A triangle standing alone (none of its edges on another
   triangle) is removed before the fill (`Removed 1 triangle standing
   alone (none of its edges on another triangle)`): its rim filled would
   be the same triangle the other way round, which that weld leaves as
   the one triangle with its three edges open.
6. **Flat pieces:** a closed piece that encloses no volume and is flat
   within `tolerance` (two layers of triangles: a thin wall the weld
   pressed together in a mesh that is open elsewhere, or a flat open piece
   filled in its own plane) is removed and counted (`Removed 2 flat pieces
   with nothing inside`). A mesh of nothing else is left as it is.

Information, a line for each kind of repair: `Welded 478 vertices to
others`, `Removed 1 triangle lying on another`, `Turned 1 triangle to face
the same way as its neighbors`, `Removed 3 triangles where the surface
turned over onto its other side`, `Filled 1 hole in the mesh`, `1 hole
larger than the size to fill was left open`, or `the mesh needed no
repair`; the pieces that cannot be oriented are the warning's (`2 pieces
of the mesh could not be oriented …`). Default name `Repair<n>`.

What it left open is said too: with holes larger than
`max_hole`, the widest of them, rounded up to a micrometre (`The widest
hole left open is 12.346 mm across: a Largest Hole of at least that fills
it`); holes of more than 4096 edges (`1 hole with more than 4096 edges was
left open`); holes too small to fill at the weld (`2 holes too small to
fill at the weld tolerance were left open`); edges of one triangle that
make no closed rim (`Edges of one triangle only that make no closed rim,
left open: 5`, where the surface's open edges do not join up into a loop);
and every edge of one triangle left, corners at one point counted as one
(`Edges of one triangle only left in the mesh: 698`): the count Convert
Mesh's Faceted solid finds at the same weld.

Tests: `core/model-leaves/src/mesh_tools/tests.rs` (repair welding, orienting,
filling and leaving a large hole open);
`core/model/src/features/mesh_convert/faceted_tests.rs`
(`repair_mesh_makes_no_fan_centre_that_its_own_weld_would_join_to_a_corner`:
a hole about the weld across left open and said, Faceted solid at the same
weld finding it open only;
`repair_mesh_removes_a_triangle_standing_alone_rather_than_fill_its_rim`:
a lone triangle beside a box removed, the box converting;
`repair_mesh_keeps_a_closed_mesh_closed_where_its_weld_would_tear_it`;
`repair_mesh_removes_flat_pieces_without_volume_and_convert_mesh_counts_them`;
`repair_mesh_removes_a_flat_open_piece_its_fill_would_close_without_volume`);
`cli.mesh_repair_weld_reported` (a reported
design's repairs converted at their welds).
