{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.value_at — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.value_at.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.value_at.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.value_at",
  "label": "Value at Point",
  "panel": "",
  "params": "body: name; at: [x,y,z] a world-space point on the body in mm (it may lie on the display mesh: it is moved to the nearest point of the exact faces; one farther off than 1 mm, or than 0.3 % of a large body's size, is refused); values: [draft, curvature, thickness, overhang] (at least one); pull?: X, Y, Z or [x,y,z] direction for draft (default +Z); thickness: method? (ray or ball), edge_margin? (length); overhang: direction? (build axis), angle?, angle_tolerance_deg? (0…90). Defaults from the active analysis or ray, 0, +Z, 45, 0 → face (model.faces index), at (the point on the exact face), normal (outward), draft_deg? (90° less the angle between normal and pull: positive where the face looks along the pull), curvature? {max_per_mm, min_per_mm (positive round the material), min_radius_mm (null: flat)}, thickness_mm?, overhang_deg? (positive downward), overhang? (past the limit and off the plate), on_build_plate?, exact, note? (why a value asked for is left out: the tip of a cone has no normal). Mesh bodies refused",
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
