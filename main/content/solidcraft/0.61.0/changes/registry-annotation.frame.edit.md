{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.frame.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.frame.edit.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.frame.edit.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "annotation.frame.edit",
  "label": "Edit Model Feature Control Frame",
  "panel": "",
  "params": "frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
