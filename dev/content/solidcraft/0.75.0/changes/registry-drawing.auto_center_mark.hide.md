{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.hide — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.auto_center_mark.hide.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.hide.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.auto_center_mark.hide",
  "label": "Hide Automatic Center Mark",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); at: [x, y] on its sheet, paper mm from the lower-left corner; band_mm?: 0 to 50, 1 when left out. Hides the automatic centre mark or line of the view drawn nearest the point, within the band, by excluding its first rim (as drawing.auto_center_mark.exclude does), so it stays hidden when the view's kinds change. A bolt circle or a hole grid's centre line goes when its holes' marks are hidden. One undo step. The answer is inspect's.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
