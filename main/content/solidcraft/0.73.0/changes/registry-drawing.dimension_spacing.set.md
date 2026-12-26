{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension_spacing.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.dimension_spacing.set.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension_spacing.set.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.dimension_spacing.set",
  "label": "Set Dimension Spacing",
  "panel": "",
  "params": "offset_mm?: how far a new dimension's line sits from what it measures, on paper, when add is given no offset or drag: more than 0, at most 5000 (default 10) → {spacing: {offset_mm}, own: whether the drawing keeps a spacing of its own (false: the default, saved as nothing), changed: [fields]}. A dimension already placed keeps its offset. With no offset it changes nothing and answers the spacing. One undo step if changed.",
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
