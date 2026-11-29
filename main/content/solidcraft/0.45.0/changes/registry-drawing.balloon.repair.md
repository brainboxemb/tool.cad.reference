{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.balloon.repair — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.balloon.repair.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.balloon.repair.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.balloon.repair",
  "label": "Repair Balloon",
  "panel": "",
  "params": "balloon: its id, one that reads lost or ambiguous; pick: {edge}, the edge it points at now, as add takes it but without path (it keeps its own, the part it numbers); an edge candidate inspect lists passes back as it stands → what drawing.balloon.inspect answers for it. Saved by the edge's name; its id, place and parts list stay. One undo step; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
