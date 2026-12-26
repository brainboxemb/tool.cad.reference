{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.equation_curve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.equation_curve.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.equation_curve.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/x/description ` | `` "x(t), a formula of t. Leave it out with `explicit: true`." `` | `` "x(t), a formula of t. Leave it out with `explicit: true`. Bare trig arguments read\ndegrees; use `cos(t rad)` and `sin(t rad)` for a radian parameter." `` |
| ` /properties/y/description ` | `` "y(t), a formula of t; or f(x), a formula of x, with `explicit: true`. Required." `` | `` "y(t), a formula of t; or f(x), a formula of x, with `explicit: true`. Required.\nBare trig arguments read degrees; use `sin(t rad)` (or `sin(x rad)` in the\nexplicit form) for a radian parameter." `` |

Native metadata comparison only; runtime compatibility is not verified.
