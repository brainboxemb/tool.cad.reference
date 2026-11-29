{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.break — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.break.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.break.md)

[Current command](../commands/sketch.break.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/at/description ` | `` "A point near the place to break, in mm: the curve is split at the crossings either side\nof it. Used when `points` is not given." `` | `` "A point on the piece to split out, in mm. Each side ends at the nearest crossing\nor point constrained onto the curve. Used when `points` is not given." `` |

#### Value pair 1: ` /description `

**0.43.0**

```json
"Split a curve in two or more, at the places other curves cross it (`at`) or at given\npositions (`points`). At a point where the curve ends and another curve meets, the curve\ngets its own end there and the two are no longer joined. One undo step."
```

**0.45.0**

```json
"Split a curve in two or more, at the boundaries around the pick (`at`) or at given\npositions (`points`). At a point where the curve ends and another curve meets, the curve\ngets its own end there and the two are no longer joined. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
