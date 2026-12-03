{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.blend_curve3d — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-sketch.blend_curve3d.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/sketch.blend_curve3d.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "blend",
  "id": "sketch.blend_curve3d",
  "label": "3D Blend Curve",
  "panel": "",
  "params": "a, b: an end of each of two 3D curves of the sketch, as the curve's id and `.start` or `.end` (`w1.end`, `w2.start`): curves drawn in it (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or model edges included with sketch.include_3d. Joins the two ends with one curve tangent (G1) to both where it meets them: it runs on from `a` and into `b`, each inner control point a third of the distance between the ends along that end's tangent. Kept as a 3D control point spline of four control points, joined to the ends with a Coincident each; it does not follow a later change of the curves' directions (needs 3D Sketch on). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
