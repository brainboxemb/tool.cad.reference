{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.compare — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.dimension.compare.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.compare.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.dimension.compare",
  "label": "Compare Drawing Dimension with Model",
  "panel": "",
  "params": "dimension, sheet, view: ids from drawing.inspect in the open drawing; path: reviewed occurrence ids from the root ([] for the root); plane, constraint: the annotation plane id and dimension id from annotation.list. Compare this pair only, without changing either. Returns equivalent, changed (differences in nominal, lower or upper), ambiguous or unresolved with why. Values are in mm or degrees before display rounding. Scale is paper length divided by model length. No text is interpreted and no match is chosen.",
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
