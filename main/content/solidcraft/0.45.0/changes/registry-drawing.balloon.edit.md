{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.balloon.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.balloon.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.balloon.edit.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.balloon.edit",
  "label": "Edit Balloon",
  "panel": "",
  "params": "balloon: its id; set: {at?: [x, y], parts_list?: a table's id, or null to read the only list} → {balloon, changed: [fields]}. What it points at stays: to number another part, add a new one. One undo step, none when nothing changes; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
