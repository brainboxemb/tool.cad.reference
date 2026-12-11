{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.break — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.view.break.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.break.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #7578)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` params ` | See value pair 2 | See value pair 2 |
| ` planned ` | ` "7578" ` | **Not present** |

#### Value pair 2: ` params `

**0.57.0**

```json
""
```

**0.61.0**

```json
"view, angle_rad, shortening_axis?: [x,y], breaks: [{start,end,gap_mm}] → {view,count,shortening_mm}. Replace the view's parallel breaks in one undo step. Coordinates along the cut normal are in model mm. Gaps are in paper mm. Pass an empty list to clear the breaks."
```

Native metadata comparison only; runtime compatibility is not verified.
