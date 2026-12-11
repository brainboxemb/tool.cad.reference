{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/DrawingDimensionCorner/description `

**0.57.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
```

**0.61.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/MemberResult/properties/value/description ` | ` "Model millimetres." ` | ` "Model millimetres: an ordinate set's negative for a target before its origin." ` |
| ` /properties/value/description ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, a set's farthest target." ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is." ` |

Native metadata comparison only; runtime compatibility is not verified.
