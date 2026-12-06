{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.placed.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.symbol.placed.edit.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.placed.edit.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.symbol.placed.edit",
  "label": "Edit Placed Symbol",
  "panel": "",
  "params": "placement: its id; set: {at?: [x, y], scale?, angle?: degrees, answers?: all its answers} → {placement, changed: [fields]}. What it places and belongs to stays: to change them, place it again. One undo step, none when nothing changes; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
