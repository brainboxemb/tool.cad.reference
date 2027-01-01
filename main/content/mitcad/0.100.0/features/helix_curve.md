{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "helix_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/helix_curve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/helix_curve.json)

Feature definitions \> helix\_curve

## Native reference text

### helix_curve

`helix_curve` makes a helical 3D curve about an axis, a helical path for a
later Sweep or Pipe:

```json
{"type": "helix_curve", "axis": {"body": "F1.b0", "face": "F1:side0"},
 "pitch": 5, "revolutions": 4}
```

- `axis`: an origin or construction axis, a straight or circular edge, a
  sketch line (a circle's or an arc's axis), a cylindrical or conical face
  (its axis) or a fixed axis (`{"origin": [x, y, z], "direction": [x, y,
  z]}`). On a cylindrical or conical face the curve starts where the face
  starts along the way it rises (its boundary's lowest point that way);
  about another axis it starts at the axis' origin (a construction axis's
  origin, an edge's start).
- `radius` (optional): the distance from the axis where it starts. Left
  out, the picked face's: a cylinder's radius, so that the curve lies on
  the face; a cone's radius where the curve starts, and the curve then
  widens or narrows with the cone (its growth per turn the pitch times the
  tangent of the cone's half angle), lying on it too. Without a face it is
  needed.
- `pitch`, `revolutions`: the rise per turn and the turns (need not be
  whole); both greater than zero. A height goes in as their ratio, as
  Helix's does (`app/COMMANDS.md`, "Helix").
- `left_handed`, `flip` (optional): turning left-handed about the way it
  rises; rising against the axis direction.
- `start_angle` (optional, an angle): where it starts round the axis,
  right-handed about the way it rises, from the model X axis seen along the
  axis (Y where the axis lies along X).
- `growth` (optional, a length): how far it moves out per turn (negative:
  in), a conical helix; it replaces a cone's own growth. A curve that would
  reach the axis before its last turn is refused (`the helix curve narrows
  to its axis before its last turn`).
- `start_setback`, `end_setback` (optional): how far the curve is cut back
  from each of its original ends, as a [coil's](sweeps-surfaces.md#coil):
  `{"angle": a}`, `{"arc_length": l}`, `{"fraction": f}` or
  `{"axial_distance": d}`. The part between stays where it is.
- Refused: a face neither cylindrical nor conical without a `radius`, an
  axis without a face and without a `radius`; setbacks that leave nothing.

A helix that keeps its radius is exact (one `Curve3::Helix` piece,
`F5:curve1`); a growing one comes from the geometry kernel
(`Kernel::helix_curve`, `geometry/src/intersection_curve.cpp`: a line on
the cone its turns lie on, made 3D within 1e-7 mm), its pieces
`F5:curve1`, `F5:curve2`, ... in order. It is a [curve
feature](#curve-features); a rib or a web refuses it, as it lies in no one
plane. A helix of surfaces is the Helix feature's (`helix` with `surface`:
[Surface helices](sweeps-surfaces.md#surface-helices)).

Tests: `core/model/src/features/helix_curve.rs`,
`core/model-tests/features-curves/src/curve_tools_tests.rs` (the mock kernel:
a helix curve on a 20 mm cylindrical face, pitch 5 and 4 turns, on the face
within 1e-6 mm and driving a Pipe, left-handed; following a cone; a helix of a
line a surface body; its heights, growth and flat ends reaching the kernel and
kept; an intersection curve of that surface and a body one helix, a face taken
by its name, saved and read back, and the refusals),
`geometry/tests/test_curve_tools.cpp` (`geometry.curve_tools`: a growing helix
on its cone, a line's helix the helicoid of its area, the helicoid and a
cylinder meeting in one helix on the cylinder, a missing face refused; a
growing helicoid's outer edge on its cone within 1e-6 mm, a helicoid with flat
ends planar at both ends), `tools/cli/tests/curve_tools.json`
(`cli.curve_tools`: pipes along a helix curve, along the intersection of the
helicoid and a cylinder and along a growing helix, by their volumes; the
helicoid's area), the UI test `tools/ui-curve-tools-test.sh`.
