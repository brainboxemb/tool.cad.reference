{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "extend_surface",
  "type": "reference",
  "url": "/mitcad/0.86.0/features/extend_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.86.0/features/extend_surface.json)

Surface modelling \> extend\_surface

## Native reference text

### extend_surface

```json
{"type": "extend_surface", "body": "F3.b0", "openings": [{"faces": ["F3:side(c1)"]}],
 "distance": 2, "mode": "natural"}
```

The surface body's faces extended `distance` (more than 0, along the
surface; a negative one sets the boundary back and `to` replaces the
distance with an object, both in `commands.md`, "Extend: a setback and
To Object") past free edges (`edges` by name, or `openings`): `natural`
continues the surface (an analytic surface its parameter range, a
B-spline its polynomials), `tangent` leaves the edge tangent to it (G1),
`curvature` also with its curvature (G2; both by OCCT's
`GeomLib::ExtendSurfByLength`). The body keeps its id and its faces their
names: each extended face stays one face; the faces are sewn again where
they meet. A face is extended where it is bounded by its surface's
parameter range only (four sides, no holes), and each edge must run along
a side of that range (`unsupported: …` otherwise, except Natural past
trimmed boundaries, below); a solid is refused.
Extending a whole periodic surface onto itself fails. A planar face
trimmed inside its plane (any outline, e.g. a wall cut at a slant,
mitcad#1955) is extended past straight edges of any direction instead:
the plane continued away from the face up to the line `distance` from
each edge and parallel to it, joined to the face as one face (every mode
alike); past a curved edge of such a face it takes the path past trimmed
boundaries (below). The extension's
sides continue the face's neighbouring edges (their tangents at the
shared vertices, as straight lines), so a face cut at a slant keeps its
outline; where the neighbour is picked too, the two end lines meet in a
mitre and the corner is filled (mitcad#2056, GitHub mitcad/Mitcad#462).
A side is square to its edge where the neighbour cannot be continued:
it turns back into the face (a reflex corner) or meets the end line at
less than 15 degrees, or the strip's two sides would cross before the end
line. Tests: `geometry/tests/test_surface_modelling.cpp`
(`test_a_trimmed_plane_is_extended_past_one_edge`: a trapezoid extended
past its bottom and its slanted edge, picked by a point each, the long
edges continued; `test_a_trimmed_plane_is_extended_round_a_corner`: two
adjacent edges of a rectangle, one larger rectangle;
`test_a_trimmed_plane_falls_back_to_square_sides`: a reflex corner and a
neighbour under the angle limit) and the ctest
`cli.extend_slanted_plane_reported` (the reported design under
`MITCAD_MITCAD_REPORTED`: its slanted edge extended by 26, four edges,
the long edges one straight edge each).

Past trimmed boundaries (mitcad#2525, GitHub mitcad/Mitcad#689: the
rounded corners of an offset shell's outer rim): with `natural`, a
curved face trimmed inside its surface's parameter range, or an edge
that does not run along a side of that range, is no longer refused. The
surface is continued as it runs (an analytic surface is itself, a
B-spline or Bezier its end spans' polynomials carried on exactly, an
offset surface the offset of its basis continued; a sphere stops at its
poles, `unsupported: extend past where the face's surface ends`), and
from each point of a picked edge a geodesic of the surface runs square
to the edge for `distance`: the new end edge goes through their ends.
The face keeps its other edges, so its trims elsewhere stay; the sides
of a run of picked edges continue the face's neighbouring edges along
the surface (square to the edge where the planar path's sides are
square), and picked edges of one face that meet at a corner meet in a
mitre (an inner corner, or one of less than 30 degrees, is
`unsupported`). A planar face trimmed inside its plane takes this path
past a curved edge, in every mode (the plane continues as itself).
`tangent` and `curvature` keep the refusal for curved faces. Faces
extended along their sides as before and faces extended this way are
sewn together; where the far corners of two neighbouring faces'
extensions lie apart by up to 0.01 mm (two surfaces tangent along their
shared edge, each continued its own way), the sewing takes that gap.
Tests: `geometry/tests/test_surface_modelling.cpp`
(`test_a_rounded_rim_is_extended_past_its_curved_corners`: the top of a
rounded slab, its corners spheres on tilted axes trimmed inside their
parameter ranges, and the same offset outwards, extended by 3 around
the whole rim as one joined surface, at one curved corner alone with the
neighbouring rims in place, and along one straight side;
`test_a_plane_is_extended_past_a_curved_edge`: a half disc past its arc)
and the ctest `cli.extend_rounded_rim_reported` (the reported offset
shell under `MITCAD_MITCAD_REPORTED`, extended 5 mm past its rounded rim
whole, at one curved corner alone and along one straight side alone).
