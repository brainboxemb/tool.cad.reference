{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.attach — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.dimension.attach.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.attach.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.attach",
  "label": "Attach Drawing Dimension",
  "panel": "",
  "params": "dimension: its id; slot: which of its references, as repair names them, and a length's two ends `a` (its first end as measured) and `b`; pick: what that reference goes onto, {edge}, {corner} or {face}, each as add takes it, path? included; dry_run?: true to answer what it would make, changing nothing → what drawing.dimension.inspect answers for it. A reference that reads moves as well as a lost or ambiguous one, and it is named as add names a pick. A corner for a length's end makes it a linear dimension from its other end, measured the way the length was (an aligned, projected length along the line its view showed); two silhouettes of one cylinder make its cylinder dimension, as add has it. Its id, view, place and settings stay; one its view can't measure, or on a part it doesn't draw, is refused in add's words. Saved by name. One undo step, none when nothing changes; no model is evaluated.",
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
