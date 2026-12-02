{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.spline.control_point_5 — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.spline.control_point_5.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.spline.control_point_5.md)

[Current command](../commands/sketch.spline.control_point_5.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Periodic/description ` | ` "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 or 5, at least degree + 1 points). Default: false." ` | ` "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false." ` |
| ` /description ` | `` "Draw a control point spline: a cubic one (`sketch.spline.control_point`) or one of degree 5\n(`sketch.spline.control_point_5`), shaped by its control points." `` | `` "Draw a control point spline of degree 5 (`sketch.spline.control_point_5`), shaped by its\ncontrol points." `` |

Native metadata comparison only; runtime compatibility is not verified.
