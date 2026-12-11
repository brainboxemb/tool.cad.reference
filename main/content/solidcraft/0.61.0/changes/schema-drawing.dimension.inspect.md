{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.dimension.inspect.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/MemberResult/properties/value/description ` | ` "Model millimetres." ` | ` "Model millimetres: an ordinate set's negative for a target before its origin." ` |
| ` /properties/value/description ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, a set's farthest target." ` | ` "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is." ` |

Native metadata comparison only; runtime compatibility is not verified.
