{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.table.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.table.add.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.table.add.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.table.add",
  "label": "Add Table",
  "panel": "",
  "params": "sheet: id or name; kind: parts_list (at the top right; lists the component its sheet documents, else the design) or revision (at the bottom left); set?: as drawing.table.edit → {table, sheet, record: as saved, warnings?}. A parts list saves the numbers its view shows, if it has none saved, so what is printed doesn't move. One undo step; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
