{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.blend_curve3d — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-sketch.blend_curve3d.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.blend_curve3d.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Sketch", "in_menu": true, "label": "3D Blend Curve", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"a, b: an end of each of two 3D curves of the sketch, as the curve's id and `.start` or `.end` (`w1.end`, `w2.start`): curves drawn in it (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or model edges included with sketch.include_3d. Joins the two ends with one curve tangent (G1) to both where it meets them: it runs on from `a` and into `b`, each inner control point a third of the distance between the ends along that end's tangent. Kept as a 3D control point spline of four control points, joined to the ends with a Coincident each; it does not follow a later change of the curves' directions (needs 3D Sketch on). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.73.0**

```json
"a, b: an end of each of two 3D curves of the sketch, as the curve's id and `.start` or `.end` (`w1.end`, `w2.start`): curves drawn in it (3D Line, 3D Arc, 3D Spline, 3D Control Point Spline) or model edges included with sketch.include_3d. Joins the two ends with one curve that runs on from `a` and into `b`. continuity: g1 (default), g2, g3 or g4: at g1 tangent to both, each inner control point a third of the distance between the ends along that end's tangent (a cubic); above it one Bézier of degree 5, 7 or 9 whose curvature (g2), curvature rate and torsion (g3) and next derivative (g4) along its length match each curve's at its end, an arc's 1/R towards its centre included. Kept as a 3D control point spline joined to the ends with a Coincident each. With continuity given (g1 too) it is made again from the curves whenever they move or turn, while its ends stay on theirs, and its inner control points are theirs to set; a constraint on an inner point or on the blend as a curve takes it over for good. Without continuity it keeps the shape it was made with (needs 3D Sketch on). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
