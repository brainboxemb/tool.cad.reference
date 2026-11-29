{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "document.activate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-document.activate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/document.activate.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "document.activate",
  "label": "Show Design",
  "panel": "",
  "params": "document_id: an open design's id, from document.list, document.revision or file.new with new_tab → document_id, name, path; shows that design's tab, and every command after this one acts on it. Never edits a design or opens a dialog; an id that no open design has is an error",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
