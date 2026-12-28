{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_line.between — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.center_line.between.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_line.between.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_line.between",
  "label": "Add Center Line Between Edges",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); a and b: straight edge picks; overshoot_mm: extension on paper at each end. Parallel edges get the line midway between them, other edges the line halving the angle between them; either runs over the length both edges share in the view. Refused when an edge isn't straight or is seen end on, when the edges lie on one line or share no length, or when it names one edge twice. The view must draw both parts and show the assembled design. One undo step.",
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
