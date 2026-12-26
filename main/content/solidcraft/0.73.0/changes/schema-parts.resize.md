{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.resize — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parts.resize.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.resize.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/length/description ` | ` "For screws, bolts, set screws and pins: the length in mm, inch parts too (default: a standard length near 2.5 diameters)." ` | ` "For screws, bolts, set screws, pins and wood screws: the length in mm, inch parts too (default: a standard length near 2.5 diameters); for a tee nut, its overall height, one of its size's (default: the lowest)." ` |

Native metadata comparison only; runtime compatibility is not verified.
