{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.break — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.view.break.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.break.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Views", "in_menu": false, "label": "Break View", "tab": "Layout"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"view, angle_rad, shortening_axis?: [x,y], breaks: [{start,end,gap_mm}] → {view,count,shortening_mm}. Replace the view's parallel breaks in one undo step. Coordinates along the cut normal are in model mm. Gaps are in paper mm. Pass an empty list to clear the breaks."
```

**0.73.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority), angle_rad, shortening_axis?: [x,y], breaks: [{start,end,gap_mm}] → {view,count,shortening_mm}. Replace the view's parallel breaks in one undo step. Coordinates along the cut normal are in model mm. Gaps are in paper mm. Pass an empty list to clear the breaks."
```

Native metadata comparison only; runtime compatibility is not verified.
