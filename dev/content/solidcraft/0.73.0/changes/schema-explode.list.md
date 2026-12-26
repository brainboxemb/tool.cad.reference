{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "explode.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-explode.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/explode.list.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/shown ` | **Not present** | `` {"description": "The view shown now (`explode.show`), by id; `null` when the assembled placement is shown.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /required ` | ` ["views"] ` | ` ["views", "shown"] ` |

Native metadata comparison only; runtime compatibility is not verified.
