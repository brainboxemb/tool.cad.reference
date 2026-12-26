{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.library — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parts.library.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parts.library.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/PartFamily/properties/materials ` | **Not present** | `` {"description": "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit.", "items": {"type": "string"}, "type": ["array", "null"]} `` |
| ` /properties/materials ` | **Not present** | `` {"description": "The materials its parts are made in, the first its default, as `grade` takes them; left out\nfor a family with none, such as a bearing, which is bought as a unit.", "items": {"type": "string"}, "type": ["array", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
