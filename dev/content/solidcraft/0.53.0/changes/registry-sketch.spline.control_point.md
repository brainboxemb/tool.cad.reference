{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.spline.control_point — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-sketch.spline.control_point.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.spline.control_point.md)

[Current command](../commands/sketch.spline.control_point.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"points: control points (2…500), cubic; periodic?: boolean (default false): closes the control polygon into a loop (at least 4 points); control_polygon?: create selectable construction sides (default false). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.53.0**

```json
"points: control points (2…500); degree?: whole number 1…9 (default 3, a cubic; fewer than degree + 1 points take the highest degree they allow); periodic?: boolean (default false): closes the control polygon into a loop (degree 3 to 9, at least degree + 1 points); control_polygon?: create selectable construction sides (default false). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
