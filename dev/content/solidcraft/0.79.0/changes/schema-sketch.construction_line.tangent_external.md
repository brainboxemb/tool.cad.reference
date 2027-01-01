{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "sketch.construction_line.tangent_external — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-sketch.construction_line.tangent_external.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.construction_line.tangent_external.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/bounded ` | **Not present** | `` {"default": null, "description": "`true` makes a common tangent a segment that ends where it touches the two curves,\ninstead of an infinite line. Its ends stay at the touching points as the curves change.", "type": ["boolean", "null"]} `` |
| ` /properties/construction/description ` | `` "`false` makes a line with a `length` a normal sketch line, ready for a profile, instead\nof construction geometry (default `true`). An infinite line is always construction." `` | `` "`false` makes a line with a `length`, or a `bounded` common tangent, a normal sketch line, ready for a profile, instead\nof construction geometry (default `true`). An infinite line is always construction." `` |

Native metadata comparison only; runtime compatibility is not verified.
