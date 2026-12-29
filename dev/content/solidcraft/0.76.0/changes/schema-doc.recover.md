{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "doc.recover — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-doc.recover.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/doc.recover.md)

## Output: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /properties/document_id ` | **Not present** | ` {"description": "The id the design has from now on: the recovered design took the place of the active one.", "type": "string"} ` |
| ` /required ` | ` ["id", "path", "name", "features", "errors"] ` | ` ["id", "document_id", "path", "name", "features", "errors"] ` |

Native metadata comparison only; runtime compatibility is not verified.
