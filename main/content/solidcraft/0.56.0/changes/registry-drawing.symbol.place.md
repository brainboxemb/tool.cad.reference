{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.place — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.symbol.place.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.place.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.symbol.place",
  "label": "Place Symbol",
  "panel": "",
  "params": "symbol: its id; anchor: as drawing.note.add takes it ({sheet}, {view}, {edge: {view, edge}} or {corner: {view, corner}}); at: [x, y], where its insertion point sits on paper in mm, from the sheet's lower-left corner or the view's centre; scale?: 0.01..100 (1); angle?: degrees counter-clockwise about its insertion point (0); answers?: {prompt: text}, each one of its prompts, one line → {placement, record (its angle in radians)}. Placed by id: a changed definition changes every placement. One undo step; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
