{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "doc.info — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-doc.info.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.info.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/version ` | **Not present** | ` {"description": "The SolidCraft version that answers this, from its running build. A plug-in records it with\nwhat it writes, to say which SolidCraft made it.", "type": "string"} ` |
| ` /required ` | ` ["path", "read_only", "unsaved", "disk", "document_id"] ` | ` ["path", "read_only", "unsaved", "disk", "document_id", "version"] ` |

Native metadata comparison only; runtime compatibility is not verified.
