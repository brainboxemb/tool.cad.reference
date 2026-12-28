{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "annotation.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-annotation.list.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.list.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/ItemResult/properties/plane/description ` | **Not present** | ` "The annotation plane it is on." ` |
| ` /$defs/ItemResult/properties/plane/type ` | ` "integer" ` | ` ["integer", "null"] ` |
| ` /$defs/ItemResult/properties/sketch ` | **Not present** | ` {"description": "The sketch it is in, for a dimension of an ordinary sketch.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/ItemResult/required ` | ` ["kind", "id", "plane", "component", "record", "references", "status"] ` | ` ["kind", "id", "component", "record", "references", "status"] ` |

Native metadata comparison only; runtime compatibility is not verified.
