{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "selection.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-selection.delete.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/selection.delete.md)

[Current command](../commands/selection.delete.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/preserve_projection_link ` | **Not present** | ` {"default": false, "description": "Keep identifiable surviving projection edges linked when deleting sketch geometry. Default: false, break the remaining link.", "type": "boolean"} ` |

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/centre_lines ` | **Not present** | ` {"description": "A drawing's delete: the ids of the manual centre lines that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |
| ` /properties/centre_marks ` | **Not present** | ` {"description": "A drawing's delete: the ids of the manual centre marks that went, with their views or on their own.", "items": {"type": "string"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
