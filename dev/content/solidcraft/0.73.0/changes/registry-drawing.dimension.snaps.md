{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.snaps — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.dimension.snaps.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.snaps.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.snaps",
  "label": "Drawing Dimension Snaps",
  "panel": "",
  "params": "dimension: its id → {dimension, unit?: its line's unit direction on the sheet, across: [{at_mm, kind, steps?, fraction?}], along: [{at_mm, kind: centre}]}: where its text's centre snaps while it is dragged, in paper mm from the sheet's lower-left corner, across its line (along unit turned a quarter left) and along it. Across: part_offset, the drawing's dimension spacing (10 mm unless drawing.dimension_spacing.set changes it) past the outermost point it measures; spacing (steps 1 to 3), whole 7 mm spacings either side of each parallel dimension line beside it on the sheet; fraction ([num, den]: 1/2, 1/3, 2/3, 1/4, 3/4) of the gap between two of them next to each other. Along: centre, the middle between its extension lines. Only a linear, length, cylinder, silhouettes, faces, flat distance or flat length dimension's text is dragged along a line: the others have none. Put its text there with drawing.dimension.edit's text_to_mm. Read-only; no model is evaluated.",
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
