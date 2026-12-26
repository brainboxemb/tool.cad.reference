{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.merge — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.merge.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.merge.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline_merge",
  "id": "surface.tspline.merge",
  "label": "Merge T-spline Squares",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; squares: [[s, t] | {chart, at: [s, t]}] parameter points, one inside each of two or more grid squares of one chart that together make a rectangle. The grid lines inside it go, with their points; no other point moves, so merging a split square's four quarters gives back the grid before the split. One square in a star point's rings is enough: it merges the cluster's last ring split back, and is refused, naming the star point, when it cannot. With a side attached, a merge of part of a line that runs on through the side's band, which the side's rule would put straight back, is refused with a tip rather than kept as a change that changes nothing.",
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
