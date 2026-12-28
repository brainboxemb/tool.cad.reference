{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_mark.align — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.center_mark.align.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_mark.align.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_mark.align",
  "label": "Align Center Marks to Edge",
  "panel": "",
  "params": "marks: [id], 1 to 10000, each once, all on one view; edge?: a straight edge pick drawn in their view (left out or null: back on the sheet's axes) → {marks, changed: the marks whose alignment changed}. Each mark turns to lie along the edge as its view shows it, its +x arm along the edge's way nearest the sheet's +x, and turns with the edge as the model changes; an edge later lost, curved or seen end on leaves it on the sheet's axes, with a warning in its inspect reply. Refused when the edge isn't straight or is seen end on in the view. One undo step if changed.",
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
