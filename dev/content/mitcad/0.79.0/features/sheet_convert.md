{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sheet_convert",
  "type": "reference",
  "url": "/mitcad/0.79.0/features/sheet_convert.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.79.0/features/sheet_convert.json)

Contour Flange, Convert to Sheet Metal and Perforate \> Convert to Sheet Metal

## Native reference text

### Convert to Sheet Metal

```json
{"type":"sheet_convert","rules":"F1","body":"F5.b0","face":"F5:side(c1[c12,c4])",
 "bends":["E{F5:side(c1[c12,c4])|F5:side(c12[c10,c1])}"],"radius":3}
```

The body becomes a sheet of the rules, keeping its uid. `face` (planar) is
the first panel's front, the material behind it. Without `bends` the body
must be a plate of the rules' thickness behind the face: the sheet built
from the face must have the body's volume and centre of mass. With `bends`
(edges between two planar faces), the faces reached from `face` across them
are panels with the rules' thickness behind them, each bend edge the
virtual sharp of a bend of `radius` (default: the rules'). Panel `k` is the
k-th face reached (slot 0 the picked face), bend `k` the bend that reached
panel `k+1`.

Every other edge between two panels is a rip (mitcad#1949; a tray from a
solid: the base picked, its four edges the bends, the four corners ripped).
`rips` may name such edges too; each must lie between two panels and not
be a bend. At a rip the panels are cut apart as the walls of a flange on
several edges are at a corner ([A flange on several
edges](#a-flange-on-several-edges-mitcad1872)): `miter` (`bisect`, the default,
`earlier_runs_past` or `later_runs_past`, earlier and later in the order
the faces are reached) and `corner_gap` (default: the rules' thickness)
say how. A panel is cut normal to its surfaces where the cutting plane
meets the surface that reaches further. The bends at a rip's ends end
square where all their material clears that plane, the panel before them
cut back to the tangent line beside them (a corner relief). A bend runs
only as far as both its faces reach its tangent lines: a wall whose ends
are not square to its bend (a vertical side wall on an inclined base)
converts, running past the bend at one end and ending short of the edge's
end at the other.

```json
{"type":"sheet_convert","rules":"F1","body":"F2.b0","face":"F2:bottom",
 "bends":["E{F2:bottom|F2:side0}","E{F2:bottom|F2:side1}",
          "E{F2:bottom|F2:side2}","E{F2:bottom|F2:side3}"],
 "corner_gap":1,"miter":"bisect"}
```

Refused: a face across a bend that is not planar, a bend edge that is not
straight, does not join the picked face through the others or closes a
loop (leave it out of the bends to rip it open), a picked rip that is no
edge between two panels or is a bend, a rip whose cut takes a face away
whole, faces at a bend that leave no room for it along the edge.

#### Cylindrical and conical faces

```json
{"type":"sheet_convert","rules":"F1","body":"F3.b0","face":"F3:side(c2[c1,c3])","corner_gap":2}
```

A `face` on a cylinder or a cone (no `bends`, no `rips`; stored so, or as a
spline or another surface within 1e-6 mm of it), with every other face of
the body on the same surface (a cylinder split into pieces), becomes the
one panel (slot 0) of a sheet whose chart is the faces developed at the
neutral surface of the rules' K-factor (K = 0.5 for kerf-bend rules;
measured allowances are refused, as they do not apply to rolled
material): a cylinder unrolled (`u` the angle times the neutral radius, `v`
along the axis), a cone unrolled into a fan about its apex
(`SheetEmbedding::Cone`, lengths and angles of the neutral cone kept). Its
outline and holes are the faces' edges developed and the pieces united:
generators and circles round the axis from their exact ends (lines, a
cone's circles arcs about the apex), other edges as B-splines within 1e-8
mm of their exact development. A closed face (once round, or pieces that
meet again round the axis) is opened at its seam: a strip
`corner_gap` wide (default: the thickness; above 0) along the seam's
generator is left out, half each side. The body must be a plate behind the
face: the sheet of the whole face has the body's volume and centre of
mass, or every other face of the body lies on the surface the thickness
behind the face or is a wall meeting it and the face; in the second case
the walls (a hole drilled along one direction) are cut normal to the
material, as in the flat pattern, and the feature warns by how much the
sheet differs from the body. The Flat Pattern is the chart laid in the plane
touching the face at its first boundary point. Faces of another surface
are refused naming them: one that bends two ways (a sphere, a torus, most
spline faces, the Gaussian curvature reported) cannot be laid flat without
stretching; a spline face that does not is no surface the sheet develops
yet. A curved face across a bend is refused too; ordinary features on a
curved sheet lose its sheet meaning (make holes before converting). Tests:
the CLI fixtures `sheet_convert_curved` and `sheet_convert_curved_reported`
(a reported rectangle-to-round transition: its loft's sides refused, its
neck shelled, split off and converted).

#### Approximate development by triangulation

```json
{"type":"sheet_convert","rules":"F1","body":"F5.b0","face":"F5:side(c1[c4,c2])",
 "development":"triangulated","triangles":96,
 "faces":["F5:side(c3[c2,c4])","F5:side(c2[c1,c3])","F5:side(c4[c3,c1])"]}
```

`development` is `exact` (default) or `triangulated`: faces that do not lie
flat exactly (a square-to-round or rectangle-to-round transition's warped
faces, a loft's faces between two sections) laid flat approximately, as
duct work lays them out. `face` and the further `faces` (each joined to
the next along a whole edge across the strip they form, in any order; a
face that does not continue it is refused naming it) are cut by straight
lines from one edge of the strip to the other (the faces' shared edges, a
loft's lines between its sections) into thin quadrilaterals, each split
along its shorter diagonal, and the `triangles` (a whole number from 2 to
4000, default 64, shared by the faces' lengths) are laid flat one by one,
keeping their sides' lengths at the neutral surface (the rules' K-factor
from the faces' inner side). A strip that closes on itself is opened at the
first face's first edge across it, `corner_gap` (default the thickness,
above 0) wide. Holes and faces cut out of their surfaces are laid out with
the strip (mitcad#2558, below), and the body must be a plate of the thickness behind the
faces (its volume within 3 % of theirs): "pick every face of its front".
Without `triangulated`, `faces` is refused; with it, bends and rips are.
One flat, cylindrical or conical face asked to be triangulated is developed
exactly as above, with the information "the face is flat, cylindrical or
conical and lies flat exactly: it is developed exactly, and the
approximate development is not needed".

The feature informs how approximate the pattern is, for example "laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm". The Flat Pattern
(`flat_pattern`) gives it as `approximation`: `method` (`triangulation`),
`triangles`, `edges` (the largest difference, mm, of a length along the
pattern's edges from the faces'), `across` (of a length across it: the
faces' lines between the edges, the straight lines between them, the
diagonals not laid), `seam` (opened at a seam) and `folds` (`start`, `end`
in flat coordinates and `angle` in degrees, positive folded towards the
side seen: where two triangles meet at 0.01° or more); `sheet_bodies`
gives it without the folds. `export_flat_pattern_dxf` with `"folds": true`
writes the fold lines on `BEND_UP` and `BEND_DOWN`. The folded body stays
as it was; sheet features refuse the sheet ("the sheet is laid flat
approximately, by triangulation"), `flat_point` has no place on the body
for it, and ordinary features take its sheet meaning away. The kernel
samples each face over its parameters (`Kernel::sheet_face_grid`). Tests:
`sheet/folded/triangulated_tests.rs`, `geometry.sheet_face_grid`, the CLI
fixture `sheet_convert_triangulated`, the UI test
`sheet-convert-triangulated`.

#### Holes, faces cut out of their surfaces and fans in the triangulation

The same feature with faces that have holes, faces cut out of a larger
surface (their outer boundary off their surface's parameter lines), and
strips whose two edges meet where they start or end (a fan). Each point of
a face's boundary, sampled with the face (`Kernel::sheet_face_grid` with
`edge_steps`), is laid out with the triangle of its strip it lies in,
keeping its place on the triangle's plane. A hole becomes a hole of the
pattern; the edges of a face cut out of its surface make the pattern's
outline with the other faces' edges, joined end to end (refused when they
do not join: such a face must keep the whole edges it shares with the
faces beside it). Every such edge is measured as the strip's edges are,
and counts in `edges`. Fold lines are kept only where there is material.
A strip whose edges meet where it starts lays its first quadrilateral as
one triangle (the pattern's y axis then runs to the next straight line's
far end); edges meeting between the strip's ends were refused until
mitcad#2574 (below). The Flat Pattern's `approximation` gives
`holes`, the number of holes laid out.

Where two faces meet at an angle, their points at the neutral surface
behind the edge they share lie apart; the strip runs through their mean,
the difference shared out evenly along each face. Moving only the shared
line there put the difference into the face's last strip, narrower with
more triangles, so a larger `triangles` could give a larger `edges`; now
the pattern near such an edge does not depend on the count, and `edges`
falls with more triangles. `across` does not (mitcad#2585): on faces that
are not developable a pattern keeping the rails and the rungs stretches
the lines between the rails, and fewer, wider triangles hide part of that
stretch, so `across` climbs with the count towards the faces' own stretch
and settles there (the offset transition 1 mm behind its faces: 1.129 mm
at 24 triangles, 1.346 at 48, 1.384 at 128). Tests: `sheet/folded/triangulated_tests.rs`
(a hole and a face cut out of a cylinder, two fans, the transition's
deviation stepped from 24 to 128 triangles), the CLI fixture
`sheet_convert_triangulated` (a transition with a round hole through two
faces; since mitcad#2600 also a fan thickened from a surface loft between
an arc and a line that start at one point, below).

#### Edges meeting midway, and planes with cones in the triangulation

The same feature on two more kinds of strip:

- **Edges that meet between the strip's ends.** Where the strip's two
  edges meet at a straight line across it that has shrunk to a point (two
  faces that meet at a point, such as a loft between two sections that
  touch there), the strip is split at that point into two fans: the one
  before ends at the point, the next starts from it, laid beside the first
  and turned about the point so that its corner there opens away from the
  first's. The pattern is one outline that passes through the point twice,
  touching itself there only. Both fans are measured as any strip is, and
  count in `edges` and `across`. Edges that run together over a stretch
  are refused ("the strip's edges meet along a stretch of it"). A meeting
  point inside one face is split there only where a line of the face's
  grid across the strip runs through it; elsewhere inside a face it is
  refused since mitcad#2600 (below).
- **Planar faces among curved ones.** A plane's parameter lines run along
  its own axes, not along its edges, so a planar face (the triangles of a
  square-to-round built of planes and cones, the trapezoids of a tapered
  duct) did not join the strip. A planar face (its sampled points within
  1e-6 mm of one plane) is now laid out between two edges of its outer
  wire: the straight edges it shares with the faces beside it (the same
  ends within 0.01 mm as a straight edge of a planar neighbour or a
  bounding line of another face's grid). With one such edge (the strip ends
  with the face) the strip leaves a triangle at its opposite corner and a
  face of more edges at the edge across from it. Its grid runs between
  those edges, its two other sides at equal steps of their length, its
  lines across straight; its holes are placed in that grid.

Tests: `sheet/folded/triangulated_tests.rs` (two fans meeting midway,
their edges against the faces' within the stated deviation; a
square-to-round of four planes and four cones, the planes as the kernel
gives them, laid flat in one strip; a strip of a face cut out of its
surface and an ordinary face, its outline joined), the CLI fixture
`sheet_convert_triangulated` (a duct tapered from a rectangle with one
rounded corner, its four planes and a cone in one strip; the two fans
meeting midway since mitcad#2600, below).

#### Fans in the CLI fixture, a square-to-round, and edges meeting inside a face

- **Fans thickened.** A surface loft between open sections that meet at a
  point (curves within 1e-7 mm there) moves their meeting ends onto one
  point and makes the loft's side there a degenerated edge (mitcad#2584,
  at the sections' ends). Since mitcad#2600 the same is done where the
  sections meet at an inner joint of each (two arcs through a point and
  two lines through the same point: the loft's two faces are fans that
  meet there): each face gets its own degenerated edge at the point, and
  the two faces share only that vertex. The kernel's offset takes one
  shell whose faces are joined through edges (it refused the two fans as
  "not a connected shell" at every thickness and join), so Thicken now
  thickens each part of a surface body whose faces are joined through
  edges on its own and joins the parts' solids (a fuse, the faces keeping
  their names; the two fans touch at the point and stay two solids, kept
  in one new body: Thicken's `new_body` makes one body of each surface
  body with all its solids, where the extrusion's operation made a body
  of each solid, which put the second fan in a body of its own). Both fans are back in the CLI
  fixture: the fan from one point and the two fans meeting midway,
  thickened 2 mm, -2 mm and 2 mm symmetric, converted by triangulation,
  `edges` under 0.5 mm.
- **Edges meeting at the neutral surface.** The pattern is laid K t
  behind the faces. Where the strip's edges meet on the faces, a straight
  line across there is now one point behind them too: behind the point
  where two fans meet, each fan's normals are its own and the two points
  behind it lay apart (0.9 mm at 1 mm behind), so the strip was not split
  there and `edges` came out above 1 mm. The faces' points behind them
  are moved to that one point by a shift shared out along each face, so
  the edges behind them stay smooth up to the point. The kernel's grid
  now gives a fan's tip the surface's normal also where its side
  collapses to the point only within a rounding: the derivative across it
  is noise there, and a normal from it (straight up at the fixture's fan)
  put the point behind the tip 1.92 mm off its edge, so `edges` came out
  at 0.76 mm and 1.07 mm.
- **Fans as pieces of the pattern.** A pattern whose strip is split
  where its edges meet is two fans touching at that point. Its material is
  a region of each fan (the outline's lobes, each through the point once,
  with the holes inside it), and its Flat Pattern builds a blank of each
  fan and shows them together: the kernel builds no one sheet of material
  that touches itself at a point (one loop through a point twice is no
  face's outline, and touching islands are refused as no manifold sheet),
  so the Flat Pattern failed there. `area` and `volume` are both fans'.
- **A square-to-round of triangles and cones.** The fixture now converts
  the front faces of a die formed Lofted Flange between half a square's
  outline and the half circle opposite it (a half triangle, a corner's
  cone, a triangle, a cone, a half triangle; open profiles, so no seam
  splits a face; the material outside, `flip`) by triangulation in one
  strip. Its Flat Pattern is `invalid`: the kernel does not sew the blank
  of the laid-flat outline into one closed solid ("the developed solid:
  sheet charts do not close into manifold shells"; open in mitcad#2883).
  Since mitcad#2883 a point where a rail is one point along a face is
  placed exactly there (it lay up to 2 µm beside itself).
  Ordinary modelling features cannot build that body: a surface loft of
  curve sections takes no point section (a triangle is a line against a
  point, a cone a point against an arc), and a ruled loft between the
  whole square and the circle joins each side to a quarter of the circle
  by a ruled band that is neither.
- **Edges meeting inside a face.** Where the strip's two edges meet at a
  point inside one face that no line across the strip of that face's grid
  runs through (between two of its lines, or on a line that is not one of
  the strip's straight lines across), the strip cannot be split there and
  the feature is refused, the face shown: "the face's edges meet at a point
  inside it that no line across the strip runs through: …; split the face
  at that point (…)". A line across shorter than 0.01 mm passes through
  the point; two lines across that point more than a right angle apart
  pass on either side of it.

Tests: `sheet/folded/triangulated_tests.rs`
(`rails_meeting_inside_a_face_between_its_rungs_are_found`: one face whose
edges cross between two lines across, on a line that is no rung, on a
rung, seen either way along; the fans meeting at their ends not), the CLI
fixture `sheet_convert_triangulated` (the fans and the square-to-round
above).

#### Mitred cuts and eccentric cones

```json
{"type":"sheet_convert","rules":"F1","body":"F22.b0","face":"F22:side(c1)"}
```

The same feature on the gore of a mitred elbow or on an eccentric
(oblique) cone. An edge of the face that is no generator and no circle
round the axis (an oblique cut) and whose face across it is a plane meeting
the generators is developed where that plane meets the neutral surface,
each point moved along its generator, and a generator ending at it ends
there too: a gore of a tube of neutral radius `r` cut at the angle `a`
keeps the known stretch-out, the cut `r tan(a) cos(s / r)` off a straight
line at the developed length `s` from the heel. Each gore converts as a
body of its own (an elbow modelled as one body is split into its gores, as
the next section says). A face stored as a spline or a
ruled surface whose straight lines meet at one apex over a circle (an
eccentric cone or frustum, such as a ruled loft between two circles in
parallel planes) becomes the panel of a sheet whose chart
(`SheetEmbedding::ObliqueCone`, `ObliqueConeEmbedding`) is the development
of its neutral surface by its generators: each generator keeps its length,
the developed angle between neighbouring generators is the angle between
them, and the curve the generators start from on the neutral surface (no
cone: the apex moved along the cone's normals) develops as it is. Its plate
check is the kernel's (the faces behind the front at the thickness along
the cone's normals, the rest walls meeting both). Closed, it is opened at
its seam as a cone is. A ruled surface whose lines do not meet at one
point keeps the refusal naming it. Tests: the CLI fixture
`sheet_convert_mitred` and `geometry.sheet_mitred_oblique`.

#### One-body elbows and cones of several faces

```json
{"type":"sheet_convert","rules":"F1","body":"F32.b0","face":"F32:side(c2[c1,c3])"}
```

The same feature on a gore of a mitred elbow modelled as one body (the
gores joined, or segments combined): when the picked cylinder or cone
meets another cylinder or cone at a mitre joint (an edge between the two
in one plane, their axes at an angle whose sine is at least 1e-3), the
faces reached from the picked face across joint after joint are the
gores' fronts, the body is split at every joint's plane, and each gore
converts as its own sheet as a gore body does (its cut ends developed
where their planes meet the neutral surface). The picked face's gore keeps
the body; every other gore becomes a body of the feature (`F48.b0`,
`F48.b1`, … in the order of their faces' names) in the body's component,
its panel slot the next number. Each has its own Flat Pattern, the joints
the seams between their blanks. A joint's plane that also crosses another
part of the body (an elbow turning through more than half a turn) is
refused in words: split the body into its segments first.

On an eccentric (oblique) cone the faces next to the picked face that lie
on the same cone (the same apex and generators, within 1e-5 mm), such as
the two faces of a loft between two circles each drawn as two arcs, are
part of its panel: they are developed together by their generators,
joined along their shared generators, and a closed set of them is opened
where they meet again. Tests: the CLI fixture `sheet_convert_mitred` (an
elbow of three gores joined into one body, a frustum of two faces, half
and whole) and `geometry.sheet_mitred_oblique` (the two faces' generator
and edge lengths at the neutral surface).
