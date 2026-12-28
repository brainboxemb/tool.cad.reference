{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "edit.restore_checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-edit.restore_checkpoint.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /properties/held ` | **Not present** | `` {"description": "`edit.checkpoint` with `held` only: true, as the checkpoint is held.", "type": ["boolean", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
