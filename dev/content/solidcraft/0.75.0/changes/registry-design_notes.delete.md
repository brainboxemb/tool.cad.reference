{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "design_notes.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-design_notes.delete.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/design_notes.delete.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "design_notes.delete",
  "label": "Delete Design Note",
  "panel": "",
  "params": "ids: [note ids, from design_notes.list] → deleted, entries: how many are left. One undo step; the design's file keeps them until it is saved",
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
