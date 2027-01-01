{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.project_to_surface — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-sketch.project_to_surface.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.project_to_surface.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"curves: [{sketch, curve}…] (curves of other sketches), face: [x,y,z] point on the target face, body?, direction?: sketch|curve (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in): projected onto the face, as linked 3D curves; a curve that misses the face is left out and listed in `skipped` (refused only when none lands). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.79.0**

```json
"curves: [{sketch, curve}…] (curves of other sketches, a sketch's curves or its 3D curves), face: [x,y,z] point on the target face, body?, direction?: sketch|curve|face_normal (default sketch: along the active sketch's normal; curve: along the normal of the sketch each curve is drawn in, refused for a 3D curve; face_normal: each point to its nearest point on the face's surface, square to it, onto a solid's or a surface's face): projected onto the face, as linked 3D curves; a curve that misses the face is left out and listed in `skipped` (refused only when none lands). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
