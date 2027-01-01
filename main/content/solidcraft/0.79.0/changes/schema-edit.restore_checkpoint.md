{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "edit.restore_checkpoint — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-edit.restore_checkpoint.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/edit.restore_checkpoint.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/recovery_kept ` | **Not present** | `` {"description": "With `forget`: the recovery copies the steps since discarded that are still there, each with why.", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
