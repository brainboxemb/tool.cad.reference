{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.pattern.circular — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.pattern.circular.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.pattern.circular.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/dimensions ` | **Not present** | `` {"description": "A rectangular pattern's spacing dimensions, one for each direction set by count and\nspacing with a copy along it: `sketch.toggle_driven` lets other constraints set it.", "items": {"type": "string"}, "type": "array"} `` |
| ` /required ` | ` ["pattern", "center", "curves", "constraints", "sketch"] ` | ` ["pattern", "center", "curves", "constraints", "dimensions", "sketch"] ` |

Native metadata comparison only; runtime compatibility is not verified.
