{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "extend_surface",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/extend_surface.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/extend_surface.json)

Surface modelling \> extend\_surface

## Native reference text

### extend_surface

```json
{"type": "extend_surface", "body": "F3.b0", "openings": [{"faces": ["F3:side(c1)"]}],
 "distance": 2, "mode": "natural"}
```

The surface body's faces extended `distance` (more than 0, along the
surface) past free edges (`edges` by name, or `openings`): `natural`
continues the surface (an analytic surface its parameter range, a
B-spline its polynomials), `tangent` leaves the edge tangent to it (G1),
`curvature` also with its curvature (G2; both by OCCT's
`GeomLib::ExtendSurfByLength`). The body keeps its id and its faces their
names: each extended face stays one face; the faces are sewn again where
they meet. A face is extended where it is bounded by its surface's
parameter range only (four sides, no holes), and each edge must run along
a side of that range (`unsupported: …` otherwise); a solid is refused.
Extending a whole periodic surface onto itself fails. A planar face
trimmed inside its plane (any outline, e.g. a wall cut at a slant,
mitcad#1955) is extended past straight edges of any direction instead:
the plane continued away from the face up to the line `distance` from
each edge and parallel to it, joined to the face as one face (every mode
alike); a curved edge of such a face is `unsupported`. The extension's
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
