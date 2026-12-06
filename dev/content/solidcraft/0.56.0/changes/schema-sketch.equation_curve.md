{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.equation_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.equation_curve.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.equation_curve.md)

[Current command](../commands/sketch.equation_curve.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /description ` | ` "Draw a curve from formulas: x(t) and y(t) over a range of t, or y = f(x) over a range of x." ` | `` "Draw a curve from formulas: x(t) and y(t) over a range of t, or y = f(x) over a range of x;\nwith a `z` formula, a 3D curve of x(t), y(t) and z(t)." `` |
| ` /properties/z ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/Formula"}, {"type": "null"}], "description": "z(t), a formula of t: the curve leaves the sketch plane and becomes a 3D curve, which\nneeds the sketch's 3D Sketch option. The explicit form takes no `z`."} `` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/points/description ` | ` "How many points the spline goes through (a closed curve's start counted once)." ` | ` "How many points the spline goes through (a closed curve's start counted once), or how many\nfit points a 3D curve is drawn through." ` |

Native metadata comparison only; runtime compatibility is not verified.
