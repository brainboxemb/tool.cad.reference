{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.dimension.repair — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.dimension.repair.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.repair.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.repair",
  "label": "Repair Drawing Dimension",
  "panel": "",
  "params": "dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's edges, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's) or a chain's point by its number from 0, one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face}, each as add takes it but without path (it keeps its own); a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. One undo step; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
