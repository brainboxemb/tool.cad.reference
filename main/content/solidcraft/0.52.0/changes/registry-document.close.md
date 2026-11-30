{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "document.close — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-document.close.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/document.close.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "close",
  "id": "document.close",
  "label": "Close design",
  "panel": "",
  "params": "document_id?: optional guard naming the expected active design's id (from document.list or document.revision) → closed_document_id, document_id, documents; closes the active clean design tab without discarding unsaved changes, switching to a neighbour tab or a fresh blank design if it was the last tab. Refuses unsaved changes, active file operations or prompts, or a mismatched document_id",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
