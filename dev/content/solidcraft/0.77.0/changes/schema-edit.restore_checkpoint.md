{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "edit.restore_checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-edit.restore_checkpoint.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Output: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /properties/document_id ` | **Not present** | ` {"description": "The id of the design gone back to, when another one had taken its place since the checkpoint\n(a new design, a revert).", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
