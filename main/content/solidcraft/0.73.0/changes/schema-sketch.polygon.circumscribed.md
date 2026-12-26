{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.polygon.circumscribed — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.polygon.circumscribed.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.polygon.circumscribed.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/radius/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/radius/description `

**0.61.0**

```json
"The distance from the centre to the middle of each side, in mm: a number, or an\nexpression over the design's parameters, which makes the size a dimension driven by them\nso the polygon follows them. Positive. Wins over `diameter`. Give one of the two."
```

**0.73.0**

```json
"The distance from the centre to the middle of each side, in mm: a number, or an\nexpression over the design's parameters, which makes the size a dimension driven by them\nso the polygon follows them. Positive. Give one of the two. Given both, they must name the same size (the diameter twice the radius, to 1e-4 of it) or the call is refused; a number beside an expression is not compared and `radius` is used."
```

Native metadata comparison only; runtime compatibility is not verified.
