{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "surface.convert_to_nurbs — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-surface.convert_to_nurbs.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.convert_to_nurbs.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.convert_to_nurbs",
  "label": "Convert to NURBS",
  "panel": "",
  "params": "faces: [[x,y,z] a point on a face | {\"name\": face name from model.faces}] (1…4096, all on one body); body?: name (narrows the picks to its faces); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Puts each picked plane, cylinder, cone, sphere or torus face on its exact NURBS form (rational for the round ones): the body keeps its faces, edges and names and every point stays where it was, so model.control_net, inspect.control_net_check and the net edits read it. The net is the one model.control_net gives with edit: true and surface.edit_face moves with freeform: true, so an edit saved on it holds. A plane with a hole, with other than three or four edges, whose outline folds that net, with an edge the net doesn't follow at the edge's own pace within its tolerance (an arc cut from a longer arc), or with two edges that run on smoothly at a corner (a round end, a slot, a corner within half a degree of straight: the body check refuses that net) is instead put on the rectangle around it, trimmed; a round face that is only a part of its surface (the wall of a hole cut by a longer tool) stays trimmed too. The reply says so (trimmed: true): the net edits refuse such a face, and so does a surface.edit_face later in the timeline (code trimmed). solid.offset_face doesn't move a converted flat face yet, and solid.shell refuses one with three edges as a wall: do those before the conversion. A face already on a B-spline surface is left as it is (the feature's warning says how many); a blend or sweep face is refused (code definition), and so is a conversion whose body would fail the body check where it passed before (code check). A later feature that makes the body again (a thicken, a boolean, a net edit) can put a converted cylinder back on its cylinder: the shape stays exact, but its control net no longer reads (surface.edit_face takes it with freeform: true). → the feature's result, plus body and faces [{face, face_name, was (plane, cylinder, …), now (spline | rational_spline), already, exact (always true: no fit, no point moved), trimmed (true: the net edits refuse the face), degree {u,v}, spans {u,v}, area_mm2_before, area_mm2_after}]",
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
