{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.band — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.band.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.band.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.band",
  "label": "Set T-spline Continuity Band",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; side: s0|s1|t0|t1, a side attached to a body's edges at g1 or g2; chart?: its chart (default 0; any chart side of the side of the sheet, as for attach); band: a fraction of the first cell from 0.1 to 0.5 (a thin band: the side's change of tangent, and curvature, stays within it, and outside it the sheet keeps the cage's shape), or \"spread\" (the cage's own reach, about two cells at g1, three at g2), which a side takes unless a thin band is asked for. A thin band that has no room on the grid, because a star point stands too near the side, is refused and changes nothing: split the squares beside the edge or round the star point first, or use spread. Where a later edit takes the room away, the side is built spread, says so in the feature's note, and takes its thin band again once it fits. At g2 a thin side's first inner row is free: its tangent handle. The band's lines are derived on every rebuild, never saved in the cage; the net lists each side's band (bands) with its width in mm, its tightest radius and its inner edge. A thin band can bend tightly: its radius is measured, never refused.",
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
