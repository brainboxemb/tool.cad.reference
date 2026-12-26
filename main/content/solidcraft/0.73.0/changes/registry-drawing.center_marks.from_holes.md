{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_marks.from_holes — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.center_marks.from_holes.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_marks.from_holes.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.center_marks.from_holes",
  "label": "Add Center Marks from Holes",
  "panel": "",
  "params": "view: saved view id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); holes: 1 to 1024 face-on rim picks (one or two picks may also be open model arcs seen obliquely); overshoot_mm: on paper, how far each centre mark and radial line runs past its hole's rim, and a centre line past each hole's centre (its mark's arm already reaches past the rim) → made (mark, line or circle) and the new ids. One hole makes a centre mark; two make a mark on each and a centre line between them; three or more make a pitch circle, as drawing.center_circle.add does. One undo step.",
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
