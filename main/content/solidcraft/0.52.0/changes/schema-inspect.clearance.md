{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "inspect.clearance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-inspect.clearance.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/inspect.clearance.md)

[Current command](../commands/inspect.clearance.md)

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/unchecked_count ` | **Not present** | `` {"description": "Number of entries in `unchecked`: non-zero means the check is incomplete, so empty\n`overlaps` must not be read as clean while this is greater than 0.", "format": "uint", "minimum": 0, "type": "integer"} `` |
| ` /required ` | ` ["overlaps", "near", "nearest", "unchecked", "bodies", "pairs_checked", "pairs_reused", "pairs_pruned", "truncated", "ms"] ` | ` ["overlaps", "near", "nearest", "unchecked", "unchecked_count", "bodies", "pairs_checked", "pairs_reused", "pairs_pruned", "truncated", "ms"] ` |

Native metadata comparison only; runtime compatibility is not verified.
