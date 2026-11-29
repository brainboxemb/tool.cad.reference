{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "view.pick — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-view.pick.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/view.pick.md)

[Current command](../commands/view.pick.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "Bodies skipped because ray casting failed on them (at most one entry per body).", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
