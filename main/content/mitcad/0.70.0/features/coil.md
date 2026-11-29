{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "coil",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/coil.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/coil.json)

Feature definitions \> coil

## Native reference text

### coil

```json
{"type": "coil", "plane": "xy", "center": [0, 0], "diameter": 40,
 "helix": {"type": "revolutions_and_pitch", "revolutions": 3, "pitch": 10},
 "angle": 0, "clockwise": false, "section": "circular",
 "section_position": "on_center", "section_size": 4, "operation": "new_body"}
```

- `plane`: an origin plane, a construction plane or a planar face;
  `center` in its coordinates. The axis is the plane's normal; the coil
  starts on the plane on the side the plane's x axis points to and turns
  counter-clockwise about the normal (a right-handed helix) unless
  `clockwise` (`isClockwise` false in .f3d designs).
- `helix`: `revolutions_and_height`, `revolutions_and_pitch`,
  `height_and_pitch`, or `spiral` (`revolutions`, `pitch`: flat, growing
  `pitch` in radius per turn). Height and pitch are measured at the
  section's centre.
- `angle`: a cone, positive widening as it rises (not for a spiral).
- `section`: `circular`, `square`, `triangular_external` (a corner
  pointing out) or `triangular_internal`; `section_size` the diameter of
  the circle, the side of the square or the height of the triangle (its
  radial extent). `section_position`: `inside`, `on_center` (default) or
  `outside` the diameter: the section's radial extent touches the
  diameter from inside, is centred on it, or touches it from outside. The
  section lies in the plane through the axis and moves by a screw motion
  (the helix's; the volumes of the .f3d variant models, mitcad#25), so
  the volume is the section's area times the path of its centroid.

Coils whose turns would overlap, or whose section reaches the axis, fail.
Faces: `side<i>`, `start`, `end`.
