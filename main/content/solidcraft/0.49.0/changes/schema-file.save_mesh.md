{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "file.save_mesh — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/schema-file.save_mesh.html"
}

**Changed** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Previous command](../../0.48.1/commands/file.save_mesh.md)

[Current command](../commands/file.save_mesh.md)

## Output: modified

| Field or JSON Pointer | 0.48.1 | 0.49.0 |
| --- | --- | --- |
| ` /properties/skipped ` | **Not present** | `` {"description": "The bodies left out because they could not be meshed (each also has a line in `warnings`).", "items": {"type": "string"}, "type": "array"} `` |

Native metadata comparison only; runtime compatibility is not verified.
