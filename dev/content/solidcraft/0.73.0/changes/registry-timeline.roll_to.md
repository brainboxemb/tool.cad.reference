{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "timeline.roll_to — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-timeline.roll_to.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/timeline.roll_to.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | ` "position: number of features to keep active, or \"end\" (omit = end) \| feature: id\|name (the marker goes right after it)" ` | ` "position: number of features to keep active, or \"end\" (omit = end) \| feature: id\|name (the marker goes right after it); give one of them, not both (a null position is not given)" ` |
| ` ribbon ` | **Not present** | ` [] ` |

Native metadata comparison only; runtime compatibility is not verified.
