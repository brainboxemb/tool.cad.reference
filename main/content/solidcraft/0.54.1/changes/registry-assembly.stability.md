{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "assembly.stability — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-assembly.stability.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/assembly.stability.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "assembly.stability",
  "label": "Stability",
  "panel": "",
  "params": "contacts: [{occurrence: id|name, point: [x,y,z]} (a point of that occurrence's own frame, moving with it — a wheel's contact is its own [0, 0, −r]) or {point: [x,y,z]} (world, mm)], 2 to 16 of them; study?: id|name (a motion study: the margin at every sample of it, default the pose now); samples?: 3…1000 along the study (default the study's steps + 1); payload?: {mass_kg (> 0), occurrence?: id|name, point: [x,y,z]} (a mass that joins the answer, its point in that occurrence's own frame with `occurrence`, else world, mm) → mass_kg (payload included), com [x,y,z] (world mm), polygon [[x,y]…] (the contacts' convex hull, counter-clockwise, ground mm), margin_mm (the shortest distance from the centre of mass to an edge of the polygon, negative outside), stable (the centre of mass lies inside), tip? (the tilt from vertical about the nearest edge that tips it, degrees: omitted when already outside or the centre of mass is not above the contacts), samples (with a study: {step, com, margin_mm, stable} at every sample), warnings. Read-only: the design does not move",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
