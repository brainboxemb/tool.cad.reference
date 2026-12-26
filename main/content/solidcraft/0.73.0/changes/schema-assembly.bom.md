{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "assembly.bom — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-assembly.bom.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.bom.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/show_suppressed_parts/description ` | ` "A part a configuration switches off (no bodies, a suppressed feature of its own) listed as\nplaced (default false: it counts nowhere)." ` | ` "A part a configuration switches off (no bodies, a suppressed feature of its own), or a\nsuppressed linked design with all its parts, listed as placed (default false: it counts\nnowhere)." ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "Older links whose suppressed parts may be counted until Update Links reads the source.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
