{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.transform — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.transform.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.transform.md)

[Current command](../commands/sketch.transform.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/scale_x ` | See value pair 1 | See value pair 1 |
| ` /properties/scale_y ` | **Not present** | `` {"description": "The height factor, along the sketch's Y axis, as `scale_x`. Default: `factor`.", "exclusiveMaximum": 1000000.0, "exclusiveMinimum": 1e-09, "type": "number"} `` |

#### Value pair 1: ` /properties/scale_x `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "description": "The width factor, along the sketch's X axis, a number above 1e-9 and below 1e6. Default:\n`factor`. With `scale_x` and `scale_y` apart, a circle becomes an ellipse, an ellipse stays\none and an arc becomes the exact rational spline the stretch makes of it (the relations\nnaming them as curves, and any other the stretch breaks, are let go); texts, groups and\ndriving dimensions inside the selection are refused and nothing changes.",
  "exclusiveMaximum": 1000000.0,
  "exclusiveMinimum": 1e-09,
  "type": "number"
}
```

Native metadata comparison only; runtime compatibility is not verified.
