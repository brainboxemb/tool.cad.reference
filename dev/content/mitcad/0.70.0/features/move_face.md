{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "move_face",
  "type": "reference",
  "url": "/mitcad/0.70.0/features/move_face.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.70.0/features/move_face.json)

Move face

## Native reference text

## Move face

```json
{"type": "move_face", "body": "F2.b0", "faces": ["F2:side(c1)"],
 "transform": {"type": "translate_xyz", "x": -1.856, "y": 0, "z": -0.361}}
```

Moves faces of one body by a rigid motion (mitcad#343; the `.f3d`
import's moved faces). `transform` is a move's
([move, align, scale](#move-align-scale): `free`, `translate_xyz`,
`translate_along`, `rotate`, `point_to_point`, `point_to_position`); it
must be a rotation and a translation and must move something. Each face
keeps its surface, moved; the neighbouring faces stay on their surfaces
and extend or shorten up to the moved ones: an edge between a moved face
and one that stays becomes their surfaces' intersection next to where it
was, and the vertices follow. A rod's side moved square to its axis, its
ends planes square to it, moves the whole rod. Every face keeps its
names, and the body keeps its faces, edges and vertices: a motion that
would make a face vanish or split, or leave an edge's faces apart near
it, fails ("the neighbouring faces cannot follow the moved faces").
Its preview reports what a `rotate`, `point_to_point` or
`point_to_position` motion was worked out from as `motion`, as a move's
does ([preview](#preview), mitcad#854): a circular edge's axis in its
canonical direction, which the app's Rotate ring turns about.

Code: `core/model/src/features/move_face.rs`,
`geometry/src/move_faces.cpp` (`move_faces_rigidly`: OCCT's
`BRepTools_Modifier` with the moved surfaces, the new edges and the
vertices where they meet). Tests: `move_face_moves_faces_by_a_rigid_motion`
(`core/model/src/features/f2_tests.rs`, mock kernel), `geometry`
(`geometry/tests/test_move_faces.cpp`, OCCT).
