{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.datum.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.datum.edit.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.datum.edit.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "annotation.datum.edit",
  "label": "Edit Model Datum Feature",
  "panel": "",
  "params": "datum: id; set: {controls?, at?, letters?}; dry_run? → what changed, and needs_attention: the frames that name its old letters, which no datum has now. Frames are never changed by it. One undo step if changed.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
