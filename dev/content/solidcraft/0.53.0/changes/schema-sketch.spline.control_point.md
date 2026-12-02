{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "sketch.spline.control_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-sketch.spline.control_point.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/sketch.spline.control_point.md)

[Current command](../commands/sketch.spline.control_point.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Periodic/description ` | ` "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 or 5, at least degree + 1 points). Default: false." ` | ` "Close the spline. A fit spline passes smoothly through its points (cubic, at least 3 distinct points); a control point spline wraps its control polygon into a loop (degree 3 to 9, at least degree + 1 points). Default: false." ` |
| ` /$defs/SplineDegree ` | See value pair 2 | See value pair 2 |
| ` /description ` | `` "Draw a control point spline: a cubic one (`sketch.spline.control_point`) or one of degree 5\n(`sketch.spline.control_point_5`), shaped by its control points." `` | `` "Draw a control point spline (`sketch.spline.control_point`) of a degree from 1 to 9, a cubic\nby default, shaped by its control points (#12323)." `` |
| ` /properties/degree ` | **Not present** | ` {"$ref": "#/$defs/SplineDegree", "description": "The degree, from 1 to 9. Default: 3, a cubic."} ` |
| ` /title ` | ` "ControlPointSplineParams" ` | ` "ControlPointDegreeSplineParams" ` |

#### Value pair 2: ` /$defs/SplineDegree `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "default": 3,
  "description": "The spline's degree: 3 is a cubic. A spline with fewer than degree + 1 control points takes the highest degree they allow; a closed one takes degree 3 to 9. Default: 3.",
  "maximum": 9,
  "minimum": 1,
  "type": "integer"
}
```

Native metadata comparison only; runtime compatibility is not verified.
