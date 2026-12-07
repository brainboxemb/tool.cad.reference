{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "cylinder",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/cylinder.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/cylinder.json)

Feature definitions \> box, cylinder, cone, sphere, torus

## Native reference text

### box, cylinder, cone, sphere, torus

```json
{"type": "box", "plane": "xy", "corner": [0, 0],
 "length": 30, "width": 20, "height": 10, "symmetric": false, "operation": "new_body", "participants": []}
{"type": "cylinder", "plane": …, "center": [u, v], "diameter": 20, "height": 30, "symmetric": false, "operation": …}
{"type": "cone", "plane": …, "center": [u, v], "radius": 10, "top_radius": 4, "height": 30, "symmetric": false, "operation": …}
{"type": "sphere", "plane": …, "center": [u, v], "diameter": 30, "operation": …}
{"type": "torus", "plane": …, "center": [u, v], "diameter": 40, "section_diameter": 10,
 "position": "on_center" | "inside" | "outside", "operation": …}
```

Placed on the plane at plane coordinates (the frame a sketch on the plane
has), height or axis along the plane's normal (negative height: against
it). Each coordinate of `corner` and `center` is a number or, like the
sizes, a value (mitcad#689): an expression or a parameter, such as
`"corner": ["-L/2", "-W/2"]`, which becomes a dimension of the feature
(slots `corner.x`, `corner.y`, `center.x`, `center.y`) and moves the
primitive when the parameters it uses change. A plain number stays a
number, without a parameter, as documents and imports have always
written it, so stored documents load unchanged; the `feature` query
gives a value's parameter name. `operation` and `participants` as for
extrude. Faces:
`<feature>:bottom`, `top`, `side0`..`side3` for a box (side0 at the
corner's y, side1 at x + length, counter-clockwise) and `side0` for
curved faces.

**Cone** (mitcad#2239): a cone or a frustum, placed as a cylinder
(`plane` and `center`, or `at`). `radius` is the base's, on the plane;
`top_radius` the radius at the height, left out or 0 for a full cone
ending in an apex. A negative `height` goes against the plane's normal
with the base still on the plane (the cone turned over, not moved);
`symmetric` puts the base half the height below the plane (above it for
a negative height). Its faces keep their names when the values change, so
a fillet on the base edge `E{<feature>:bottom|<feature>:side0}` follows
a new radius: `bottom` the base disc (none when `radius` is 0), `top`
the top disc (a frustum only) and `side0` the conical face. Refused in
words: a negative radius, both radii 0, a zero height, and equal radii
(*that is a cylinder, use Cylinder*); a parameter changed into one of
them fails the feature with the same words. The kernel builds it with
`Kernel::primitive` (`PrimitiveShape::Cone`; OCCT's
`BRepPrimAPI_MakeCone`; `test_primitives_name_their_faces` of the geometry
suite, `geometry/tests/test_transform.cpp`). Tests: `core.model.features-construction` (`cone_tests`)
and `core.model` (`features::primitive`), both with the mock
kernel, `cli.primitive_cone` (OCCT: the volumes `pi r^2 h / 3` and `pi
h (R^2 + R r + r^2) / 3`, a fillet on the base edge through a radius
change, a cone cut from a box), the `.solidcraft` import's
`format-50-cone` test design and the UI test `primitive-cone`.
