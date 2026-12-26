{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "weld.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-weld.edit.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.edit.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "weld",
  "id": "weld.edit",
  "label": "Edit Welds",
  "panel": "",
  "params": "ids: weld identities (1..1000); set?: {process?, position?, quality?, wps?, filler?, tail_text?, ndt?} as weld.create takes them; clear?: names of those fields to remove → edited: ids. All welds or none, one undo step; a symbol built from a weld's settings follows them, one given its own stays",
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
