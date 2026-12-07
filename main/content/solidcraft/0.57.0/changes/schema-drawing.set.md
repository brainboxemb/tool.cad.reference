{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.set — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.set.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.set.md)

[Current command](../commands/drawing.set.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/TangentEdges ` | **Not present** | ` {"description": "Edges where faces meet smoothly: hide (the default) or show.", "enum": ["hide", "show"], "type": "string"} ` |
| ` /properties/tangent_edges ` | **Not present** | ` {"$ref": "#/$defs/TangentEdges", "description": "Whether its views draw tangent edges unless a view chooses: hide or show."} ` |

Native metadata comparison only; runtime compatibility is not verified.
