{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-weld.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.delete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/id/type ` | ` "integer" ` | ` ["integer", "null"] ` |
| ` /properties/ids ` | **Not present** | `` {"default": [], "description": "Several welds removed in one undo step (the Welds folder's picked rows), with `id` if given.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} `` |
| ` /required ` | ` ["id"] ` | **Not present** |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/all ` | **Not present** | ` {"description": "Every weld removed, when there were several.", "items": {"format": "uint64", "minimum": 0, "type": "integer"}, "type": "array"} ` |
| ` /properties/deleted/description ` | **Not present** | ` "The first weld removed." ` |

Native metadata comparison only; runtime compatibility is not verified.
