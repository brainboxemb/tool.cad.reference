{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.revise — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.revise.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.revise.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.revise",
  "label": "Issue Revision",
  "panel": "",
  "params": "row?: a row's id, issued as it reads; set?: without `row`, the texts of a new revision to add and issue (as drawing.revision.add takes them) → {row, rows, next, issued: the issued history, the oldest first, version?: {path, change}, what it was issued against}. One undo step. A row is issued once; its copy keeps what it read when the row is edited, hidden or deleted. Nothing is filled in for you: no date, checker or approval.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
