{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "document.revision — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-document.revision.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/document.revision.md)

[Current command](../commands/document.revision.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/document_id/description ` | ` "This open design's id: kept while it stays open, another for each design started or opened." ` | ` "The design's persistent identity, kept through saving and reopening." ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
