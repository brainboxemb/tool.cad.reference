{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "surface.loft.handles — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-surface.loft.handles.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.loft.handles.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_loft",
  "id": "surface.loft.handles",
  "label": "Surface Loft Handles",
  "panel": "",
  "params": "feature?: name (an existing surface loft) | params?: {…} (surface.loft's own parameters, as its window's preview has them): the loft's connector dots and end arrows → sections: [{outline: [{at: [x,y,z], curve, fraction, before?: {curve, fraction} (at a joint between two curves: the same point as the end of the curve before; curve and fraction are the start of the one after)}], lengths: [mm along the outline at each point], closed}]; connectors: [{stored: index | null (a vertex pair the loft finds by itself), points: [{at, curve, fraction}] (one a section), places: [each point's place along its outline, in its lengths]}]; ends: [{foot: {at, curve, fraction}, leaving, speed, tangent, normal, outward (null where the kernel gives none), angle, strength, angle_refused, strength_refused (null, or why that end takes none), direction (the strength arrow's unit direction at angle 0), side (the unit direction a positive angle turns it towards)}] (the first section's, then the last's); proposed: {stored: null, points, places} | null; at?: {section, curve, fraction} (a point of one section: the reply's proposed is a new connector through it, its point on every section where the loft's skin pairs that point); problems: [why connectors are missing]. Points and directions are where the viewport draws them (through the loft's component placement); a point's curve is a sketch curve id and fraction the fraction of that curve's own parameter, as a connector point stores it. Nothing is made or changed",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
