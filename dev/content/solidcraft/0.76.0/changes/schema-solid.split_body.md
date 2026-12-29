{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "solid.split_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-solid.split_body.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.split_body.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/keep_name_at/description ` | ` "The world point on or inside exactly one piece. That piece keeps the original body's name.\nOmit this point to use the usual piece order. Use it when keeping all pieces." ` | ` "The world point on or inside exactly one piece. That piece keeps the original body's name.\nWithout it the largest piece keeps the name, or, where a whole solid cuts, the part inside\nthe solid. Use it when keeping all pieces." ` |

Native metadata comparison only; runtime compatibility is not verified.
