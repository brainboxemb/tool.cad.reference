{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "inspect.section.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-inspect.section.list.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.list.md)

## Output: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /$defs/SectionEntry/properties/id ` | **Not present** | ` {"format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /$defs/SectionEntry/required ` | ` ["name", "planes", "hatch"] ` | ` ["id", "name", "planes", "hatch"] ` |
| ` /$defs/SectionPlaneState/properties/reference ` | **Not present** | ` {"type": ["string", "null"]} ` |
| ` /$defs/SectionPlaneState/properties/stale ` | **Not present** | ` {"description": "Attached planes always report whether this is only their last known location.", "type": ["boolean", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
