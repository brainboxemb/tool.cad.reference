{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.frame.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.gdt.frame.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.frame.edit.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.gdt.frame.edit",
  "label": "Edit Feature Control Frame",
  "panel": "",
  "params": "frame: id; set: {controls?, at?, characteristic?, tolerance_mm?, diameter?, material?, projected_height_mm? (0 removes it), datums?}; dry_run? → what changed. The frame after the change keeps the add rules. One undo step if changed.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
