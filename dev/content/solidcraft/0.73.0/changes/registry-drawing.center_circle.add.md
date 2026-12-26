{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_circle.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.center_circle.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_circle.add.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_circle.add",
  "label": "Add Center Circle",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 3 to 1024 rim edge picks, each a circle seen face-on; overshoot_mm: how far each radial line runs past its hole on paper. The hole centres must lie on one circle within the bodies' tolerance: never a best fit. The view must draw the parts and show the assembled design. One undo step.",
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
