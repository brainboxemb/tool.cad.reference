{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "scale",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/scale.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/scale.json)

Feature definitions \> scale

## Native reference text

### scale

A scale makes scaled copies of bodies in their place, about a point.

```json
{"type": "scale", "bodies": ["F2.b0"], "point": "origin",
 "scale": {"type": "uniform", "factor": 2}}
```

- `bodies`: the bodies to scale.
- `point`: the point scaled about (`"origin"`, a vertex, a construction
  point, …).
- `scale`: `{"type": "uniform", "factor"}` or `{"type": "non_uniform",
  "x", "y", "z"}` along the model axes; factors greater than zero.

The names stay. A non-uniform scale keeps planes, B-splines and the
cylinders and cones it scales alike in every direction across their axis,
also those of a modelled thread (a hole along Z scaled by 1.25, 1.25 and 2).
A body with a face it puts out of round gets all its faces as B-splines.
