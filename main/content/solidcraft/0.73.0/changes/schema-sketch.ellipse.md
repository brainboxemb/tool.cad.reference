{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.ellipse — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.ellipse.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.ellipse.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/minor/description ` | `` "Without `minor_radius`: a point [x, y] in mm the ellipse passes through on its minor side;\nit must lie within the span of the major axis." `` | ` "A point [x, y] in mm the ellipse passes through on its minor side; it must lie within the\nspan of the major axis." ` |
| ` /properties/minor_radius/description ` | `` "The minor radius in mm: a number, or an expression over the design's parameters, which\nmakes it a dimension driven by them. Wins over `minor`, which is then not read." `` | `` "The minor radius in mm: a number, or an expression over the design's parameters, which\nmakes it a dimension driven by them. With `minor` too, both must describe the same ellipse\n(to 1e-4 of the size), else the command is refused." `` |

Native metadata comparison only; runtime compatibility is not verified.
