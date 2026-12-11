{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "chamfer",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/chamfer.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/chamfer.json)

Feature definitions \> chamfer

## Native reference text

### chamfer

```json
{"type": "chamfer", "body": "F2.b0", "edges": ["E{…|…}"],
 "size": {"type": "equal_distance", "distance": 2}, "flip": false}
```

`size` is `{"type": "equal_distance", "distance": d}`, `{"type":
"two_distances", "distance1": d1, "distance2": d2}` or `{"type":
"distance_angle", "distance": d, "angle": a}` (0 < a < π/2). The first
distance and the angle (from that face) are measured on the first face of
the name (`E{<first>|<second>}`) of the first edge the set lists in a
tangent chain, or on its second face with `flip`; the chain's other edges
measure on the same side (the geometry kernel carries it along the chain),
whatever order their own names list their faces in.
The general form has edge sets with a reference face:

```json
{"type": "chamfer", "body": "F2.b0", "sets": [
  {"edges": ["E{…}"], "faces": ["F2:end(…)"],
   "size": {"type": "two_distances", "distance1": 5, "distance2": 3},
   "reference_face": "F2:side(c4[c3,c1])", "flip": false, "tangent_chain": true}],
 "corner": "chamfer"}
```

- `reference_face`: the face the first distance and the angle are
  measured on; every edge of the set must border it, and `flip` takes the
  edge's other face. Tangent chains as for fillets. A reference naming
  one piece of a split face (`F2:end#1`) counts for an edge bordering
  another piece of it (`F2:end#0`), when only one of the edge's faces is
  such a piece (mitcad#3385).
- `all_edges` (default false, mitcad#793): every edge of the body as it is
  when the chamfer is computed, as for fillets (no `edges` or `faces`,
  the only set).
- Slots: `size.distance`, `size.distance1`, … for the first set,
  `sets[i].size.distance`, … for the others.
- `corner` shapes the vertices where three or more bevelled edges meet:
  `chamfer` (default) is OCCT's corner face; `miter` runs the bevels on
  until they meet, with no face of its own (a corner of convex and
  concave edges is unsupported); `blend` cuts the bevels across twice
  their largest distance from the vertex and closes the corner with a
  patch named `corner(<vertex>)` that meets the bevels and the faces at an
  angle. Where the ends of those cuts lie in one plane (three planar
  bevels of a block's corner) the patch is that plane, which also cuts
  the faces between the bevels straight from one bevel's cut to the next
  (the corner the `.f3d` files store, mitcad#3693); elsewhere it runs
  through the faces' edges.
  Where no three bevelled edges meet, `miter` and `blend` make the plain
  chamfer with the warning `the miter corner type shapes nothing here`
  (whether .f3d corner types change two-edge vertices is unknown).
- New faces: `<chamfer>:chamfer(<edge>)`, `<chamfer>:corner(<vertex>)`.
- The vertex form (`vertices` instead of edges or sets, mitcad#3943) cuts
  corners off instead: [Chamfer's vertex form](#chamfers-vertex-form-mitcad3943).
- Bevels of whole circles that run over a neighbouring face are built as
  rings, as for fillets.
- A failed bevel is built again on the body with merged edge pieces, and
  an input's own faults away from it are taken over, as for fillets.
- Edge overflow (mitcad#1232): a bevel wider than a face next to its edge
  (its contact on that face running past the face's far edge) goes on past
  that edge at its full size and is cut by the faces beyond: the face
  beyond cuts it where the bevel meets it (a face falling away from the
  narrow face, or a slope it runs into); where it cannot meet that face (a
  wall rising past the narrow face's far edge, on any of the narrow face
  types below, mitcad#1238), the bevel is cut at the far edge, the wall's
  faces continued down to it along their own surfaces (a plane or cylinder
  as itself, a B-spline flank to its bounds and extrapolated past them),
  and where the bevel comes out of a thin wall again near the far edge it
  cuts through the wall. The
  narrow face vanishes where the bevel is wider than it and stays,
  narrower, where it is not: along part of an edge or all of it, on one
  or both sides, round a closed edge, over several narrow faces in a row,
  any surface beyond (a thread's B-spline flanks); the narrow face itself
  a plane, cylinder, cone, sphere or torus. All sizes, `flip` and `reference_face` as elsewhere, and the
  corner types: the bevel is built on the body with the narrow faces
  continued past their far edges (the space beyond filled, a wall there
  taken away), and that space is cut out again and the walls are put back
  (geometry/src/cutouts.hpp). The bevel's faces are
  `<chamfer>:chamfer(<edge>)`, the pieces of the narrow face left keep its
  name, a wall's face continued down the wall's. It is never built
  smaller than asked (no 0.1 % smaller retry where a face beside the edges
  is narrower than the bevel): where it cannot be built so, the error says
  so in words with the edge and faces as its places (mitcad#1612): the
  message reads `…; the chamfer is wider than the face beside its edge
  and would take that face away, but cannot meet the face beyond it`, the
  `detail` (MCP) `…; the chamfer of edge E{…} is wider than face F…,
  which it would take away, and cannot meet face F… beyond it`. This one
  path (mitcad#1819) is taken also where the geometry kernel's bevel
  leaves the body open (its band ending on the narrow face's continuation
  where the face beyond does not reach): an open result is a failure of
  the kernel's try, and where nothing builds and a face beside the edges
  is narrower than the bevel the error is the words above alone, never
  that the result is not a closed solid. A result where the faces beyond,
  grown out, would cover all of the bevel (it reaches past them too) is
  not taken; it fails so. Roundings take the same path (see
  [fillet](#fillet)). A narrow face that is a B-spline surface (an
  imported body's, or a sweep's) is continued as the plane, cylinder,
  cone, sphere or torus it is within 1e-4; round a closed chain each
  narrow face then looks for the material past it only within its own
  part of the chain (between the planes that part it from the next faces
  at the chain's corners), and that material is put back whole, the faces
  beyond grown out to meet the bevel (mitcad#1849). A narrow face of free
  form cannot be continued: the error then adds `: the face beside its
  edge is a free-form surface, which cannot be continued past its far
  edge`. Where an overflowing bevel meets other bevels
  at a vertex (mitcad#1238), the corner is built as without the overflow
  on the body continued past each edge's narrow faces on its own; where
  the corner type cannot build it there, the error adds the corner's
  failure and the other corner types that build it, `…; past the narrow
  face the corner fails: …; the corner type chamfer or miter builds it`.
- Past the flat faces at an edge's ends (mitcad#2229, GitHub #566): a
  bevel of a straight convex edge between two planes that ends at both
  vertices on a flat face of a rounded body, the face ending in a rounding
  tangent to it, and whose section (the bevel's triangle, projected along
  the edge onto the end face's plane) runs out of that face with no
  material past its plane: on GitHub #375's second design the back's
  bottom edge bevelled wider than about 4.09 (the flat face at its ends
  reaching 2.89 from it along the diagonal) stood out past that face, the
  rounding beyond left untrimmed under it, and above 5 failed. Where the
  bevel's cap on the end face leaves it across the edge of the rounding
  beyond and comes back (there between about 4.09 and 5), the kernel cuts
  the cap by that rounding between the two crossings (port patch 2229):
  one bevel face, the end face kept in its two corner pieces. At 5 the
  cap runs from one end of that edge to the other, wholly outside the end
  face: it is cut by the rounding alone and the end face goes (the same
  patch). Wider, the bevel's contacts leave the bottom and the back onto
  the half balls before the edge's ends and its end is cut by the balls
  and the rounding between them: the kernel took each end's cut of a ball
  the long way round its circle where it found the cut's ends in reverse
  order on a piece of the circle; it now trims such a piece from the lower
  end to the higher (the same patch). At exactly 10 the bevel touches the
  bottom and the back at one point each and takes both away whole, built
  at its size with one bevel face (mitcad#2329). Where the bevel touches
  neither face beside the edge, it is refused before the kernel (see
  [fillet](#fillet)): `chamfer failed; the bevel is wider than the body at
  its edge and touches neither face beside it: the largest distance that
  fits is 10.000 mm`.
- Chain ends against a plane (mitcad#1819, the owner's rebuilt case of
  GitHub #353): where the kernel cannot end a bevel at a chain's end because
  the one face there beside the edge's own two is a plane that does not
  reach across the bevel (a band standing out from a bore's wall, flush
  with the collar's end face, the bore's rim bevelled from one end wall of
  the band to the other; at any size), the bevel ends on that plane, the
  end wall grown out along it to meet the bevel, as on a plane that does
  reach across: the material past the plane near the end (within a box of
  1.5, 2.2 or 3 times the bevel's reach) is taken off, the bevel built on
  that body (the narrow-face path included) and the material put back,
  the faces of one surface joined, the bevel's faces named after the input's
  edges. The same holds on the body with the narrow faces continued, and
  for roundings. A bevel of convex edges that the kernel builds larger than
  its body (folded out) gives way to these tries first, and stands with
  its warning (mitcad#1253) only where none builds.
  `geometry.suite.dressup_takes_face` (a tube with a shelf in its bore),
  `cli.chamfer_end_wall_reported`.
  A bevel of concave edges (mitcad#1260, an octagon's foot on a disc)
  adds material: past the narrow face's far edge, where the face beyond
  falls away (a convex far edge), it is cut by that face's surface
  continued (the disc's rim cylinder grows up to the bevel), never left
  hanging out past it, so nothing lies outside the body's original
  extent. Where the bevel's contact touches a far edge exactly (the
  bevel as wide as the narrow face at a point, which ends the face in a
  point there, or covers it with the face gone: an octagon's foot
  chamfered as wide as the ring of the disc at its flats), it is built
  the same way where the result is one valid closed solid and the
  dressup check (mitcad#1253) finds nothing of the bevel hanging out or
  turned over
  (mitcad#1613); pieces of one surface that cannot be joined into a valid
  face there stay apart. Otherwise it fails in plain words, `the chamfer
  reaches exactly to the far edge of the narrow face beside its edge: its
  contact touches that edge in a point, and the chamfer cannot be built
  there as a sound solid at this size`.
- A bevel the geometry kernel cannot build fails with what was asked in
  its error, the kernel's own message kept at its end (mitcad#1185): the
  selected edges and the faces their chains end against, `chamfer: the
  geometry kernel could not build the bevel of edge E{…}, its chain ending
  against face F3:chamfer(…) (kernel error: …)`, or after the kernel's
  explanation, `chamfer failed; the distance may be too large for the
  edges (edge E{…}, …)`. Those are the agents' texts: the error's
  `detail`, which the timeline's and MCP's `error` carry; a person reads
  the message without the names, the edges and faces painted from its
  `places` (mitcad#1612, "Errors: message, places and detail").
