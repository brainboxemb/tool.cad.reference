{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.spline.control_knots — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sketch.spline.control_knots.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.spline.control_knots.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "spline_cv",
  "id": "sketch.spline.control_knots",
  "label": "Control Point Spline with Knots",
  "panel": "CREATE",
  "params": "points: control points (2…500); degree: 1…9; knots: the clamped knot vector, points + degree + 1 non-decreasing numbers (the first and last degree + 1 equal to its ends, no interior knot more than degree times): the curve is exactly this B-spline, drawn and extruded as given; weights?: one positive number per point (none: all 1), with degree 2 only (a rational quadratic, exact as conics). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
