{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.weight_range — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.weight_range.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.weight_range.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.weight_range",
  "label": "Read T-spline Weight Range",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; points: [[x,y,z]] world points, each picking the control point nearest it (not one an attached side locks). Returns {min, max}: the factors surface.tspline.weight's `by` may scale those points' weights by, every weight staying within 1/8 to 8 and the cage well formed (exact to rounding).",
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
