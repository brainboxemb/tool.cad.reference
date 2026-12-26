{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "generator.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-generator.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/generator.list.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/GeneratorSummary/properties/library ` | **Not present** | ` {"description": "Originating Parts Library id, absent for standalone packages.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
