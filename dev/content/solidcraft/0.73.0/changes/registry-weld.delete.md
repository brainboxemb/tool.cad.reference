{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.delete.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "id: weld graphic identity → deleted" ` | ` "id?: weld graphic identity; ids?: several, removed in one undo step → deleted (the first), all? (when several)" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
