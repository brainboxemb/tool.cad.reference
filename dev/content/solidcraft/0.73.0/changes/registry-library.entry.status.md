{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "library.entry.status — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-library.entry.status.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/library.entry.status.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "library.entry.status",
  "label": "Check Library Copies",
  "panel": "",
  "params": "materials?: [design material names], looks? (default: true without materials) → copies: [{kind, name, targets?, entry, revision, state, changed_here_too?, current_revision?, why?}], each design material and look copied from a library (material.assign / appearance.assign with entry); state up_to_date | changed_here | out_of_date | entry_missing | library_unavailable | library_not_listed | receipt_damaged; reads no files",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
