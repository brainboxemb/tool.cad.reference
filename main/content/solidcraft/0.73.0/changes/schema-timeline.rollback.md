{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.rollback — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-timeline.rollback.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.rollback.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /not ` | **Not present** | ` {"properties": {"position": {"not": {"type": "null"}}}, "required": ["feature", "position"]} ` |
| ` /properties/feature/description ` | `` "Put the marker right after this feature, by id or name. When given, `position` is\nignored; `null` is refused." `` | `` "Put the marker right after this feature, by id or name. Not with `position`; `null` is\nrefused." `` |
| ` /properties/position/description ` | `` "How many features stay active, or \"end\". Default: end, also when `null`. Ignored when\n`feature` is given." `` | `` "How many features stay active, or \"end\". Default: end, also when `null`. A `position`\nthat is not `null` is refused with `feature`." `` |

Native metadata comparison only; runtime compatibility is not verified.
