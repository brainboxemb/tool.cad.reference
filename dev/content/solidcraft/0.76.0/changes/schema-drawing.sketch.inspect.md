{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "drawing.sketch.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-drawing.sketch.inspect.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sketch.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/missing_parameters ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/missing_parameters `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "Parameters its expressions name that the design doesn't have. The dimensions and points\nthat use them keep their last sizes; give those another expression, or add the parameters\nagain. Left out when there are none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
