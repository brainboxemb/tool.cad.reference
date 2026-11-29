{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.sheet.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.sheet.delete.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.sheet.delete.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.sheet.delete",
  "label": "Delete Sheet",
  "panel": "",
  "params": "sheet: id or name (a drawing keeps at least one); contents?: delete, to delete the views on it, their dimensions and balloons, and the images and sheet sketches and fills on it, with it (without it a sheet with anything on it is refused, naming what) → the drawing's sheets. One undo step.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
