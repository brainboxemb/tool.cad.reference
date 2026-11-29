{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.title_block.logo — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.title_block.logo.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.title_block.logo.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.title_block.logo",
  "label": "Title Block Logo",
  "panel": "",
  "params": "cell: a text cell's name in a sheet's title block; file: a PNG or JPEG as drawing.image.add takes it, shown in place of the cell's text, or null for the text again; sheets?: ids or names (every sheet whose block has the cell) → {sheets, image: the file's id or null}. One file however many sheets show it, and it goes with the last of them. One undo step; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
