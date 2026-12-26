{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.continue — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.continue.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.continue.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.continue",
  "label": "Choose T-spline Continued Face",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; side: s0|s1|t0|t1, a side attached at g1 or g2; chart?: its chart (default 0; any chart side of the side of the sheet, as for attach); edge: [x,y,z] world point near an edge of its chain with two faces beside it (the edge whose widget in surface.tspline.net's flips is nearest); face: [x,y,z] a world point near the face that edge should continue (the nearer of its two), or null to clear the pin and let the edge continue the face chosen automatically.",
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
