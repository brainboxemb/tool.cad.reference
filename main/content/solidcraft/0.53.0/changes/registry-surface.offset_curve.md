{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.offset_curve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-surface.offset_curve.html"
}

**Added** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.offset_curve.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "surface_offset",
  "id": "surface.offset_curve",
  "label": "Offset Curve",
  "panel": "CREATE",
  "params": "face: [x,y,z] (a point on the face; from a sketch curve the offset goes toward the side of the curve that the point is on, and a point on the curve is refused), body? (the face's body; default: the body nearest the point); from: {edge: [x,y,z], body?} (the edge of the face nearest this edge point: the offset always goes into the face; body, if given, must be the face's body, default the face's body) | {sketch, curve} (a curve or 3D curve of another, earlier sketch lying on the face);distance: mm (> 0), measured along the face: each point that far along the straightest path on the face leaving the source square to it (a plane: the ordinary offset; a cylinder, cone or extrusion: the offset in the face unrolled); tolerance?: mm (default 0.01: how far the fitted cubic spline through the offset's points may be from the true offset, measured between them). Where the offset would leave the face it stops at the face's edge; an offset that leaves the face's surface, one that folds over itself (the distance past the source's radius of curvature on the face), a source not on the face and a pole on the way are refused. Needs an active sketch: a linked 3D curve that follows the face and the source; the reply gives the deviation and whether the face's edge cut it. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
