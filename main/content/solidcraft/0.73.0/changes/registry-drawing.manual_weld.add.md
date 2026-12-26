{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.manual_weld.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.add.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.manual_weld.add",
  "label": "Add Manual Weld Symbol",
  "panel": "",
  "params": "view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); controls: {edge: pick} or {face: {face: pick, end: [x, y]}} (no dimension); at: [x, y] the symbol's elbow, paper mm from the view's centre; weld: {arrow_side?, other_side?, all_round, field, tail?}; system_b?: ISO 2553 system B instead of system A (default false; drawn only on an ISO-profile drawing — the drawing's drafting profile otherwise picks the convention: AWS A2.4 on asme_y14_5, ISO 2553-A, identification line below, elsewhere); dry_run? → {weld, view, record, drawn_to, text?, status, attention, dry_run}. One undo step.",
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
