{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "document.close — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-document.close.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/document.close.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"document_id?: optional guard naming the expected active design's id (from document.list or document.revision); then_activate?: optional id of another open design to activate after closing → closed_document_id, document_id, active_document_id, documents; closes the clean design tab without discarding unsaved changes, returning to then_activate or the most recently active tab (falling back to a neighbour, or a fresh blank design if it was the last tab). Refuses unsaved changes, active file operations or prompts, a mismatched document_id, or an invalid then_activate"
```

**0.73.0**

```json
"document_id?: optional guard naming the expected active design's id (from document.list or document.revision); then_activate?: optional id of another open design to activate after closing; discard?: bool (default false; true closes a design with unsaved changes and throws them away for good, and the window's Assistant asks the user first) → closed_document_id, document_id, active_document_id, documents; closes the design tab, returning to then_activate or the most recently active tab (falling back to a neighbour, or a fresh blank design if it was the last tab). Refuses unsaved changes unless discard is true, active file operations or prompts, a mismatched document_id, or an invalid then_activate"
```

Native metadata comparison only; runtime compatibility is not verified.
