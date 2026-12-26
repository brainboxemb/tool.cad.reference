{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.pattern.circular.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.pattern.circular.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/count/description ` | `` "How many, the original included: a whole number from 2 to 500 or a unitless expression\n(kept as an expression). Left out only with `pattern`." `` | `` "How many, the original included: a whole number from 1 to 500 (1 keeps the original alone,\nwith no copy) or a unitless expression that works out to a whole number from 2 to 500 (kept\nas an expression). Left out only with `pattern`." `` |

Native metadata comparison only; runtime compatibility is not verified.
