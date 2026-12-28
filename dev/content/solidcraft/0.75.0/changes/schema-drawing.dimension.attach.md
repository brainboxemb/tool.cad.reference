{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.dimension.attach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.dimension.attach.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.attach.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionSlot/anyOf ` | ` [{"enum": ["a", "b", "edge", "face", "origin"], "type": "string"}, {"maximum": 63, "minimum": 0, "type": "integer"}] ` | ` [{"enum": ["a", "b", "edge", "face", "origin", "circle"], "type": "string"}, {"maximum": 63, "minimum": 0, "type": "integer"}] ` |
| ` /$defs/DrawingDimensionSlot/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/DrawingDimensionSlot/description `

**0.74.0**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), or a chain's point or a set's target by its number from 0."
```

**0.75.0**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), `circle` (a pitch circle's dimension's), or a chain's point or a set's target by its number from 0."
```

Native metadata comparison only; runtime compatibility is not verified.
