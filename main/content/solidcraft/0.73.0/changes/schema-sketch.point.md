{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.point.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.point.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/id/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/id/description `

**0.61.0**

```json
"An id for the point. Default: one of the sketch's own. Ignored when `point` is a snap.\nThe point keeps it when it lands on an existing point: it is never merged into that point.\nWith `connect` on and a point not placed by expressions, it is made coincident with it."
```

**0.73.0**

```json
"An id for the point. Default: one of the sketch's own. Ignored when `point` is a snap.\nThe point keeps it when it lands on an existing point: it is never merged into that point.\nWith `connect` on and a point not placed by expressions, it is made coincident with it.\nAn `id` that names a point already held in place (fixed, placed by expressions, or with a\nFix constraint; not the origin or a projection) puts that point at `point`, or on its\nexpressions, instead of drawing one: it keeps its id and its constraints. That point is\nnot joined to a point it lands on, whatever `connect` says, and plain numbers take its\nexpressions off and leave it fixed there."
```

Native metadata comparison only; runtime compatibility is not verified.
