{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.hardware_callout.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.hardware_callout.add.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.hardware_callout.add.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.hardware_callout.add",
  "label": "Add Hardware Callout",
  "panel": "",
  "params": "view: a view of the part, or its flat pattern view; feature: the feature whose hole carries press-in hardware (the Hole feature, or the pattern or mirror that copied it: sheet.flat_pattern lists each hardware hole's feature); copy?: which of its holes, from 0 (default 0); at: [x, y] on paper in mm from the view's centre; corner?: {centre: {body, index}, path?} the centre of the hole's circular edge as drawing.dimension.add picks a centre (on a view of the model the leader ends there, found from the hardware record when omitted; refused on a flat pattern view, where it ends on the hole in the flat) → what drawing.note.inspect answers for it. The note reads the hardware record: its text is the count of that hardware on the sheet, its kind, thread and a stud's or standoff's length (\"4× FLUSH NUT M5\"), and follows the record. A hole that is gone makes it lost, keeping its last text and drawing no leader; it never moves to another hole. Refused for a feature with no hardware hole now or a view that doesn't show the part. One undo step; edit and delete it as a note.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
