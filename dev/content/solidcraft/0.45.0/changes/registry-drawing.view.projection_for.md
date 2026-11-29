{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.projection_for — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-drawing.view.projection_for.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.projection_for.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.view.projection_for",
  "label": "Projected View at Point",
  "panel": "",
  "params": "parent: a saved view's id; offset_mm: [dx, dy], paper mm from the parent's centre, each at most 10000 either way → {kind: orthographic|pictorial|none, side? (as drawing.view.projected takes it), lined_up, direction? (as drawing.view.inspect gives it), scale? (the parent's), projection: first|third, why? (for none: on the parent's centre, or why no view is made from that parent)}: which view drawing.view.projected would make there, the nearest of eight directions (sides within 22.5° of an axis, diagonals between), under the drawing's projection. Read-only; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
