{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.replace — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.replace.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.replace.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.replace",
  "label": "Replace Face with T-spline",
  "panel": "",
  "params": "face: [x,y,z] a world point on the face to replace, kept by its persistent name; body?: the body whose face it is (default: the body with a face at the point), in the model before the feature; order?: g0|g1|g2, how the new surface meets the faces beside every edge (default: as the old face did, g1 where it met its neighbour smoothly, g0 elsewhere; g0 for a linear cage); orders?: [{edge: [x,y,z], order}] edges of the face with their own continuity; spans?: 2 to 16 cage squares along each side of a region (default 4: more follow the old face more closely); degree?: 1|3 (default 3). The kernel lays a cage out on the face's loops (its outer loop and its holes), starts it smooth, fits it to the face, meets the neighbours at each edge's order and sews it back in the face's place, so a solid stays closed; the old face is gone and the new surface is a T-spline whose cage can be shaped. Refused, in the kernel's words with a way out: a face that wraps round its surface's seam (a whole cylinder side: split it first), a pole or a cone's tip, an open edge (use surface.tspline.fill), loops that touch, a corner the surface can't leave smoothly. Returns the feature, layout and seams as surface.tspline.fill, and fit {worst, mean, stations, left_out, text}: the distance from the new surface to the old face, measured at stations, in mm, and the worst in the design's unit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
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
