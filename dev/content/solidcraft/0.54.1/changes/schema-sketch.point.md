{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "sketch.point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-sketch.point.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/sketch.point.md)

[Current command](../commands/sketch.point.md)

## Input: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/connect/description ` | See value pair 1 | See value pair 1 |
| ` /properties/id/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/connect/description `

**0.53.0**

```json
"Make the new point coincident with an existing point it lands exactly on (the origin\ntoo). Default: true. Ignored when `point` is a snap."
```

**0.54.1**

```json
"Join the new point to an existing point it lands exactly on (the origin too): merged into\nit when no `id` is given and neither point is special (the origin, linked, fixed, placed\nby or named in expressions, owned by a pattern or offset), otherwise made coincident with\nit. A point placed by expressions is not joined. Default: true. Ignored when `point` is a\nsnap."
```

#### Value pair 2: ` /properties/id/description `

**0.53.0**

```json
"An id for the point. Default: one of the sketch's own. Ignored when `point` is a snap."
```

**0.54.1**

```json
"An id for the point. Default: one of the sketch's own. Ignored when `point` is a snap.\nThe point keeps it when it lands on an existing point: it is never merged into that point.\nWith `connect` on and a point not placed by expressions, it is made coincident with it."
```

Native metadata comparison only; runtime compatibility is not verified.
