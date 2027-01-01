{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "component.capture_position — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-component.capture_position.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.capture_position.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | ` "keeps pending occurrence moves and saves every moving joint's values → captured, joints" ` | ` "keeps pending occurrence moves and saves every moving joint's values → captured, joints; when joints put occurrences back, reverted (their names) and a warning" ` |

Native metadata comparison only; runtime compatibility is not verified.
