{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "revolve",
  "type": "reference",
  "url": "/mitcad/0.77.0/features/revolve.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.77.0/features/revolve.json)

Feature definitions \> revolve

## Native reference text

### revolve

```json
{"type": "revolve",
 "profiles": [{"sketch": "F1", "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
 "axis": "y",
 "extent": {"type": "angle", "angle": 1.5708},
 "operation": "new_body"}
```

- `surface`, `curves`: a surface revolution, walls without caps ([Surface
  modelling](commands-2.md#surface-modelling), mitcad#455).
- `axis`: a line reference: a sketch line `{"sketch": uid, "curve":
  "c4"}` (from its start to its end; any line, also a construction or
  centre line), an origin axis, a construction axis `"F7"`, a straight
  edge `{"body": b, "edge": e}` or a fixed axis. `project_axis: true`
  projects it into the sketch plane (`isProjectAxis` in .f3d designs).
- `extent` (positive by the right hand rule about the axis direction):
  `{"type": "angle", "angle": a}` (one side; negative turns the other
  way), `{"type": "full"}`, `{"type": "symmetric", "angle": a}` (a to each
  side, as .f3d designs measure it), `{"type": "two_sides", "angle1": a1,
  "angle2": a2}` (a1 not negative; a negative a2, mitcad#955, ends side
  two past the profile: the turn runs from -a2 to a1, so a1 + a2 must be
  more than zero; not for a body face) or `{"type": "to_object", "object": <object>}` (the
  positive way to the first face of the object reached; with a body's
  `"through": true`, mitcad#539, through the body to its last face, where
  the turn leaves it for the last time: the pieces of the turn are taken
  in the order of their angles about the axis up to the last one inside
  the body; `geometry/tests/test_revolve.cpp`, `test_to_object`).
- `object_links` (mitcad#762): the body of another component that the
  `to_object` object is or is a face of, with where it is seen, `{"F2.b0":
  {"source": "O1", "target": "O2"}}`, as an extrusion's `object_links`: the
  body is read in its component and moved into the revolution's
  coordinates by the occurrences' placements at its point of the timeline.
  Without a link another component's body fails the revolution; a link for
  a body that is not the object's is refused.
- `operation`, `participants`: as for extrude.
- `profile_face` (optional, mitcad#539): `{"body": "F2.b0", "face":
  "F2:side(c1[c4,c2])"}`, a planar face of a body as the profile instead
  of `profiles`, as an extrusion's `profile_face`: its bounded area, holes
  kept, turned about the axis by `Kernel::revolve_face`
  (`geometry/src/face_revolve.cpp`). The face is found by its topological
  name on every recompute; the feature depends on its body and on the
  features the name refers to. Extents `angle`, `full`, `symmetric` and
  `two_sides` (as for profiles: a negative single angle turns the other
  way, a side of nothing leaves one side); no `profiles`, `surface`,
  `curves`, `project_axis` or `to_object` (refused: `a revolution of a
  body face …`). A face that is gone, not planar, a mesh body's, names
  several faces, crosses the axis or has the axis through it fails the
  feature; no other profile is taken instead. Faces: `side(<edge>)` from
  each edge of the face off the axis (by the edge's name in the body, an
  edge without one by its index among the face's edges), `start(<face>)`
  and `end(<face>)` keyed by the stored face reference, as for profiles
  below; a full turn has no caps.

The profile may touch the axis. Regions that touch are united into one
face before the turn (turned apart and fused, two parts of one surface
that their shared edge cut in two were merged back into a face built
wrong). A profile that straddles the axis line (an imported one: an edge
on the axis with a part beyond it) is parted at the line and each part
turns on its own side. An axis that passes through a profile is refused.
Faces are named as an extrusion's (a face across two regions carries both
their segments' names); a full turn has no caps.
