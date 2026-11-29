{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "loft",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/loft.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/loft.json)

Feature definitions \> loft

## Native reference text

### loft

```json
{"type": "loft", "sections": [
   {"type": "profile", "sketch": "F1", "region": "r{…}"},
   {"type": "face", "body": "F4.b0", "face": "F4:end(r{c1})"},
   {"type": "point", "point": "F7"},
   {"type": "point", "point": {"sketch": "F3", "point": "p5"}}],
 "start_condition": {"type": "free"}, "end_condition": {"type": "point_sharp"},
 "centerline": {"sketch": "F9", "curves": ["c1"]}, "rails": [],
 "closed": false, "ruled": false, "surface": false, "operation": "new_body"}
```

- `sections`: two or more, in order: sketch regions without holes, faces
  of bodies (their outer boundary), and points (a point reference) only
  first or last. Sections of different numbers of edges are matched by
  the kernel. A face with holes lofts its outer boundary too: the loft is
  solid across its holes, and its `tangent` and `smooth` conditions follow
  the faces next to that boundary; the body keeps its face as it was
  (mitcad#1183). A sketch region with holes is refused (`unsupported: a
  loft section with holes`).
- `ruled`: straight between neighbouring sections; smooth otherwise (two
  sections are straight either way; three circles give the parabola
  through their radii). A smooth loft through three or more sections,
  without end conditions or rails, is a piecewise cubic Hermite surface
  (the form of the stored lofts, checked against the bodies of the
  reference models `diff_loft_closed_*`: 9503.318 mm3 open and 12880.53
  closed for four circles of 10 mm 30 mm from the axis at quarter
  turns): every point of a section follows the curve through its
  matching points of the sections, a cubic piece between two sections whose
  tangent at a section is the derivative of the parabola through its
  neighbours (by the chord lengths between the sections' centres), the
  curve continuous in its tangent but not its curvature; at an end the
  first piece is the parabola that arrives with the inner tangent. The
  sections' edges are matched corner for corner (each section turned and
  reversed to lie as near as possible to the one before it).
- Two sections, free, smooth or `ruled` (mitcad#2141, mitcad#2143; ruled
  ones too since mitcad#2191, as the `.solidcraft` import makes every
  loft): a face runs
  straight across each pair of matched edges. Where both sections run on
  smoothly through a pair of matched vertices (a circle cut where a slot's
  arcs meet its straight sides; a rounded rectangle), the two faces
  beside the line between them are tangent all along it: each face's
  edges are eased (followed faster or slower towards an end, the edges
  themselves unchanged) so that on both sides of the line the two
  sections advance alike, and the faces joined so are pieces of one
  B-spline surface (periodic when they run round the whole section),
  within 1e-7 mm of the edges. Without it the faces met at a crease that
  grows from nothing at the sections to some ten degrees between them,
  which a Shell or a Thicken of the loft could not offset; faces only
  tangent on surfaces of their own were offset into edges of an invalid
  range by the geometry kernel. Where a section has a
  corner the faces meet at an angle as before, and lofts with no such
  line (a square to a circle, a circle to a circle) are the kernel's
  ruled lofts as before. The eased faces still run straight between the
  two sections, so a ruled loft gets the same faces as a smooth one.
  Test: `geometry.loft_circle_slot`, `cli.loft_circle_slot_reported`.
- `closed`: from the last section back to the first, without caps and
  without point sections; three or more sections. A smooth closed loft is
  tangent where it closes: the same curves, periodic, which needs sections
  of as many edges, starting at corresponding points.
- `surface`: the loft as a surface, a sheet body of the side faces only (no
  caps; `isSolid` false in .f3d designs). A new body or a new component,
  never joined or cut; a sheet has no volume.
  Sections of sketch curves (`{"type": "curves", "sketch": "F1", "curves":
  ["c1", "c2"]}`, one chain each) loft a surface only ([Surface
  modelling](#surface-modelling), mitcad#455).
- `centerline`: a [path](#paths); keeps the sections at right angles to
  it on the way (the part of it between the first and the last section).
- `frame` (mitcad#543, only with a `centerline`): how the sections turn
  along it instead, as a sweep's [frame](#a-frenet-or-auxiliary-frame-mitcad539):
  `{"type": "frenet"}`, `{"type": "auxiliary", "curve": <path>,
  "curvilinear": false}` or `{"type": "constant_binormal", "binormal": [x,
  y, z]}`; the pipe shell through the sections then follows that frame,
  approximated within 1e-7 mm (the FreeCAD import's pipes through several
  sections in the Frenet, Auxiliary and Binormal modes).
- `orientation` (mitcad#547, only with a `centerline` and without a
  `frame`): `perpendicular` (default, left out) keeps the sections' angle
  to the centre line; `parallel` keeps their direction, as a sweep's
  parallel orientation: they only move along it (a pipe shell of a fixed
  frame, approximated within 1e-7 mm; the FreeCAD import's pipes through
  several sections in the Fixed mode).
- `tangent_edges` (mitcad#2162): what the loft does with a section's
  edges that meet tangentially (within the model's angular tolerance,
  1e-6 rad): `merge` joins each run of them into one smooth edge before
  the loft, so that the side between such runs is one face, `keep` (left
  out, also when saved) keeps every edge its own face, as a design saved
  before the choice built. A new loft from the panel or MCP takes `merge`
  (MCP fills it in where an `add_feature` of a loft leaves it out; an
  `edit_feature` keeps what its definition says). A joined edge is the
  run's edges by arc length, a polynomial curve within 1e-8 mm of them
  whose first derivative is the same on both sides of every former join:
  a two-section loft is straight between its sections, its cross tangent
  `(1 - v) C1' + v C2'`, so equal derivatives (not only one face) keep the
  side tangent-continuous (G1) across the former joins (a slot's line-arc
  joins). A section smooth all round becomes one closed edge; such
  sections start at corresponding points (each where the ray from its
  centre towards the neighbouring section's start meets it, the start of
  the first section with corners, else of the first section's first edge,
  fixed) and run the same way round, so that the face does not twist and
  is tangent-continuous across its seam too; when every section is one,
  they are lofted edge for edge as they are. Edges that meet at a corner
  keep their edges there (a rectangle to a circle: four side faces). It
  applies to every form of the loft: two sections, three or more (the
  Hermite surfaces), end conditions and rails (a `tangent` or `smooth`
  end follows the faces next to each of the joined edges), `closed`, a
  `centerline`, and a surface loft's sections of curves. Test:
  `geometry.loft_tangent_edges` (a circle R30 to a 160 x 40 slot 50 mm
  above it: one side face, its normals equal within 1e-6 rad across the
  slot's former joins and the seam, with two and three sections and with
  a tangent end; `keep`, four side faces), `cli.f3_loft_tangent_edges` (a
  fillet on the merged face's rim through the slot edited into a
  rectangle and back).
- `start_condition`, `end_condition`: how the loft leaves its first
  section and reaches its last one. `free` (default) and `point_sharp` (a
  point section's default) impose nothing. The others set the takeoff:
  the derivative of the surface across the section, from the section into
  the loft, its length given over the span to the next section (the
  derivative by the parameter from 0 at one section to 1 at the other;
  checked against the bodies stored in the reference models `loft_*`,
  kept outside the repository in `MITCAD_F3D_MODELS`):
  - `direction` (`angle`, `weight`; a sketch profile): at `angle` from
    the profile's normal (the side of the next section), -90° < angle <
    90°; `weight` times the distance between the sections' centres long.
    The angle is measured along the loft: a positive angle leaves the
    first section outward (tilted out of the profile) and arrives at the
    last one moving outward, so the takeoff into the loft from the last
    section tilts inward (the stored lofts with the condition at the end
    section arrive outward; with it at the start, 1.2 % and at the end
    1.6 % off their volumes, the takeoff fields of the stored surfaces
    carrying a fourfold ripple of their own that is not reproduced).
  - `tangent` (`weight`; a face of a body): each face next to the section
    continued across its edge (G1); `weight` times the mean distance
    between the section's vertices and the matching ones of the next
    section long. `smooth` also with that face's curvature across the
    edge (G2).
  - `point_tangent` (`weight`; a point): a rounded tip; the surface leaves
    the point at right angles to the line to the next section's centre,
    each point of that section by `weight` times its distance from the
    line (a circle to a point is a paraboloid).

  At a section's corners the neighbouring faces leave along the line
  where their takeoff planes meet. Weights are greater than 0 and at most
  10. Slots: `start_condition.angle`, `start_condition.weight`,
  `end_condition.weight`, …

  With two sections and a condition at one end only, the free end
  follows a rule too: every point reaches it with the derivative `2 c -
  (c·d) d` (`c` the chord from the conditioned point to the matching one,
  `d` the takeoff's direction), the end of the parabola that leaves along
  `d` by `c·d`, so a direction or tangent of weight 1 straight across is
  that parabola. Above weight `w` = 1 the part along `d` is `c·d - (w -
  1) max(0, c·d - r / w)`, `r` the mean distance between the sections'
  corresponding vertices (one value for the whole section). That is `r /
  2` at weight 2, and below 0 for large weights, the curves then rising
  beyond the far section and coming back to it. The stored bodies of the
  reference models of weights 1.5, 2 and 3 straight across
  (`loft_direction_w15`, `_w2`, `_w3`, `_squares_w2`) have exactly these
  curves; tilted takeoffs above weight 1 follow the same rule, not
  checked against stored bodies. The curves across are cubic; with
  `smooth` quintic, their second derivative at the section that of the
  cubic along `d` and the neighbouring face's curvature across, and at
  the far section the cubic's. With more sections the free end follows
  the interpolation.
- `rails`: [paths](#paths) the loft's surface passes through. Each must
  meet every section (within 1e-4 mm, or 1e-6 of the sections' size) and
  run through them in order; beyond them it is ignored. A rail splits the
  sections' edges where it meets them (pieces `#k` of their faces). Each
  face is bent towards the rails by their distance from the loft without
  them, in shares that fall from 1 at a rail to 0 at the neighbouring
  rails along the section, with no slope at the sections' vertices, so a
  closed section stays smooth along its rails. A single rail moves every
  section with it (circles through one bent rail give the cylinder
  shifted along it). With end conditions too, the rails decide where they
  run. The rails run through corresponding points of the sections
  whatever their edges (mitcad#1944: a circle to a circle cut by a chord,
  a circle to a rectangle with rails meeting its edges' middles): where
  the kernel's matching of the sections' edges keeps the rails at
  corresponding vertices, the loft keeps that matching; elsewhere every
  section runs the same way round the loft's axis from rail 1's point,
  and between each pair of neighbouring rails the sections' edges are cut
  by arc length until they have as many, each over the same share of the
  way from one rail to the next (one rail: all the way round).
- With end conditions or rails the loft is MitCad's own surface
  interpolation (the sections matched edge for edge, each face's rows of
  poles interpolated with the ends' derivatives); without them the
  kernel's through-sections. The importer accepts these lofts within
  0.5 % of the file's history, with a warning beyond 0.1 %: the stored
  bodies build round sections from polynomial approximations of their
  circles, and the stored loft surfaces between them are not round (lofts
  of circles with a direction condition are stored 0.3 to 1.2 % smaller
  than the same rule on true circles); with a rail and an end condition
  together the stored surface is fitted otherwise.
- Errors: a condition that does not fit its section (`direction` at a
  sketch profile, `tangent` and `smooth` at a face, point conditions at a
  point); end conditions of a closed loft; end conditions or rails of a
  ruled one; a centre line and rails; a rail that misses a section (`rail
  1 misses the first profile by 0.3 mm`, its nearest points on the rail
  and the section as the error's places and in its detail) or runs
  through them out of order; rails that meet a section in another order
  round it than the first. Unsupported (`unsupported: …`): end
  conditions with a centre line, rails with a point section.

Faces: `side(<key>)` from the edges of the first section that is not a
point, keyed by segment for a region and by edge name for a face
(`F7:side(E{…})`), `#k` pieces between sections of a ruled loft;
`start(<key>)` and `end(<key>)` at the first and last sections, keyed by
the region or the face name (`F7:start(F4:end(r{c1}))`). With
`tangent_edges` `merge` a joined run's face is `side(<key>)` of the run's
first edge (the key that edge's face has under `keep`; a section smooth
all round has no first edge, so its edge whose key sorts first, wherever
the sketch's loop starts: `side(c1[c4,c2])` for a slot of c1 to c4), so a
slot's side is one face named after one of its segments, and a reference
to it still finds a
face when the slot is edited into a rectangle (each segment its own face
then) and back; under `keep` the names are as they were.
