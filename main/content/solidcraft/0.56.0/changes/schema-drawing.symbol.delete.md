{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.symbol.delete.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.symbol.delete.md)

[Current command](../commands/drawing.symbol.delete.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/PlacementsParam ` | **Not present** | ` {"description": "What becomes of a deleted symbol's placements.", "enum": ["delete"], "type": "string"} ` |
| ` /properties/placements ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/PlacementsParam"}, {"type": "null"}], "description": "`delete` to delete its placements with it; without it, a placed symbol is refused."} `` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/placements ` | **Not present** | ` {"description": "Its placements, deleted with it.", "items": {"type": "string"}, "type": "array"} ` |
| ` /required ` | ` ["symbol"] ` | ` ["symbol", "placements"] ` |

Native metadata comparison only; runtime compatibility is not verified.
