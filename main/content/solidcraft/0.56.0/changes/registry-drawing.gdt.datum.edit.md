{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.datum.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.gdt.datum.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.datum.edit.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.gdt.datum.edit",
  "label": "Edit Datum Feature",
  "panel": "",
  "params": "datum: id; set: {controls?, at?, letters?}; dry_run? → what changed, and needs_attention: the frames that name its old letters, which no datum feature has now. Frames are never changed by it. One undo step if changed.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
