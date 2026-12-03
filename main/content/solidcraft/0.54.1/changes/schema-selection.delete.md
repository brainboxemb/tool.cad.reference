{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-selection.delete.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /properties/images ` | **Not present** | ` {"description": "A drawing's delete: ids of placed images that went, when any were selected.", "items": {"type": "string"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
