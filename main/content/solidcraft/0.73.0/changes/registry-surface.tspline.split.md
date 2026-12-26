{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.split — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.split.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.split.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline_split",
  "id": "surface.tspline.split",
  "label": "Split T-spline Squares",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; squares: [[s, t] | {chart, at: [s, t]}] parameter points, each inside a grid square to split in four ([s, t] is in chart 0, a cage's only chart unless it has several; grid line k of a new grid has knot value k, so square (i, j) holds [i + 0.5, j + 0.5]). A cross goes in each square and nowhere else: the new points sit on the cage, halfway along the square's sides and at its middle, and no other point moves. The surface changes near the split, its outline included. cut?: both|lengthwise|crosswise (default both, in four): lengthwise and crosswise cut each square in two instead, by one line through its middle along or across the row the squares make (the way picked neighbours lie, beside it or across a join; for a square with none, along its longer pair of sides as the cage measures them), its 2 points halfway along the square's sides, so a row of squares beside an edge cut lengthwise gains one row of points parallel to it and no line across; squares that make a block (two wide or more, an L, the whole grid) are all cut the same way, lengthwise along the block's longer direction as the cage measures it and crosswise across it, so a whole tall grid cut crosswise doubles its rows; a block that turns round a star point is refused, naming a square. A square in a star point's rings (a net square with `star` set) splits every square within two rings of its cluster's star points instead (once per cluster with a cut), and the cage is closed to analysis-suitability after it; the reply's `round_star` names each such star point and `closed` the lines added.",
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
