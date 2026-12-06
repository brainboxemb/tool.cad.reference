{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.equation_curve — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-sketch.equation_curve.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.equation_curve.md)

[Current command](../commands/sketch.equation_curve.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"x: x(t), y: y(t): formulas of t in the design's expression language and parameters (\"r * (cos(t rad) + t * sin(t rad))\"); or explicit: true and y: f(x) alone (no x); start, end: the range of t (or of x): a number or an expression. An angle result gives its number of radians (\"360 deg\" gives 2 * pi); a length gives its number in the design's unit; tolerance?: mm (default 0.01): how far the curve may stray from the formulas (0.0001 to 10); construction?: bool; variable_unit?: \"number\" (default) or \"range\". Plain numbers in sin(), cos() and tan() read degrees (sin(90) is 1); use rad for radians. A result without a unit is in the design's length unit. With variable_unit \"range\" it is a length, so a ^ 2 / (4 * t) is a length when a is one: start and end must both be lengths, or one a length and the other a plain number, which is then in the design's unit. Makes a fit point spline through fixed points, as many as the tolerance needs (up to 500), closed smoothly when it ends where it starts; the points are placed again from the formulas whenever the parameters change. Returns curve, points (how many), closed, deviation (mm). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

**0.56.0**

```json
"x: x(t), y: y(t): formulas of t in the design's expression language and parameters (\"r * (cos(t rad) + t * sin(t rad))\"); or explicit: true and y: f(x) alone (no x); z?: z(t): a formula of t too, lifting the curve off the sketch plane into a 3D curve through x(t), y(t) and z(t) in the sketch's own coordinates (as a 3D spline's points), which needs 3D Sketch on (sketch.options sketch_3d: true); the explicit form takes no z; start, end: the range of t (or of x): a number or an expression. An angle result gives its number of radians (\"360 deg\" gives 2 * pi); a length gives its number in the design's unit; tolerance?: mm (default 0.01): how far the curve may stray from the formulas (0.0001 to 10); construction?: bool (a plane curve only); variable_unit?: \"number\" (default) or \"range\". Plain numbers in sin(), cos() and tan() read degrees (sin(90) is 1); use rad for radians. A result without a unit is in the design's length unit. With variable_unit \"range\" it is a length, so a ^ 2 / (4 * t) is a length when a is one: start and end must both be lengths, or one a length and the other a plain number, which is then in the design's unit. Makes a fit point spline through fixed points, or (with z) a drawn 3D curve through fit points, as many as the tolerance needs (up to 500), closed smoothly when it ends where it starts; the points are placed again from the formulas whenever the parameters change. Returns curve, points (how many), closed, deviation (mm). Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)"
```

Native metadata comparison only; runtime compatibility is not verified.
