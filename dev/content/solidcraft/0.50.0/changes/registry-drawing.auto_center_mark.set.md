{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.auto_center_mark.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-drawing.auto_center_mark.set.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.set.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.auto_center_mark.set",
  "label": "Set Automatic Center Marks",
  "panel": "",
  "params": "view: id; enabled: bool. Disabling removes the rule and its exclusions; one undo step. Enabling is refused on a view that draws another configuration or position (not supported yet); disabling is always allowed.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
