{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.rebuild — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.rebuild.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.rebuild.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fair",
  "id": "surface.rebuild",
  "label": "Rebuild Surface",
  "panel": "",
  "params": "faces: [[x,y,z] a point on a face | {\"name\": face name from model.faces}] (1…4096, all on one body); body?: name (narrows the picks to its faces); degree: {u, v} (1…16 each); spans: {u, v} (at least 1 each, spans plus degree at most 4096 each way); tolerance: a length, a bare number in the design's unit (0 < t <= 100 mm; inspect.control_net_check's presets: print 0.2 mm, machine 0.05 mm); continuity?: keep (default: an edge that was tangent or curvature continuous stays so) | g0 (position only); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab). Refits each picked untrimmed B-spline face to the degree and spans asked for, keeping the body's faces and edges, and refuses where the kernel cannot certify the refit within the tolerance (code past_tolerance), a neighbour that is not rebuilt cannot keep the edge (held_edge), the face is trimmed or no spline (trimmed, not_spline). A face on a rational surface (a revolve, an imported NURBS) is refitted to a non-rational net. → the feature's result, plus body, tolerance_mm, faces [{face, face_name, before {degree {u,v}, count {u,v}}, after {…}, bound_mm, area_mm2_before, area_mm2_after}] and edges [{edge, kind: free|seam|inner|followed|held, moved_at_most_mm, angle_after_deg (largest normal angle after across its two uses, a closed face's seam included; null for a free edge)}]",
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
