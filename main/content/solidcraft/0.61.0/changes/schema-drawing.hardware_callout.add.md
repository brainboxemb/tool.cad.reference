{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.hardware_callout.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.hardware_callout.add.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/drawing.hardware_callout.add.md)

[Current command](../commands/drawing.hardware_callout.add.md)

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

Native metadata comparison only; runtime compatibility is not verified.
