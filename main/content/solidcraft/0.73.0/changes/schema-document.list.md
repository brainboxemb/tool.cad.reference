{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "document.list — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-document.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.list.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/shown_document_id ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/shown_document_id `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The `document_id` of the design the window shows, when it is not the active one: the\ncaller's commands run in a background tab (an Assistant turn working behind the shown\ntab). Left out otherwise.",
  "type": [
    "string",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
