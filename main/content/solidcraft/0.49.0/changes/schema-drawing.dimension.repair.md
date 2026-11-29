{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "drawing.dimension.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-drawing.dimension.repair.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/drawing.dimension.repair.md)

[Current command](../commands/drawing.dimension.repair.md)

## Input: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionSlot/anyOf ` | ` [{"enum": ["a", "b", "edge", "face"], "type": "string"}, {"maximum": 63, "minimum": 0, "type": "integer"}] ` | ` [{"enum": ["a", "b", "edge", "face", "origin"], "type": "string"}, {"maximum": 63, "minimum": 0, "type": "integer"}] ` |
| ` /$defs/DrawingDimensionSlot/description ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /$defs/DrawingDimensionSlot/description `

**0.48.1**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's edges, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), or a chain's point by its number from 0."
```

**0.49.0**

```json
"Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's edges, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), or a chain's point or a set's target by its number from 0."
```

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /$defs/MemberResult/description ` | ` "One of a chain's members as the model has it now." ` | ` "One of a chain's or a set's members as the model has it now." ` |
| ` /properties/members/description ` | ` "A chain's members, from its first point to its last." ` | ` "A chain's members, from its first point to its last, or a set's, one for each target in its order." ` |
| ` /properties/text/description ` | `` "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain, which shows its members'." `` | `` "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'." `` |
| ` /properties/value/description ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall." ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, a set's farthest target." ` |

Native metadata comparison only; runtime compatibility is not verified.
