{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.break — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-sketch.break.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.break.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.61.0**

```json
"curve: id, at: [x,y] (split at the nearest crossing or constrained point on each side, keeping all pieces. At a shared end, the selected curve gets its own end there.) | points: [[x,y]…] (1…1000 positions projected onto the curve, with duplicates merged; a position on a point already held on the curve, such as a Divide Curve point, ends both pieces on that point; on a line or arc this includes a point held at another line's middle, such as a center rectangle's centre). A circle needs two distinct boundaries or projected points. A drawn 3D line or arc splits at the point of it over each place given, into lines or arcs of its circle; the new pieces are in created.wires. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
