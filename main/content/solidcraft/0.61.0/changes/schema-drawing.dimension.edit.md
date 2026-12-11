{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.dimension.edit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/DimensionSet/properties/line_through_mm/description ` | `` "A drag: a point the dimension line passes through, as `text_to_mm`. It sets `offset_mm`, or a\nradial one's `text`, which turns with its leader." `` | `` "A drag: a point the dimension line passes through, as `text_to_mm` (a baseline set's nearest\nline, or the end of an ordinate set's leaders). It sets `offset_mm`, or a radial one's `text`,\nwhich turns with its leader." `` |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/DrawingDimensionCorner/description `

**0.57.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
```

**0.61.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

Native metadata comparison only; runtime compatibility is not verified.
