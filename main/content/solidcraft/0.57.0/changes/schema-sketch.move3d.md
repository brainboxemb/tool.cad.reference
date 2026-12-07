{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "sketch.move3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-sketch.move3d.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/sketch.move3d.md)

[Current command](../commands/sketch.move3d.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/point/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/point/description `

**0.56.0**

```json
"Instead of `wire`: a point on the sketch plane (`l1.end`, `p3`: a line's end, a fit point\nof a spline, a lone point). The lines and fit-point splines through it, or the lone\npoint, become drawn 3D curves through the same places first; their constraints and\ndimensions go. Needs 3D Sketch on."
```

**0.57.0**

```json
"Instead of `wire`: a point on the sketch plane (`l1.end`, `p3`: a line's or an arc's end,\na fit point of a spline, a lone point). The lines, arcs and fit-point splines through it,\nor the lone point, become drawn 3D curves through the same places first (an arc an exact\n3D arc); their constraints and dimensions go. Needs 3D Sketch on."
```

Native metadata comparison only; runtime compatibility is not verified.
