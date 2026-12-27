{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "sketch.arc.center_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-sketch.arc.center_point.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.arc.center_point.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /description ` | ` "What a drawing command returns for a line, a circle, an arc or a slot." ` | ` "What a centre-point arc returns: also where it really ends." ` |
| ` /properties/end ` | See value pair 2 | See value pair 2 |
| ` /properties/warnings ` | **Not present** | `` {"description": "Says so when the arc doesn't end at the `end` given.", "items": {"type": "string"}, "type": "array"} `` |
| ` /title ` | ` "DrawResult" ` | ` "CenterArcResult" ` |

#### Value pair 2: ` /properties/end `

**0.73.0**

Not present.

**0.74.0**

```json
{
  "description": "Where the arc was drawn to, [x, y] in mm: on the ray from `center` through the `end` given,\nat the radius. Left out when `end` is a point of the sketch.",
  "items": {
    "format": "double",
    "type": "number"
  },
  "maxItems": 2,
  "minItems": 2,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
