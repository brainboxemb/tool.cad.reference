{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.section.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/inspect.section.md)

[Current command](../commands/inspect.section.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/save ` | **Not present** | ` {"description": "Keep the plane made or moved as a saved section of this name (one plane, on show),\nreplacing a saved section of that name, in the same undo step.", "type": ["string", "null"]} ` |
| ` /properties/slice ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/LengthExpr"}, {"type": "null"}], "description": "Keep only a slab this thick about the plane, hiding both sides (0: just the cut), in\ndesign units or an expression; without it the normal side alone is hidden."} ` |

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/Section/properties/slice ` | **Not present** | ` {"description": "A slice's thickness.", "format": "double", "type": ["number", "null"]} ` |
| ` /$defs/SectionPlaneState/properties/slice ` | **Not present** | ` {"description": "A slice's thickness.", "format": "double", "type": ["number", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
