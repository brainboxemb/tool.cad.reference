{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "document.close — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-document.close.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.close.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/then_activate ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/then_activate `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "description": "Optional `document_id` of another open design to make active after closing. When omitted,\nclosing the active tab returns to the most recently active remaining tab (falling back to\na neighbour).",
  "type": [
    "string",
    "null"
  ]
}
```

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /properties/active_document_id ` | **Not present** | `` {"description": "The `document_id` of the design now active (matching `document.list`).", "type": "string"} `` |
| ` /required ` | ` ["closed_document_id", "document_id", "documents"] ` | ` ["closed_document_id", "document_id", "active_document_id", "documents"] ` |

Native metadata comparison only; runtime compatibility is not verified.
