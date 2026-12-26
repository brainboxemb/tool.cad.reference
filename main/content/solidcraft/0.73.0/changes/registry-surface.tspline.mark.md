{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.mark — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.mark.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.mark.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.mark",
  "label": "Mark T-spline Fill Rim",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface made by surface.tspline.fill; at: [x,y,z] a world point on a rim edge, the mark there or where a new one goes (the edge's point nearest it); as: corner|straight|none. corner makes the place a corner of the layout, and where the rim runs on smoothly a turn of the grid (a split point there: four on a round hole give a symmetric O-grid with a star point per bend); straight makes a corner of the rim straight; none takes the mark at `at` away; to?: [x,y,z] a world point on a rim edge to move the mark at `at` to, as one edit, `as` (corner or straight) what it makes there (where `at` has no mark, a turn or corner the layout chose, a new mark goes at `to`). A mark changes the layout, so the fill is laid out again from its rim: its cage is the new start, and shaping it had is lost. Refused, in the kernel's words: a mark off the rim, two marks on one point (a move onto another mark too), a layout the marks make that the kernel does not take.",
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
