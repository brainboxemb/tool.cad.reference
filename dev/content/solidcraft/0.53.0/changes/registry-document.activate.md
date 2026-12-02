{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "document.activate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-document.activate.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/document.activate.md)

[Current command](../commands/document.activate.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"document_id: an open design's id, from document.list, document.revision or file.new with new_tab → document_id, name, path; shows that design's tab, and every command after this one acts on it. Never edits a design or opens a dialog; an id that no open design has is an error"
```

**0.53.0**

```json
"document_id: an open design's id, from document.list, document.revision or file.new with new_tab → document_id, name, path; shows that design's tab, closing the window's File / Start page when it covers the designs (also for the design already active), and every command after this one acts on it. Never edits a design or opens a dialog; an id that no open design has is an error"
```

Native metadata comparison only; runtime compatibility is not verified.
