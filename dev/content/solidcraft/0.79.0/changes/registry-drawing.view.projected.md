{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.projected — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.view.projected.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.projected.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); side: left, right, above or below, where it sits (the drawing's projection says which side of the model it shows), or above_right, above_left, below_right or below_left for a pictorial view on that diagonal, which shows what its two neighbours show and is never lined up; place?: {at: [x, y]} or {aligned: n}, n the view centre's own x (left, right) or y (above, below) on the sheet in mm, not a distance from the parent, with a warning when it lands on the other side (a side's default: lined up with its parent, its boundary 20 mm past the parent's; a diagonal's: at the point that puts its boundary 20 mm past the parent's on both axes; a diagonal takes {at} only); axonometry?: a pictorial view's (ISO 5456-3): \"isometric\" (default), \"dimetric\" (its depth at half: for a parent of main importance) or {scales: [x, y, depth]}, its parent's paper x, paper y and depth in that proportion (a trimetric view; each squared at most the other two squared together), refused with a side → {view, sheet: its parent's, scale: its parent's, boundary_mm, outside?, warnings?}. Its scale and display settings follow its parent; drawing.view.edit sets its own. No view is made from a pictorial or flat pattern view yet. One undo step; a view of another configuration evaluates a copy of the design; the design is unchanged."
```

**0.79.0**

```json
"parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); side: left, right, above or below, where it sits (the drawing's projection says which side of the model it shows), or above_right, above_left, below_right or below_left for a pictorial view on that diagonal, which shows what its two neighbours show and is never lined up; place?: {at: [x, y]} or {aligned: n}, n the view centre's own x (left, right) or y (above, below) on the sheet in mm, not a distance from the parent, with a warning when it lands on the other side (a side's default: lined up with its parent, its boundary 20 mm past the parent's; a diagonal's: at the point that puts its boundary 20 mm past the parent's on both axes; a diagonal takes {at} only); axonometry?: a pictorial view's (ISO 5456-3): \"isometric\" (default), \"dimetric\" (its depth at half: for a parent of main importance) or {scales: [x, y, depth]}, its parent's paper x, paper y and depth in that proportion (a trimetric view; each squared at most the other two squared together), refused with a side → {view, sheet: its parent's, scale: its parent's, boundary_mm, outside?, warnings?}. Its scale and display settings follow its parent; drawing.view.edit sets its own. No view is made from a pictorial or flat pattern view yet. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
