{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "fillet",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/fillet.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/fillet.json)

Feature definitions \> fillet

## Native reference text

### fillet

```json
{"type": "fillet", "body": "F2.b0", "edges": ["E{F2:side(c1[c4,c2])|F2:side(c2[c1,c3])}"], "radius": 2}
```

The short form is one set of edges with a constant radius. The general
form lists edge sets:

```json
{"type": "fillet", "body": "F2.b0", "sets": [
  {"edges": ["E{…}"], "size": {"type": "constant", "radius": 5}, "tangent_chain": false},
  {"faces": ["F2:end(r{…})"], "size": {"type": "chord_length", "length": 3}},
  {"edges": ["E{…}"], "size": {"type": "variable", "start": 2, "end": 4, "start_vertex": "V{…}",
   "mid": [{"position": 0.25, "radius": 3}]}, "continuity": "tangent"},
  {"edges": ["E{…}"], "size": {"type": "constant", "radius": 2}, "continuity": "curvature",
   "tangency_weight": 1.5},
  {"edges": ["E{…}"], "size": {"type": "asymmetric", "distance1": 2, "distance2": 4, "flip": false},
   "reference_face": "F2:side(c1[c4,c2])"}],
 "rolling_ball_corners": true}
```

- A set rounds its `edges` and every edge of its `faces`; an edge may be
  in one set only. Any number of fillets per body.
- `all_edges` (default false, mitcad#793): the set rounds every edge of
  the body as it is when the fillet is computed (the FreeCAD import's
  "use all edges"), so that the edges an edit upstream adds are rounded
  too and those it takes away are no error. Such a set lists no `edges`
  or `faces`, has no `start_vertex` and is the fillet's only set:
  `{"type": "fillet", "body": "F2.b0", "sets": [{"all_edges": true,
  "size": {"type": "constant", "radius": 1}}]}`. Patterns that copy
  fillets onto their copies leave such a set out.
- `size`: `constant` (`radius`), `chord_length` (`length`, the width
  across the rounding; the faces must meet at a constant angle along the
  chain), `variable`, `asymmetric` or `spline`.
- `variable`: `start` at `start_vertex` (an end of the chain, or the
  kernel's start when left out) to `end` at the chain's other end,
  through the `mid` radii at their positions along the chain (0 to 1 from
  the start, increasing). The radius follows OCCT's smooth interpolation
  of all the radii, level at both ends, along the whole tangent chain
  (not confirmed to be the law of `.f3d` variable fillets). Mid radii
  around a closed chain are unsupported.
- `spline` (mitcad#464): `{"type": "spline", "knots": [0, 0, 0, 0, 1, 1,
  1, 1], "radii": [2, 6, 3, 4], "start_vertex": "V{…}"}`, the radius a
  clamped B-spline of the position along the chain (0 at `start_vertex`,
  an end of the chain or the kernel's start when left out, 1 at the other
  end; by arc length): `radii` its control radii (2 to 100, each greater
  than zero) and `knots` its full knot vector, as many as the radii and
  the degree and one more (degree 1 to 3), from 0 to 1, each end repeated
  degree + 1 times and an inner knot at most degree times. The radius
  keeps within its control radii, passes through the first and the last,
  and runs exactly as the spline does (the law goes to OCCT's fillet as
  it is, port patch 0920; `geometry/tests/test_dressup.cpp`,
  `test_fillet_spline_radius`). Slots `radii[k]`. Not around a closed
  chain and not with curvature continuity (unsupported); the kernel's
  chain, as for `variable`.
- `asymmetric`: `distance1` from the edge along the set's
  `reference_face` (or along the first face of each edge's name), and
  `distance2` along the other face; `flip` swaps the faces. The
  cross-section is a conic, the affine image of the circular arc, tangent
  to both faces (MitCad's own convention).
- `tangent_chain` (default true): the edges that continue an edge
  smoothly are rounded too: every edge that meets an edge of the set end
  to end in the same direction (within 0.01 rad) and lies between two
  faces at an angle, convex where the edge is convex and concave where it
  is concave (a rounding vanishes where a concave edge runs on into a
  convex one, mitcad#439), and so on from those (MitCad's own chain,
  mitcad#224; constant and chord length sets and chamfers; variable,
  asymmetric and G2 sets keep the kernel's chain), besides the edges the
  kernel follows itself where the faces at a vertex go on tangentially.
  The kernel stops where a third sharp edge meets the vertex (a ring
  that two chamfers split into two arcs); MitCad's chain does not. Where
  the kernel cannot build MitCad's chain, the set takes the kernel's
  chain alone, with a warning only where the result leaves edges of
  MitCad's chain sharp, a remark, not a warning (mitcad#1914: `The
  fillet's tangent chain stops where other sharp edges meet: 2 edges that
  continue it are left sharp.`, the edges its places; mitcad#1327): the
  panel points it out as information while it is open, and nothing marks
  the feature once it is accepted (the chamfer's `The chamfer's …` the
  same). The kernel chain of a fillet or a chamfer
  also stops where its edges turn (by 0.01 rad or more) although the faces
  go on tangentially across a shallow crease there (a wall drafted by a
  few degrees above a vertical one), unless the next edge is bevelled too
  (OCCT port patches 0180, mitcad#241, and 0531, mitcad#263): a rounding
  ends at that vertex, cut by the face beyond the crease, where the crease
  is concave (at a convex crease that end is not built and the fillet
  fails); a chamfer's analytic blend (a cone along an arc) runs on past
  the vertex, cut by the face beyond the crease, up to where its other
  contact reaches that face. Elsewhere the kernel follows its own chains,
  and edges the kernel chains beyond MitCad's chain stay bevelled.
- Without `tangent_chain`, only the selected edges are rounded or
  bevelled, also where the kernel's chain runs on into an edge no set
  selects (a straight edge into a rounded corner; mitcad#2037): the
  dressup is built over the kernel's whole chain and kept over the
  selected edges. Where a selected edge meets the next edge, the rounding
  or bevel runs out over that edge: in each section its profile (the
  bevel's line, the rounding's arc) lies closer to the edge by a depth
  that grows linearly with the length along it, from the full section at
  the vertex to nothing just before the edge's far vertex (2 % of its
  length). The edges beyond stay sharp. Where the next edge is shorter
  than the dressup is wide, or the run-out does not build, the dressup
  ends flat at the vertex, in the plane normal to the edge there. The run-out's face is
  `<feature>:runout(<edge>)` (the edge it runs over), the flat end's
  `<feature>:runout_end(<vertex>)`; the other faces keep the dressup's
  names. Constant and chord length fillets and every chamfer do this;
  variable, asymmetric, spline and curvature continuous (G2) fillets are
  refused there, in words ("… need Tangent Chain on where a selected edge
  continues smoothly into an edge not selected"), as is a set where
  neither the run-out nor the flat end builds.
- A rolling ball rounding of constant radius whose chain ends at a small
  notch in the rim it rounds (edges not rounded, each within the rounding's
  contact on the face the notch breaks and within the ball's diameter of
  the chain's end) carries on across the notch onto the next edge of the
  rim, when that edge lies on the same line or circle between faces of the
  same two surfaces, whether or not the set selects it or follows tangent
  chains (OCCT port patch 0260, mitcad#307): the rounding is one surface
  over both edges, cut by the notch's faces, as in the `.f3d` files'
  roundings. A wider notch ends the rounding.
- `continuity`: `tangent` (G1, default) or `curvature` (G2). A G2 set
  touches the faces where the G1 rounding of its radius would (the
  asymmetric one at its distances) and its quintic cross-section follows
  the faces' curvature there; `tangency_weight` (0.1 to 2, default 1)
  pulls it closer to the edge's corner (larger) or to the chord (smaller).
  MitCad's own shape; variable radius G2 sets are unsupported.
- Asymmetric and G2 sets are built from a chamfer at their contact
  distances whose bevels are replaced by blend surfaces (along circles
  between faces of revolution about their axis the cross-section turned
  about it, elsewhere Gordon surfaces through cross-sections and the
  chamfer's contact lines; the faces a chain ends on take the end
  cross-sections). Their chains must end on planar faces or close on
  themselves; a chain that meets another rounded edge at a vertex, or a
  non-planar end face, is unsupported. Rolling ball sets of the same
  fillet are built first.
- `rolling_ball_corners` (default true): false asks for setback corners
  where three or more rounded edges meet: the roundings stop 1.5 times
  the largest radius there from the vertex and an N-sided patch tangent
  to them and to the faces (OCCT's plate surface) closes the corner,
  named `corner(<vertex>)` (MitCad's own convention). An edge shorter
  than the setback is unsupported.
- Slots: `radius`, `chord_length`, `start_radius`, `end_radius`,
  `mid[k].radius`, `distance1`, `distance2`, `tangency_weight` (unitless),
  `radii[k]` for the first set, `sets[i].radius`, … for the others.
- New faces: `<fillet>:fillet(<edge>)` along every rounded edge (also the
  ones a tangent chain adds) and `<fillet>:corner(<vertex>)` where rounded
  edges meet.
- Rings: OCCT's roundings and bevels stop where they would run over the
  edge of a neighbouring face (the rim of a hole closer to a side than
  its radius). When OCCT fails and every selected edge is a whole circle
  between two faces of revolution about its axis with straight sections
  (planes square to the axis, cylinders, cones), the cross-section turned
  about the axis is cut from the body (convex edges) or joined to it
  (concave), running over what it meets; constant radius and chord
  length sets, and chamfers of every size (`geometry/src/ring_dressup.cpp`).
  How it was built is no warning (mitcad#1327; until then every ring
  warned "the fillet is built as a ring about its circle …"): the ring's
  result is checked, and a rounding that meets a face it runs onto (not
  one of its edge's two) at more than 30°, leaving an edge there, or a
  ring that cuts such a face down to a sliver (under a hundredth of the
  size across) warns, its places the made face, that face and the edge or
  the sliver ([Notices](#notices)). A rim's rounding that runs 0.65 mm onto
  the rounded face beside the flat face it rounds, smooth there, has no
  warning.
- Second tries of OCCT's own rounding, before any of the above (mitcad#107):
  when it fails at the size asked, it is built again on the body with the
  pieces of its edges merged (a whole circle in two arcs, a line in
  pieces between the same two faces; the new faces carry the names of
  every piece), then with tighter tolerances of OCCT's fillet (knife
  edges, where the faces' normals are opposite), then with the faces of
  one surface that meet along an edge at the selected edges' vertices
  joined as well (a rounding's end cut by one face, not by the two halves
  of a pillar's full-rounded end, mitcad#343). A result OCCT's checker
  rejects only where the input body already was invalid, on faces the
  rounding neither changed nor touches, is taken as it is (stored bodies
  of imported designs are at times invalid in places); other invalid
  results are healed as before, never those of a second try.
- Edges in groups that round apart (mitcad#2161): the kernel's contours
  (the edges' tangent chains) joined where they share a vertex, or a face
  on which they come within twice the rounding's reach of each other (its
  size or the farthest its contact lies from its edge); the copies of a
  pattern's rounding standing far apart on one floor face are groups of
  their own. Where there are several such groups and they do not build at
  their exact size together, each group is built on its own, one after
  another, with all the ways round a failure below (the narrow faces
  continued, the 0.1 % smaller retry, the cut-outs cleared); only where a
  group fails are all the edges built together with those ways, as
  before. Those ways on all the groups at once (a narrow face continued
  at one copy) took 90 s on a pattern's seven copies, where the copies
  one by one took 5 s; and the smaller retry no longer takes groups that
  build at their exact size 0.1 % smaller with the one that does not.
- Edge overflow (mitcad#121, OCCT's fillet as patched in the port): a
  rounding wider than a face next to its edge along the whole edge runs
  onto the face beyond that face's far edge, or, where it cannot touch
  that face, rolls on the far edge; the narrow face vanishes (also all
  round a closed edge). It runs over several narrow faces in a row (a
  strip and a sliver beyond it) and over narrow faces on both sides of
  the edge, as long as the ball touching the faces it reaches clears
  those it passes; otherwise it rolls on the last edge before a face it
  cannot touch. Two roundings of the edges of a face narrower than both
  (their contacts on it cross) are one rounding over that face, from the
  face beyond one edge to the face beyond the other. Where a rounding is
  wider only along part of the edge, OCCT's rounding rolls on the far
  edge where its contact reaches it, and near an end of the edge it is
  cut by the face beyond, as before. Chamfers overflow too (mitcad#1232,
  see [chamfer](#chamfer)).
- A rounding that takes a narrow face away where OCCT's fillet fails at
  the exact size or leaves the body open (mitcad#1819): where a face
  beside the edges is narrower than the rounding reaches along it (its
  contact, r tan(a / 2) from the edge), it is built by the chamfer's one
  path past narrow faces (see [chamfer](#chamfer), edge overflow): at its
  full size on the picked edges, measured from them, on the body with the
  narrow faces continued along their own surfaces past their far edges;
  the faces beyond grow out (or are cut back) along their own surfaces to
  meet the rounding's boundary, and the narrow face is gone, for convex
  and concave edges, planar and curved narrow faces. A strip narrower than
  0.1 % of the rounding left of the narrow face is taken away with it.
  A face exactly as wide as the rounding reaches (or up to 0.1 % wider),
  where OCCT's fillet fails at that size, takes this path too (GitHub
  #353): a rounding as large as the side face below its edge is high ends
  on the face's far edge and takes the face away at its size, with no
  information, rather than 0.1 % smaller with a sliver of the face left
  (`geometry.suite.dressup_takes_face`'s stepped block,
  `cli.fillet_exact_reported`). Where two chains along one narrow face
  end on one plane from opposite sides (the front's and the step's
  upright edges of a stepped block), the material past the face's far
  edge is looked for near each chain on its own ends' side of that plane.
  Where a chain ends on the far edge of the face it takes away (the face
  at its end being the face beyond: a rounding of every edge round a side
  face but its bottom and back edges, the front's upright edge ending on
  the bottom's edge), the space past that far edge is filled too, on the
  face's side of the ending edge's other face, so that the rounding runs
  on past the end there and is cut by the face beyond (GitHub #353's
  second design).
  A narrow face beside a concave edge whose far edges all go on
  tangentially into convex faces beyond (a step's riser running into a
  round face, GitHub #560, mitcad#2208) is not continued along its own
  surface: the ball takes it away and rolls on over the faces beyond,
  touching them and the edge's other face. It is built on the body with
  the narrow face replaced by the faces beyond continued along their own
  surfaces up to the other face, the rounding of that new edge at the full
  size named after the picked edge; it is taken where the whole input lies
  within it (the narrow face consumed all along). Before, the ball kept to
  the narrow face's surface continued, and the rounding hung beside the
  round face as a sheet. Where that build fails, the path above follows.
  A chain that ends against a plane that does not reach across the
  rounding there (a shelf standing out from a bore's wall, flush with the
  top, the rim's rounding ending against the shelf's end wall, which lies
  on the bore's side of the wall), where the kernel fails at every size,
  is ended on that plane as on a chamfer (see [chamfer](#chamfer), chain
  ends).
  Where the rounded corners at both ends of a selected straight edge meet
  in its middle (three selected edges of one constant radius square to
  each other at each end, the edge 2r long within 2e-4 r: a cube of 10
  rounded by 5 on all its edges, every face taken away; GitHub #353's
  third design), OCCT's fillet never returned and a cancel did not reach
  it; such a fillet is never given to the kernel (mitcad#1954). It is
  built exactly as the body's core swept by the ball where the body is a
  prism of planar faces (two parallel ends at least 2r apart, every other
  face a plane along the prism from end to end), every selected edge has
  one constant radius r, every outer edge between two faces that have a
  selected edge is selected, and the faces with no
  selected edge are sides on the body's outside: the core is the section
  with every rounded side moved inward by r (its corners mitred, as the
  kernel's roundings meet at an inner corner of a face), between the ends
  moved inward by r, and the result every point within r of it, cut by the
  sides left alone. A cube of 10 rounded by 5 is the ball of 5 (one face
  holding the names of all its roundings and corners), a block of
  10 x 10 x 20 the capsule, GitHub #403's stepped block rounded by 5 on
  its sides' and steps' edges a quarter ball at each end of a bent half
  cylinder, (625 pi - 500) / 3. Where an inner edge between two rounded
  sides is selected too (GitHub #403's fifth and #375's second design,
  mitcad#2068), the ball rolls between those sides' roundings: the core's
  inner corner is closed by a disc of 2r touching both core edges beside
  it or their far ends, and the inner edge's rounding is the ball swept
  along that arc (the stepped block so: (625 pi - 500) / 3 + 21.2368).
  Elsewhere (no such disc, curved faces, several radii) it is refused in
  words, with no
  0.1 % smaller retry: `the roundings of the corners at both ends of an
  edge meet, leaving none of the edge to round between them, and an inner
  corner's edge is rounded with them, which cannot be built there: a
  radius of 4.999 mm or less leaves some of the edge to round` (or `...,
  which is built exactly only on a block of flat faces whose outer edges
  between the faces it rounds are all rounded by one radius: ...`), the
  edge and the inner edges as its places; the radius said is the edge's
  length less corners_meet's margin, halved, in thousandths of a mm.
  This comes before the 0.1 % smaller retry. Where it cannot be built so
  (the faces beyond do not meet it, or grown out they would cover all of
  the rounding: it reaches past them too), the error says so in words
  after the kernel's own, never that the result is not a closed solid:
  `…; the fillet is wider than the face beside its edge and would take
  that face away, but cannot meet the face beyond it`, the edge, the
  narrow face and the faces beyond as its places, their names in the
  `detail` (`the fillet of edge E{…} is wider than face F…, which it would
  take away, and cannot meet face F… beyond it`). A result OCCT's fillet
  leaves open is a failure of its try in every case (the other tries
  follow); `geometry.dressup_consumes_face`. A narrow face that is a
  B-spline surface exactly a plane, cylinder, cone, sphere or torus (a
  body converted to B-splines) is continued as that surface. Where the
  kernel's own error already says what failed in words of its own (`no
  ball of the radius touches both faces`), the person reads the words
  above after its opening clause (`fillet failed; the fillet is wider …`)
  and the kernel's message moves to the `detail`; chamfers likewise.
- The end of a groove (mitcad#2154): an edge that is an arc of a tube's
  circle between a flat end cap across the tube and its floor (a
  cylinder whose axis runs through the circle's centre, or a torus with
  the circle's centre on its spine: a circle swept along a line or an
  arc), the body's material outside the tube, the end cap all inside the
  circle and cut across by planar faces beyond it, the circle's centre
  outside the body (a shallow groove; not a pocket floor's concave corner
  arc, whose floor reaches outside the circle, nor a blind hole's bottom,
  a whole disc: those stay the kernel's). A rounding of radius r
  wider than the end cap is high (a shallow groove) takes the end cap
  away by the rule above, built on the body with the end cap continued to
  the whole disc and the floor to the whole tube, so that the rounding
  closes round the circle (OCCT's fillet there, below the circle's radius
  Rc: a torus piece for a straight groove); what it adds is cut by the
  planar faces beyond the end cap and joined to the body (where OCCT's
  rounding of the edge itself fails: its corners at the edge's ends meet
  the same edge twice). At r = Rc (within 1e-6 mm) the ball does not move
  along the edge, which no rolling ball builds: the end is the sphere of
  radius Rc centred on the tube's axis (spine) Rc from the end cap's
  plane, the tube's piece up to its centre less the sphere, cut by the
  faces beyond; the sets' other edges are rounded on that body. Its faces
  are named `<feature>:fillet(<edge>)`. Above Rc it is refused before the
  kernel is asked, no 0.1 % smaller retry: `fillet failed; the fillet is
  wider than the groove it ends: no ball of that radius fits in the
  groove`, the edge as its place, the radii and the floor's name in the
  `detail`. `geometry.dressup_groove_end`.
- Narrow faces across the face, and chains that overlap (mitcad#1926): a
  face beside the edges counts as narrow (for the path past narrow faces
  and its failure in words, chamfers too) only where the dressup reaches
  its far edge across the face, the middle of the way from the edge to the
  far edge inside the face, not through the body or across a hole of the
  face (a plate's edge with a 2 mm wall's other side lies 2 from the wall's
  foot, across the wall: the plate is no narrow face for a rounding of 3
  at the foot); in the failure's words a far edge that meets the edge
  where the face ends in a point there counts as in the path, not one with
  the chain's next face. A fin's top edges rounded with 0.5 along its
  outer and inner sides, two chains running round the top, are built
  together by the kernel (OCCT port patch 1710: it judged them overlapping
  on the top by the wrong edges; `cli.f3d_edit_reported`). Two chains of a
  rounding that OCCT's fillet still finds overlapping on a face between
  them, sharing no vertex, are built one after the other, the later one's
  ball rolling on the first one's faces where they meet. The fin's foot
  rounded with 3, higher than the arms' flat outer sides, is the kernel's
  own: it runs the rounding on over those sides' planes and the fin's top
  cuts it and grows out to meet it (OCCT port patch 1700).
- Pieces left of a face the dressup takes away (mitcad#1821; chamfers
  too): a face of the result that is a new piece of one of the input's
  faces (its name the input face's with a piece's `#k`), between two or
  more faces the dressup made, smaller than the dressup's reach squared and
  wholly within that reach of the chain's edges (a triangle of the old end
  face left at each corner of a chain over rounded corners, between the
  neighbouring bevels) is removed: where the faces round it are planes,
  cylinders, cones, spheres or tori, they are extended to meet; elsewhere
  (beside a rounding's faces, mitcad#1858), or where that fails, the
  dressup's faces beside the piece are cut back a little past it and the
  piece with their near parts is replaced by one smooth patch, tangent to
  the dressup's faces round it and, for a fillet, to the faces it rounds
  (a face `<feature>:corner(<vertex>)`, named after the input's vertex
  where the dressed edges beside it meet, the nearest such; the other
  faces keep their names). Where neither gives one
  valid solid of nearly the same volume the result keeps the pieces with a
  warning, `the chamfer leaves 8 small pieces of a face it takes away,
  which could not be removed: check the result`, the pieces as its places;
  `geometry.dressup_blend_remnants`.
- Overlapping roundings of opposite kinds (mitcad#235): where the
  roundings of a convex and a concave edge overlap on the face between
  them (a step narrower than the two are wide) and OCCT's fillet fails
  on that, the convex roundings are built first and the concave ones on
  that result (found by their edges' names): the concave ball rolls on
  the convex rounding, an S-shaped section without the step's face, as
  the `.ipt` files keep such steps rounded.
- Groups of edges whose roundings cannot meet (mitcad#2165, GitHub
  mitcad/Mitcad#536): where neither the build of all the edges at once nor
  the path past narrow faces builds the fillet at its exact size, the
  selected edges are parted into groups: edges that share a vertex, or
  that run side by side (a point inside one with its foot inside the
  other) within twice the rounding's contact of each other, so that their
  roundings meet on the face between them or take it away together, are
  one group. These groups are finer than those of mitcad#2161 above,
  which join edges on a shared face within that reach anywhere: edges that
  come that near only end to end (the vertical edges of a step's upper
  and lower face on the end face they share) are apart. Two to six groups are built one after the other at the exact
  size (each as the fillet builds its edges alone, the path past narrow
  faces included), each on the result of the ones before, in the order the
  sets list their edges: as a feature for each group builds them. The
  result stands only where it is the body the build of all at once would
  be: the volume the body loses in all equals the sum of what each group
  alone takes from the body (within 1e-6 of the body's volume); else the
  0.1 % smaller retry follows as before. The vertical edges of a step's
  upper and lower face rounded with 5 as one feature, each pair taking its
  10 wide face away and the upper pair the end faces' upper parts too, the
  ledge between narrowing to a point at each end of the upper rounding:
  the pairs one after the other, no warning, as the same edges in two
  features (`geometry.fillet_stacked_step`).
- A face the roundings of two of its edges reach across (mitcad#1482):
  where the fillet fails and a planar face lies between two selected
  straight edges parallel to each other whose roundings' contacts on it
  (r tan(a / 2) from each edge, a the angle between the edge's faces'
  normals, r the set's largest radius; asymmetric sets left out) add up
  to more than the face's width there, the error names the face where
  they overlap most for its width, ahead of the geometry kernel's words,
  which follow in brackets after the error's first clause: `fillet failed;
  the roundings of the edges E{…} and E{…} reach 1.73 and 0.577 mm into
  face F… between them, which is only 1.51 mm wide there: the face would
  vanish under them (and 3 more faces like it) (the geometry kernel …)`,
  likewise after `the fillet would leave the body open: `. Its notice
  shows the edges and the face as places. A roof slab's eave 1.506 wide
  between an acute edge at its tip and the underside's obtuse one, all
  edges rounded with 1 (`geometry.fillet_roof_slab`). Likewise a planar,
  conical or cylindrical face between two selected straight edges that
  close in on each other without meeting, its width the straight distance
  across at the narrowest of nine points along them (mitcad#2038): the
  side of a rib 4 degrees wide about a bend's axis, rounded with 0.5 on
  both edges, is 0.91 mm wide at its foot on a bend of 15 mm
  (`cli.fcstd_bend_limit_reported`).
- A suspect result is a warning, never a refusal (mitcad#1253): where the
  geometry kernel builds a corner that folds back on itself or ends in a
  spike and its checker accepts it, the faces the fillet made
  (`<fillet>:…`) are looked at, at a bounded number of points each
  (geometry/src/dressup_check.hpp). Where every selected edge is convex
  (concave), a made face that reaches out of (into) the input body
  farther than 3 % of the largest size and its tolerances (those counted
  up to 5 % of the size; a corner patch beside three or more dressup
  faces, up to 25 %) gives the feature the warning `The corner of the
  fillet reaches 0.035 mm out of the body, where a fillet of convex edges
  only takes material away: it folds back on itself or ends in a spike
  there (and on 1 more face). Check the result.` (`The fillet` for a
  rounding's face), its places the face and the deepest point
  ([Notices](#notices)); mixed selections are not looked at. The same
  holds for chamfers (`The corner of the chamfer`, `The chamfer`). The
  allowance was 1 % before mitcad#1327: a three-fillet corner whose patch
  differs from the faces beside it by 0.057 mm on a radius of 3 (1.9 %),
  which no one can see, warned; the smallest folded corner of mitcad#1253
  was 4.7 %. Of concave edges also (mitcad#1260): a made face of an edge
  hanging out past the body's original extent (a point of it over neither
  of the edge's faces nor a face that continues one of them smoothly, the
  rounding of its far edge where a tangent chain runs on: no input face on
  a short ray to its foot on such a face's surface), `The chamfer hangs
  1.8 mm past the edge of the face beside it, where a chamfer of concave
  edges only fills the corner between its faces.`, its places the made
  face, the face beside it and the farthest point, and a face of the
  result on the surface of the input's face it is named after but facing
  the other way, `A face beside the chamfer is turned over on its surface
  (it faces into the body), where the chamfer hangs out past it.`;
  several findings are joined in one warning. Not past a convex edge of
  such a face where the rounding meets the rounding of another of the
  edges in a mitre (mitcad#1458, GitHub mitcad/Mitcad#177): three foot
  edges of a block on a plate rounded, two meeting the block's vertical
  corners, each end's rounding runs on past the corner to the mitre that
  continues the corner's edge down to the plate, filling the corner
  outside it; a point whose foot on the face lies no farther from such an
  edge (from a vertex of the rounded edge, its other face holding another
  rounded edge from that vertex) than from the face is not counted. That
  had warned `The fillet hangs 0.72 mm past the edge of the face beside
  it` of a sound result (`geometry.fillet_foot_mitre`). A fillet or chamfer of whole
  circles built as rings (where the kernel's own stops at a neighbouring
  face) gets no warning for that: only a rounding that meets a face it
  runs onto at more than 30° (`The fillet runs onto a face beside it and
  leaves an edge there, 53 degrees between the faces.`) or that cuts such
  a face down to a sliver warns, with its places.
  A dressup whose result is not a
  valid solid fails as before, its error naming where the fault lies:
  `fillet produced an invalid shape (wire:
  BRepCheck_SelfIntersectingWire); the fault lies in the corner of the
  fillet at V{…}` (the first made face the checker rejects, with how many
  more; nothing added where none is; the corner without the word
  "vertex", which the `.f3d` import reads as a failure more edges may
  mend). Its error notice says it without the name (`… the fault lies in
  the corner of the fillet at a vertex`), the vertex its place
  ([Notices](#notices)).
