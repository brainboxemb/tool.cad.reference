{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.fillet.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.fillet.md)

[Current command](../commands/sketch.fillet.md)

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/expression ` | **Not present** | ` {"description": "A sheet sketch keeps its radius expression without making a model parameter.", "type": ["string", "null"]} ` |
| ` /properties/param/type ` | ` "string" ` | ` ["string", "null"] ` |

Native metadata comparison only; runtime compatibility is not verified.
