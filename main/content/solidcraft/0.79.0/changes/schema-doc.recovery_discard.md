{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "doc.recovery_discard — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-doc.recovery_discard.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.recovery_discard.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/after_batch ` | **Not present** | ` {"description": "The ids that are deleted once the batch this is a step of stands. One taken back keeps them.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
