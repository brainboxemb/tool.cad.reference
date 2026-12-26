{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.weight — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.weight.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.weight.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.weight",
  "label": "Weight T-spline Points",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; points: [[x,y,z]] world points, each picking the control point nearest it (not one an attached side locks); by?: one factor for every picked point's weight, more than 0 (above 1 pulls the surface towards the points, below 1 loosens it); to?: [w] one new weight per pick (give `by` or `to`). Weights go from 1/8 to 8, the hidden frame points' included; surface.tspline.weight_range gives the factors that keep the cage well formed. Each point keeps its place; the hidden frame points beyond the edge take their share, so the sheet's edge follows its edge points. The grid does not change.",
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
