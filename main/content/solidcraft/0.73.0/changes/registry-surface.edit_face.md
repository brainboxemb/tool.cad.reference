{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.edit_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.edit_face.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.edit_face.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.edit_face",
  "label": "Edit Face",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name from model.faces}; body?: name (narrows the pick to its faces); moves: [{at: [i, j] the point's u and v index in the face's net (inspect.control_net) | row: i every point of a u index | column: j every point of a v index | region: [[i, j], [i, j]] every point between two corners, by: [x,y,z] its displacement in the body's frame, each a number in mm or a length expression (kept, so the edit follows the design's parameters), falloff?: {radius: steps on the net (0…4096), shape?: smooth (default) | linear} the points around move too, less at each step, none that a lock holds}] (1…4096, a point in two of them takes both); locks?: {u_min?, u_max?, v_min?, v_max?: free (default) | g0 (the side's edge stays) | g1 (and the tangent across it) | g2 (and the curvature)}, u_min being net row 0; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Keeps the moves as an offset field over the face, added again whenever the design is evaluated, so the edit follows the face through upstream changes, and fails naming what changed where it cannot (the face gone, split, merged, reversed, trimmed, or its net changed under a moved side another face shares: net_changed). An analytic face (plane, cylinder, cone, sphere, torus) needs freeform: true (Convert to freeform, the user's choice; else refused not_spline) and is then edited on its exact NURBS form (model.control_net with edit: true reads its points), which the face keeps. A neighbour follows a moved edge where it can (a spline on the edge's row, a plane the edge stays in); else refused naming it. Refuses a face with no net (not_spline: a blend by its definition), a trimmed spline face (trimmed), a move outside the net or held by a lock. → the feature's result, plus body, face, face_name, degree {u,v}, count {u,v} and largest_move_mm",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
