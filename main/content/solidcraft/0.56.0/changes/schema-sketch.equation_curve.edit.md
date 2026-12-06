{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.equation_curve.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.equation_curve.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.equation_curve.edit.md)

[Current command](../commands/sketch.equation_curve.edit.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/z ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/Formula"}, {"type": "null"}], "description": "z(t): the curve is a 3D curve (of x(t), y(t) and z(t)). Kept when left out; `explicit:\ntrue` drops it, the explicit form being a plane curve."} `` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/curve/description ` | ` "The curve's id (unchanged)." ` | `` "The curve's id: unchanged, unless the edit changed the curve between a plane curve and a\n3D curve (giving `z` or `explicit: true`), which is a new curve of the sketch." `` |
| ` /properties/points/description ` | ` "How many points the spline now goes through (a closed curve's start counted once)." ` | ` "How many points the spline now goes through (a closed curve's start counted once), or how\nmany fit points a 3D curve is drawn through." ` |

Native metadata comparison only; runtime compatibility is not verified.
