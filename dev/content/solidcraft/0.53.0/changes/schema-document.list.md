{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "document.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-document.list.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/document.list.md)

[Current command](../commands/document.list.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/start_page ` | See value pair 1 | See value pair 1 |
| ` /required ` | ` ["documents", "active_document_id"] ` | ` ["documents", "active_document_id", "start_page"] ` |

#### Value pair 1: ` /properties/start_page `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "Whether the window's File / Start page covers the designs, so the active design is not on\nscreen whatever the view commands do; `document.activate` with its id shows it (#24254).\nAlways false on the command line and headless servers, which have no window.",
  "type": "boolean"
}
```

Native metadata comparison only; runtime compatibility is not verified.
