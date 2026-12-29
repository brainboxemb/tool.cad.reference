{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "chamfer",
  "type": "reference",
  "url": "/mitcad/0.98.0/features/chamfer.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.98.0/features/chamfer.json)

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

What both dressups share (where a bevel ends, how chains continue, the
ways round a failure and the refusals in words) is under [What roundings
and bevels share](#what-roundings-and-bevels-share); the chamfer's own
behaviour is below and in the subsections of this entry.

- `reference_face`: the face the first distance and the angle are
  measured on; every edge of the set must border it, and `flip` takes the
  edge's other face. A reference naming one piece of a split face
  (`F2:end#1`) counts for an edge bordering another piece of it
  (`F2:end#0`), when only one of the edge's faces is such a piece.
- `tangent_chain` (default true): as for fillets ([Tangent chains of the
  dressups](#tangent-chains-of-the-dressups), [The selected edges
  alone](#the-selected-edges-alone)).
- `all_edges` (default false): every edge of the body as it is when the
  chamfer is computed, as for fillets (no `edges` or `faces`, the only
  set).
- Slots: `size.distance`, `size.distance1`, … for the first set,
  `sets[i].size.distance`, … for the others; `setbacks[i].distance`.
- `corner` shapes the vertices where three or more bevelled edges meet:
  `chamfer` (default) is OCCT's corner face; `miter` runs the bevels on
  until they meet, with no face of its own (a corner of convex and
  concave edges is unsupported); `blend` cuts the bevels across twice
  their largest distance from the vertex and closes the corner with a
  patch named `corner(<vertex>)` that meets the bevels and the faces at an
  angle. Where the ends of those cuts lie in one plane (three planar
  bevels of a block's corner) the patch is that plane, which also cuts
  the faces between the bevels straight from one bevel's cut to the next
  (the corner the `.f3d` files store); elsewhere it runs through the
  faces' edges. `setbacks` sets a blend corner's distance per corner
  ([Setback distances per corner](#setback-distances-per-corner)).
  Where no three bevelled edges meet, `miter` and `blend` make the plain
  chamfer with the warning `the miter corner type shapes nothing here`
  (whether .f3d corner types change two-edge vertices is unknown).
- New faces: `<chamfer>:chamfer(<edge>)`, `<chamfer>:corner(<vertex>)`.
- The vertex form (`vertices` instead of edges or sets) cuts corners off
  instead: [The vertex form](#the-vertex-form).
- Bevels of whole circles that run over a neighbouring face are built as
  rings, as for fillets ([Rings](#rings)).
- A failed bevel is built again on the body with merged edge pieces, and
  an input's own faults away from it are taken over, as for fillets ([The
  kernel's second tries](#the-kernels-second-tries)).
- A bevel wider than a face next to its edge goes on past that edge at
  its full size ([Edge overflow](#edge-overflow)); it is never built
  smaller than asked.
- Chain ends against a plane, past the flat faces at an edge's ends: as
  for fillets ([Narrow faces taken away](#narrow-faces-taken-away),
  [Past the flat faces at an edge's ends](#past-the-flat-faces-at-an-edges-ends)).
- A bevel of concave edges adds material: past the narrow face's far
  edge, where the face beyond falls away (a convex far edge), it is cut by
  that face's surface continued (a disc's rim cylinder grows up to the
  bevel of an octagon's foot standing on it), never left hanging out past
  it, so nothing lies outside the body's original extent. Where the
  bevel's contact touches a far edge exactly (the bevel as wide as the
  narrow face at a point, which ends the face in a point there, or covers
  it with the face gone: an octagon's foot chamfered as wide as the ring
  of the disc at its flats), it is built the same way where the result is
  one valid closed solid and the dressup check ([Checks of the
  result](#checks-of-the-result)) finds nothing of the bevel hanging out
  or turned over; pieces of one surface that cannot be joined into a
  valid face there stay apart. Otherwise it fails in plain words, `the
  chamfer reaches exactly to the far edge of the narrow face beside its
  edge: its contact touches that edge in a point, and the chamfer cannot
  be built there as a sound solid at this size`.
- A bevel the geometry kernel cannot build fails with what was asked in
  its error, the kernel's own message kept at its end: the selected edges
  and the faces their chains end against, `chamfer: the geometry kernel
  could not build the bevel of edge E{…}, its chain ending against face
  F3:chamfer(…) (kernel error: …)`. Where the chamfer's maker tells where
  its computation stopped (OCCT port patch 3385, as the fillet's patches
  0320 and 0330 do), the refusal says it in the fillet's words for a
  bevel: `chamfer failed; the geometry kernel finds no start for the
  bevel along an edge: …`, `the bevel along an edge stops part of the
  way: …`, bevels of two edges that overlap, cross or intersect each
  other, `the geometry kernel cannot end the bevel at a vertex where more
  than three sharp edges meet: …` and the other corners with why; the
  person reads it with the contour's edges and the vertex painted, the
  error's `detail` names them. Without a record of where it stopped, the
  refusal is `chamfer failed; the distance may be too large for the edges
  (edge E{…}, …)`. Those are the agents' texts: the error's `detail`,
  which the timeline's and MCP's `error` carry; a person reads the
  message without the names, the edges and faces painted from its
  `places` ("Errors: message, places and detail"). Code:
  `geometry/src/dressup.cpp` (`chamfer_failure`, `placed_failure`,
  `corner_failure`),
  `third_party/vcpkg-ports/opencascade/3385-brepfilletapi-chamfer-says-where-it-fails.patch`.
  Test: `geometry.overhanging_boss_words` (a plate with a boss
  overhanging the top's rim by 0.000001 mm at the outline's closing point,
  chamfered: built, or refused in these words, never the bare texts that
  guess).

#### The vertex form

A `chamfer` with `vertices` cuts corners off a body: each corner by the
triangle through the points at its distances along its three edges from
the vertex, the rest of those edges left straight and sharp. It is a form
of its own, next to the edge form:

```json
{"type": "chamfer", "body": "F2.b0", "vertices": [
  {"vertex": "V{…}", "distance": 2},
  {"vertex": "V{…}", "distances": [{"edge": "E{…}", "distance": 2},
                                   {"edge": "E{…}", "distance": 4},
                                   {"edge": "E{…}", "distance": 6}]}]}
```

- The form: `body` and `vertices`, a list of at least one corner, each
  vertex once. A corner has `vertex` and exactly one of `distance` (Equal
  Distance: the same distance along each of its three edges) and
  `distances` (Three Distances: each of the vertex's three edges by name
  with its `distance`, each edge once). The form has no `edges`, `sets`,
  `size`, `flip`, `reference_face`, `faces`, `all_edges`, `corner` or
  `setbacks`; a definition with any of them, with neither or both of
  `distance` and `distances`, with another key, or with an empty
  `vertices` is refused. A chamfer keeps its form: an `edit_feature` that
  would make an edge chamfer a vertex chamfer, or the other way round, is
  refused (`a chamfer keeps its type: …`). A refused command changes
  nothing.
- Slots: `vertices[i].distance` and `vertices[i].distances[k].distance`
  take numbers, parameter names and expressions as other slots do. A
  value that is not a finite length greater than zero is refused at
  `add_feature` and `edit_feature` (and fails the feature when a
  parameter later makes it so); a vertex listed twice, a Three Distances
  corner with other than three distances or with an edge twice, and a
  name of a feature that does not come before the chamfer are refused.
- Each corner is checked on the body as the chamfer gets it (all of them
  on the same body, before any is cut; one that fails fails the feature
  and the body stays as it was): the body is one valid closed solid whose
  every edge lies between two faces; at the vertex exactly three distinct
  straight edges of some length and three distinct planar faces meet,
  each edge between two of the faces and convex. Refused, each with its
  own message: a vertex the body does not have, another number of edges
  or faces, a curved edge or face, faces that meet smoothly, an inside
  corner (every edge concave) and a mixed one (some concave; the concave
  edges are among the places), an open or non-manifold body, a distance
  that is not inside its edge (it must leave at least 1e-6 mm, or twice
  the corner's tolerances where they are wider, to the edge's other end),
  an edge in `distances` that does not meet the vertex.
- The cut is the tetrahedron V P1 P2 P3 (P1, P2 and P3 on the edges at
  their distances), a bounded tool cut out of the body, never a plane
  through it. It must not reach any face or edge of the body other than
  the corner's three faces and edges (`the vertex chamfer reaches past the
  faces at the corner`, the face or edge among the places), another
  corner's tetrahedron (`two vertex chamfers meet`), and two corners at
  the ends of one edge must leave room on it (`the vertex chamfers at the
  two ends of an edge take up its whole length`, the edge and both
  vertices among the places). After the cut the result must be one valid
  closed solid, each corner's triangle one whole face of its area, and
  the volume the body's less the tetrahedra's (1e-7 relative).
- Errors say what is wrong in words; the vertex, and the edge, face or
  second vertex where one is involved, are the error's places, and its
  detail names them for agents.
- Names: the new face of a corner is `<chamfer>:vertex(<vertex>)`, the
  vertex as the body names it, whatever the order of `vertices`. The
  body's faces keep their names (the three at each corner trimmed), so
  each shortened edge keeps its name; the triangle's edges are named by
  its faces as any edge is (`E{F2:end(…)|F3:vertex(V{…})}`).
- The kernel's family: `Kernel::vertex_chamfer`
  (`core/model-base/src/kernel.rs`), the bridge
  `core/ffi-kernel/src/kernel/vertex_chamfer.rs`, the geometry
  `geometry/include/mitcad/geometry/vertex_chamfer.hpp`. A pattern's or
  mirror's copies take a vertex chamfer among its features at the copies'
  corners ([Vertex chamfers among a pattern's
  features](#vertex-chamfers-among-a-patterns-features)).
- Tests: `geometry.vertex_chamfer`
  (`geometry/tests/test_vertex_chamfer.cpp`: a 40 × 30 × 20 box's corner
  at Equal Distance 5 and Three Distances 2, 4, 6 with the triangle's
  corners, area and the volume, two corners in either order, both ends of
  the 20 mm edge at 10 and 9, a hole beside the corner at 5 and 10, and
  the refusals of a pyramid's apex, an L block's inside top corner, a
  pocket's bottom corner, a quarter cylinder's corner, 0, −1 and 20 mm on
  the 20 mm edge, a vertex of another body, an edge not at the vertex, an
  edge or a vertex twice), `cli.vertex_chamfer`
  (`tools/cli/tests/vertex_chamfer.json`: the same box through commands,
  a parameter and expressions, edits, Undo and Redo, refused edits and
  corners), `core/model-tests/features-solid/src/vertex_chamfer_3943_tests.rs`
  (the mock kernel: what reaches the kernel, names in either order, save
  and reload, parameter edits, Undo and Redo, invalid creations and edits
  that change nothing) and the form's own tests in
  `core/model/src/features/chamfer.rs`.

#### Vertex chamfers among a pattern's features

A `chamfer` of the vertex form among the `features` of a pattern or
mirror is repeated at each element as the edge form is
([Fillets and chamfers among the features](solid-features.md#fillets-and-chamfers-among-the-features)):
not copied, but applied again on the copies of its corners, with its own
distances (parameters), all elements of one body in one operation.

- **By name.** A corner's vertex is named by its faces' copies at the
  element (`V{F6:inst1(F2:end(…))|F6:inst1(F2:side(…))|…}`), as an
  edge's name is, where a body the pattern changed or made has that
  vertex: a box patterned with its corner, a boss with its corner. A Three
  Distances corner's edges are renamed alike, each keeping its distance.
- **By place.** Where no face of the corner is copied (a vertex chamfer
  patterned or mirrored without the features its corners are of), the copy's
  corner is the body's vertex at the original vertex's point (on the body
  before the chamfer) moved by the element's transform, within 1e-4 mm
  (`Kernel::vertex_point`, `Kernel::vertex_positions`). A Three Distances
  corner's edges there are, of the body's edges between two of that
  vertex's faces, the one whose direction (`Kernel::edge_middles`'
  tangent) is nearest the original edge's direction moved there, where no
  other runs as near; an edge the original chamfer itself shortened (a
  mirror image's corner on the same edge) keeps its direction, not its
  middle, so it is found too. A mirror with `edges_by_name` takes corners
  by name only, as it takes edges.
- **Not found.** A corner found neither way (a copy off the body, an edge
  at it running as two others do) is left out with the warning
  `<chamfer> is not repeated where the copies lack the corners it cuts
  off (element k)` (`elements k, …` for several); a vertex chamfer no copy
  finds a corner for fails the pattern with `no copy of the corners
  <chamfer> cuts off is on a body`. A corner is never dropped without one
  of these.
- **Names.** The copies' new faces are the pattern's:
  `<pattern>:vertex(<the copy's vertex>)`, e.g.
  `F4:vertex(V{F2:end(…)|F2:side(c3[…])|F2:side(c4[…])})` for a mirror's
  image found by place.

Code: `core/model/src/features/dressup_copies.rs` (`named_corners`,
`PlacedCorner`, `vertex_at_place`, `corner_edges_at`, the vertex form in
`CopyNames::definition`, `present` and `merged`, the corners' search in
`repeat_dressup`), `core/model/src/features/pattern.rs` (`unreached`).

Tests: `core.model`'s `dressup_copies` unit tests
`a_vertex_chamfers_corners_follow_the_copies`,
`vertices_are_found_by_their_place` and
`a_corners_edges_are_found_by_their_direction_at_the_copy`;
`core.model.features-solid`'s `vertex_chamfer_pattern_4022_tests`
(a boss and its corner patterned and mirrored, Equal Distance and Three
Distances, by name; the corner patterned alone, refused in words without
the corners' places and found at them, a copy off the block left out with
the warning); `cli.vertex_chamfer_pattern`
(`tools/cli/tests/vertex_chamfer_pattern.json`, the 40 × 30 × 20 box of
`cli.vertex_chamfer`: its corner mirrored alone about x = 20 and patterned
alone along y, one copy off the box with the warning, the box patterned
with its corner into a new body, Equal Distance 5, the parameter changed,
Three Distances 6, 2 and 4 with the mirror's face's area and box, Undo).

#### The other corner types in a refusal's words

When a chamfer wider than a narrow face fails and its try past the narrow
face at a corner failed too, its error says why the corner fails and which
other corner types build the chamfer (`…; past the narrow face the corner
fails: …; the corner type chamfer or miter builds it`; [Edge
overflow](#edge-overflow)). To know that, the whole chamfer is built again
with each of the other two corner types, with all its ways round a failure
(about 9 s each on an imported body whose at-corner try left the body
open).

A corner type shapes only a vertex where bevelled edges of two contours
or more meet, three edges or more in all. Where none of the chamfer's
bevels (on the body or on any body of its ways round) meets such a
vertex, every corner type builds the chamfer step for step alike and
fails the same way, so the other corner types are not built and the
error ends after one round: it says why the corner fails, without `the
corner type … builds it`, which no corner type earned there. Nor are
they built for an error that is never shown: one that gives way to the
build of the selected edges without their tangent chains, or to the bevel
that folded out of the body. Where a bevel meets such a vertex, the other
corner types are built and the words name those that build it. A corner
type refused at once ([A refused rounding ends the operation at
once](#a-refused-rounding-ends-the-operation-at-once)) counts as one that
does not build it.

With `MITCAD_DRESSUP_TRACE` set, a chamfer that leaves them out prints
`for the words, the other corner types: not built, …` with the reason;
one that builds them prints each with its seconds.

A test reads those lines without setting the variable:
`detail::DressupTraceLines` (`geometry/src/dressup_words.hpp`) collects,
while it lives, the `dressup-trace:` lines (without that prefix) of the
fillets' and chamfers' steps the calling thread runs: chamfer_trace,
fillet_trace, the tries round a failure, the tube node lines of
`node_dressup.cpp` and the conic re-cut lines of `blend.cpp`. Standard
error gets them only with `MITCAD_DRESSUP_TRACE` set.

Code: `t_corner_shaped`, `t_error_gives_way` and the corner-type words in
`chamfer_unexplained`, `DressupTraceLines` and `trace_line`
(`geometry/src/dressup.cpp`). Test: `geometry.chamfer_narrow_face`
(`corner types`: the blend corner type's error builds the chamfer and
miter corner types and names them; `detail::corner_type_tries` counts
those builds. `corner types left out`: chamfers whose bevels meet no
vertex where bevelled edges of two contours meet, three edges or more (an
acute plate's two top edges at its tip, a tooth's tip facet's edges, a
wall's inner top and end edges, a socket's rim). Each whose trace says
the other corner types were not built builds none and names none that
builds it; at least one fails past the narrow faces with each edge at a
corner apart failing, its error saying why the corner fails after one
round, and fails with the same words with the miter and blend corner
types).

#### A bevel running into a boss or pin standing in its band

A chamfer of a convex edge whose band on a face beside the edge reaches
material standing on that face (a boss or a pin rising from the face
inside its outline, nearer the edge than the bevel reaches along that
face: its distance on that face) is refused before the geometry kernel.
The bevel takes away the material under its band, the foot of what
stands there with it, so no bevel of that size ends on the face there.
The error says so in words, with how far the material stands from the
edge and how far the bevel reaches along the face (the edge and the
material's face are its places); agents read: `chamfer failed; the bevel
of edge E{…} reaches 160.000 mm along face F1:top, where face F2:side0
rises from it 65.000 mm from the edge; the bevel would cut that material
away`. A smaller distance on that face, or the chamfer before the boss is
added, builds. What counts as such material, for chamfers and fillets:
[Material standing in the band](#material-standing-in-the-band).

The case (two scripts of the stress corpus): a 2400 x 1600 x 1000 block
with two pins of diameter 190 on its top, centred on the bevel's contact
line 1e-6 or 1e-4 apart, the top's outer edges chamfered 160 across the
top and 80 down the sides. The way past narrow faces
(`over_narrow_faces`) would take the top for a narrow face whose far
edges are the pins' feet, build the bevel with the pins taken away and
put them back cut by the bevel's plane continued (two slivers 47.5 high),
on which a later rounding fails.

Tests: `cli.chamfer_protrusion_in_band_refused` (both blocks refused at
once with the block and both pins kept whole, the rounding after the
chamfer failing at once; a block with a pin standing clear of the band
chamfered with its exact volume).

#### A bevel across a whole strip above a rim

A chamfer whose band takes a narrow face beside its edges whole, all
along the chain of its selected edges on that face, is not refused as
running into material standing on that face where the material is a rim
beyond that strip: the face's inner loop lies no farther than the bevel
reaches along the face (0.001 mm more) from every point of every selected
edge of the face joined end to end with the edge (the edge's chain on the
face, whatever the angle where its edges meet). The bevel meets the rim as
a narrow face's far edge, as it does where the rim stands exactly as far
from the edge as the bevel reaches. Material standing beside a part of
the chain (a boss, a pin) is refused. The bevel is built the same
whichever way its edges are given (listed, or by tangent chain), and the
`.f3d` import reads them from the file.

Where such a chamfer is built past the narrow face (the geometry kernel
failing at the exact size), a wall standing on the face's outer side past
its far edge is taken away, the bevel built without it and the wall put
back ([Edge overflow](#edge-overflow)). Where the bevel's surface,
continued, comes out of the wall again, the wall loses its part on the
bevel's open side: the bevel runs on through it. A part the bevel's
surface meets only along the far edge is not cut away: there the bevel
reaches exactly to the far edge (its contact runs over no more than
0.001 mm of the wall's foot past it) and does not run into the wall,
which stands as it is.

The case: a band round a plate's edge, its vertical corners rounded 1,
above a rim 0.5 in from the band's sides with sharp corners, so the
band's bottom face is a strip 0.5 wide; its bottom edges (the straight
ones and the corner arcs) bevelled 0.5 across the whole strip. At the
corners the rim's corner stands 0.293 from the band's arc, nearer than
the bevel reaches. With the rim exactly 0.5 high, every side of the rim
is kept and the body is the band less the bevel plus the whole rim,
whichever way the edges are given (the bevel's plane continued down
through the rim would otherwise cut a prism 0.5 x 0.5 / 2 from one of
its sides).

Code: `ledge_chain` of `protrusion_in_band` in
`geometry/src/protrusion_in_band.cpp` (the chamfer's
`refuse_protrusion_in_band` in `geometry/src/dressup.cpp`; a rounding's
check is the same), `put_walls_back` and `foot_width` in
`geometry/src/cutouts.cpp`. Tests: `cli.chamfer_rim_as_high_as_bevel`
(the band over a rim 0.5 high, its bottom edges bevelled 0.5 three ways:
the eight edges without and with the tangent chain and the four straight
ones with it, each body with its exact
volume).

#### A chamfer without a tangent chain ending beside a rounded rim

A chamfer set with `tangent_chain: false` first asks the geometry kernel
for exactly the selected edges, as a fillet set does ([The selected edges
alone](#the-selected-edges-alone); OCCT port patch 3780): the contours
stop at the ends of the selected edges also where the next edge
continues them smoothly and bends round the body (a notch's side on a top
whose rim is rounded, running on down the edge between the notch's wall
and the rounding). The result is taken when it is one closed solid with a
bevel on every selected edge and on no other; its bevel faces past such
an end also hold the `face_end(<edge>)` name. Otherwise the chamfer is
built over the kernel's whole chain.

At the vertex where such a notch side meets the rim's tangent edge, the
side's bevel and the rim's meet: the side's contact on the notch wall
runs on to the edge between the wall and the rounding, the rim's bevel is
cut by the side's plane and the side's by the rounding (the result equals
the rim's bevel alone less the region above each side's bevel plane;
`geometry/tests/test_chamfer_selected_end_beside_rounded_rim.cpp`, ctest
`geometry.chamfer_selected_end_beside_rounded_rim`, and
`geometry.port.3780`). Where a notch side on the top is about as short as
the bevel is wide, or shorter, the bevels swallow each other there and the
chamfer fails at that corner (not solved; see the patch's section in
`third_party/vcpkg-ports/docs/opencascade-patch-tests.md`).

#### A bevel past a notch's short side to the bevel of the notch's back

A chamfer of a top's rounded rim and of a notch's back, the notch cut
across the rim so that its sides on the top are far shorter than the
bevel is wide (0.32 against 3.2; the sides not selected), builds (OCCT
port patch 3781). The rim's bevel ends at each side's outer vertex, cut
by the notch's wall, and reaches the top past the whole side; the back's
bevel ends at the side's inner vertex, cut by the same wall. The side
goes, the top's edge on the wall's plane runs from the back's bevel to
the rim's, and the wall grows over the step between the two bevels. The
rim's bevel alone in such a notch, without the back's, would need a new
face on the wall's plane facing the other way, which the kernel does not
make: that chamfer is refused (`geometry.port.3781`). The same body at a
fifteenth of the size (a 0.29
notch, a bevel of 0.24 and 0.12) builds with the guide of [A small
chamfer along edges that are not smooth
enough](#a-small-chamfer-along-edges-that-are-not-smooth-enough).

#### A short edge between converging edges consumed by the bevels

A chamfer around a loop of straight edges on a flat face, where a short
edge lies between two edges that converge (a pointed outline whose tip is
cut off by a short edge), builds once the chamfer is wider than that edge
allows: the bevels of the two converging edges meet each other on the
face before the short edge's own bevel reaches it. The two bevels then cut
each other from the face down to the point where all three bevels meet,
and the short edge's bevel is left as a triangle below the face (a tip 1
long between edges at 60 degrees, chamfered more than 0.866 across the
face). The result is the exact construction (the body cut by the planes
of the bevels; OCCT port patch 3939, `geometry.port.3939`).

- A lopsided tip, the chamfer so wide that the bevel of one of the
  converging edges reaches the face only past the other converging edge
  (outside the face where its own edge starts): the bevels meet as above
  (the faces beyond the other edge, cut back by their own bevels there,
  do not cut that bevel); a lopsided tip 1.25 long, chamfered 1.3 to 3
  across the face and half that down (OCCT port patch 3965,
  `geometry.port.3965`).
- Wider still, the bevel of the tip and the bevel of one converging edge
  both leave the face across the other converging edge before they meet
  (their lines on the face cross only outside it): the corner takes both
  lines on to where they cross, and the tip's bevel is consumed as above;
  the lopsided tip chamfered 4 or 6 across the face and half that down
  (OCCT port patch 3983, `geometry.port.3983`).
- Refused: the curved case, where a rounded rim's bevel runs over the
  rounding and the short edge's bevel lies wholly on the rounding and the
  wall beside it, with no line on the face the other bevels meet on (a
  notch's short sides in a rounded cylinder's top, the loop chamfered 12
  across).

#### A chain ending where the face beside its edge narrows to nothing

A small chamfer (0.2 to 0.5 mm, Equal Distance, `tangent_chain: false`)
of two edges along a sloped face: the sloped face (a ramp running up into
a top face) ends beside a wall whose straight part runs tangentially into
a rounding of radius 2. The ramp's side edges there are a line on the
straight wall and an ellipse on the rounding, tangent to each other. The
ellipse reaches the top tangentially, at the point where the rounding
meets the wall beyond it. At that vertex the ramp's face narrows to
nothing, and the edge between the top and the wall beyond continues the
ellipse smoothly. The geometry kernel stops its chain there (the ramp's
face is not tangent to the top across that vertex) and cannot end the
bevel (`Corner_EndAtIntersection`): the bevel there has run over the
ramp's narrowing face onto the top, and no face at that vertex crosses
it.

- `detail::partial_chains` takes a chamfer's chain of selected edges only
  that the kernel ends at a vertex where a face beside its end edge
  narrows to nothing and an edge no set selects continues the end edge
  smoothly. A face narrows to nothing where its two edges at the vertex
  meet tangentially, a cusp. The edge continues smoothly where it meets
  the end edge end to end in the same direction within the tangent
  chain's angle (`EdgeContinuations`) and does not run along the
  vanishing face. Such a chain is `vanishing`, the continuing edge its
  unselected one.
- Its bevel is built by the selected edges alone (`dressed_alone`, with no
  check for a tighter corner): the body is cut in the plane normal to the
  chain at that vertex, the part that holds the selected edges is
  bevelled by the kernel, and the rest is joined to it again. The bevel
  ends flat in that plane, and that face is named
  `<feature>:runout_end(<vertex>)`, as the flat end's
  (`detail::ended_flat`). No face end is tried: past that vertex the faces
  carry the bevel's cross-section on, so it would bevel the next edge. The
  result is taken when it is one valid closed solid that keeps each
  selected edge's bevel and holds no other face of the planes. Where it is
  not built, the chamfer is the kernel's own, and its failure says why.
  The whole tangent chain is not used: it would take in the top's edges
  past the vanishing face too. Fillets do not take this way: their chains
  are never `vanishing`.
- The refusal of a bevel wider than the face beside its edge
  (`overflow_failure`) does not count a selected edge that continues the
  edge smoothly at a vertex as a corner of bevels there: it is the same
  chain. A selected edge meeting it at a cusp counts.
- With Tangent Chain on, the chain runs on over the top's edges. At 0.5
  the kernel cannot build the corner where the three bevels meet at the
  top, and the refusal says why in words.
- **One of the two edges.** A chamfer with `tangent_chain: false` of one
  of the ramp's two side edges: the line runs tangentially into the
  ellipse at a vertex V, and the rounding is an inner corner of the
  walls (past V the wall turns away from the ramp, into the open). The
  kernel's own ends (port patch 3780) stop a chain only where the next
  edge bends round the material, so the line's contour runs on into the
  ellipse and the ellipse's back into the line; the whole chain's endings
  leave tool faces or lose the bevel. `detail::partial_chains` also
  extends a chamfer's chain that runs on (`runs_on`) where its first or
  last edge, selected or not, ends at a vertex where a face beside it
  vanishes and an unselected edge continues it smoothly: that edge is
  added unselected (`added_first`, `added_last`) and the chain is
  `vanishing`. The ways of `over_partial_chains` take the chains as the
  kernel runs them (`detail::without_vanishing_ends`). After the kernel's
  own ends and before the dressup over the whole chain, where every chain
  is so extended or one of selected edges only, the selected edges alone
  are bevelled on the part of the body between the planes normal to the
  chain at their ends where they meet an unselected edge
  (`dressed_alone`): the line's at V, the ellipse's at V and at the top.
  The whole chain comes after it: MitCad's tangent chain runs on past the
  vanishing face over the top's edges, which the kernel's chain does not
  hold, so its result could keep bevels on them. The bevel ends flat in
  each plane (`ended_flat`), those faces named
  `<feature>:runout_end(<vertex>)`. A face end is not tried there: the
  face beyond turns away from the material, so carrying the bevel on would
  groove the body. The result is taken when it is one valid closed solid
  that keeps the selected edge's bevel and holds no other face of the
  planes; else the whole chain follows.
- `dressed_alone` joins the pieces of the body back in any order: a piece
  that touches nothing joined yet waits for the pieces between (two
  planes cut a wedge across the body, which may leave pieces of it apart
  from the dressed part).

Code: `geometry/src/runout_dressup.cpp` (`add_vanishing_chains`,
`extend_where_vanishing`, `without_vanishing_ends`, `vanishing_face`,
`vanishing_continuation`, `dressed_alone`, `ended_flat`),
`geometry/src/dressup.cpp` (`over_partial_chains`),
`geometry/src/cutouts.cpp` (`overflow_failure`).

Tests: `geometry.chamfer_ramp_vanishing_end`
(`geometry/tests/test_chamfer_ramp_vanishing_end.cpp`: the reported
corner rebuilt in its own frame, the two edges chamfered 0.2 and 0.5 with
Tangent Chain off, each giving one valid solid with bevels on those two
edges only and one flat end, the edge along the top beyond kept whole, and
the volume taken equal to the kernel's bevel of the part cut at that
vertex; `test_each_edge_alone`: the line alone and the ellipse alone at
0.2 and 0.5, one valid solid bevelled on that edge only with one and two
flat ends, the volume taken equal to the kernel's bevel of that edge on
the part between the planes); the OCCT lab's case
`4087-ramp-face-vanishing-at-the-chamfer-end` (the kernel's end fails on
the whole body and builds on the part cut at that vertex).

#### A small chamfer along edges that are not smooth enough

A chamfer whose edges run along a rounding's contact on a face (the
tangent edge of a rounded rim of a fitted-spline outline) follows a smooth
guide that the geometry kernel puts through those edges. The guide of a
chamfer keeps within a thousandth of the chamfer's smallest distance of
its edges (0.001 mm for chamfers of 1 mm and more, and for fillets):
smoothing up to 0.001 mm off the edges whatever the size makes a small
bevel's surface uneven and its ends inaccurate (a 0.24 × 0.12 chamfer of
a rim rounded 0.12, past a 0.29 notch whose back is chamfered too, builds
one solid with it). Where the guide meets the next blend, its end is bent
to that blend's direction over the chamfer's smallest distance from the
end: squeezed into a few hundredths of a millimetre, sharper than the
chamfer is wide, the bend would make the chamfer's contact run backwards
there (a plate 1 mm thick whose outline's rim is a tangent chain of arcs
and spline pieces, chamfered 0.263 mm at 45 degrees along that chain on
both faces, builds). OCCT port patch 4140; tests `geometry.port.4140` and
the plate's chamfer in a design of the
import's corpus (`f3d.corpus_designs`).

#### A bevel wider than a rounded corner on its chain

`add_feature` and `edit_feature` of a chamfer (edge sets) whose chain
runs round a rounded corner smaller than the bevel reaches are refused.
On a flat face beside a chained edge between faces meeting convexly, the
bevel's line round a convex arc of radius r (its centre on the face's
side) lies on an arc of radius r − d, d the bevel's reach along that face;
past d = r it crosses itself, and the kernel's bevel would fold over there
into spikes and thin faces. The chain is the selection with its tangent
chain where `tangent_chain` is on, the selected edges alone where it is
off (their run-on is carried on straight or runs out, never round the arc
at the bevel's width). The reach on a face is `distance` for
`equal_distance`; for `two_distances` `distance1` on the face it is
measured on (the reference face, carried along the chain as the kernel
takes it) and `distance2` on the other; for `distance_angle` `distance`
and `distance · tan(angle)`. The error, before anything is built:

`chamfer failed; the chamfer is wider than the rounded corner its edges
run round and would cross itself there; at most 2 mm fits` (with
`as Distance` or `as Distance 2`, or `as Distance at this angle`, for the
other types), the value the largest of that set's value that fits, rounded
down to a thousandth of a millimetre and given in the design's length
unit (`at most 0.07874 in fits`); a distance equal to the radius fits. The
places: the edge and the rounded corner's face (the edge's other face);
the detail names them, the flat face, the reach and the radius.

Not refused so: chamfers whose distances fit every arc on their chain,
vertex chamfers, the sheet-metal corner chamfers, chamfers of concave
edges (mitred at such a corner), non-planar faces
beside the chain, and fillets: a fillet's rolling ball walks round a
corner rounded more tightly than its radius (port patch 0250).

Code: `detail::crossing_bend` and `detail::inward_bend_radius` in
`geometry/src/dressup_crossing.cpp`; `refuse_crossing_bevel` and
`measured_along` in `geometry/src/dressup.cpp` (called first by the
outermost `chamfer()`); `fits_in_unit` in
`core/model/src/features/chamfer.rs`.
Tests: `geometry.chamfer_wider_than_rounded_corner`,
`cli.chamfer_crossing_reported` (the reported design, under
`MITCAD_MITCAD_REPORTED`) and
`the_distance_that_fits_is_named_in_the_designs_unit` in
`core/model/src/features/chamfer.rs`.
