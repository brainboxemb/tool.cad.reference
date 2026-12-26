{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.move_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.move_points.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.move_points.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.move_points",
  "label": "Move T-spline Points",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; points: [[x,y,z]] world points, each picking the control point nearest it; by?: [dx,dy,dz] mm, one move for every picked point; to?: [[x,y,z]] one world point per pick, where it goes (give `by` or `to`). The grid does not change.",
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
