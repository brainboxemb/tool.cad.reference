{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.align — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.align.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.align.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Arrange", "in_menu": true, "label": "Align", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"bodies: [names]; from: [x,y,z] | \"origin\" | {snap: vertex|edge_mid|face_center|circle_center, at: [x,y,z]} | from_face: [x,y,z] | from_plane: XY|XZ|YZ|construction or offset plane name or id|{origin, normal}; to: (the same) | to_face: [x,y,z] | to_plane: (a plane as from_plane; the point or face goes onto it along its normal, and the plane may move later: the bodies follow); from_frame / to_frame: a frame found again whenever the design changes, so the bodies follow it, in place of that side's point, face or plane: a joint origin as joint.create takes one ({face|circle|edge|point: [x,y,z]}, a face's name, a named joint origin) or {sketch, point|curve} (a sketch point, or a circle's, arc's or ellipse's centre, z along the sketch's normal), on the bodies' own component; faces, planes and frames also turn to meet; flip?: bool; axes?: [x, y, z] (point-to-point only: which world axes the offset moves along; default all three, at least one true); angle?: expr (a turn about the target's direction after the move)"
```

**0.73.0**

```json
"bodies: [names]; from: [x,y,z] | \"origin\" | {snap: vertex|edge_mid|face_center|circle_center, at: [x,y,z]} | from_face: [x,y,z] | from_plane: XY|XZ|YZ|plane name or id|{origin, normal} | from_frame: a joint origin as joint.create takes one, or {sketch, point|curve}; to, to_face, to_plane, to_frame: the same (a plane or frame is found again when the design changes: the bodies follow it); a face or face_center faces along its normal, a circle_center along its axis out of its body, a plane or frame along its normal or z, a point, vertex or edge_mid no way; flip?: bool (two facing sides meet, or point the same way; one: flip turns the bodies half round about an axis square to its way; none: flip refused); match_axes?: [tx, ty, tz, rx, ry, rz] (six booleans to match both frames along selected local directions of the From frame); axes?: [x, y, z] (two points only: the world axes the move keeps); angle?: expr (a turn about the target's direction); coaxial?: bool (two round sides, circle_center snaps or frames: the bodies come onto the target's axis, turning the least way, and keep their place along it); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
