{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.gdt.choices — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.gdt.choices.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.choices.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/PickKind/enum ` | ` ["surface", "size"] ` | ` ["surface", "size", "diameter"] ` |
| ` /properties/pick/description ` | `` "`surface` (an edge or a face) or `size` (a size dimension)." `` | `` "`surface` (an edge or a face), `diameter` (a cylinder's or a circular edge's diameter\ndimension) or `size` (any other size dimension)." `` |

Native metadata comparison only; runtime compatibility is not verified.
