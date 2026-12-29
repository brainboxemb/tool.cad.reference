{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "drawing.view.section — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-drawing.view.section.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.section.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}, or line_mm: the same line drawn across the parent on its sheet, its points in paper mm (give one); place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list) → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Full, half and offset sections are supported so far; aligned and shaded section views are refused as \"not supported yet\". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; drawing.view.edit's set.line moves the cut, checked for kind and shape as a new line is, but kept when it misses the part: the view then shows its placeholder (provenance cut_away) until the line crosses the part again. One undo step; the design is unchanged."
```

**0.76.0**

```json
"parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}, or line_mm: the same line drawn across the parent on its sheet, its points in paper mm (give one); place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list); cut_only?: revolved|removed, to show only the hatched cut faces and nothing behind them, for a line of kind full: revolved turns them into the parent view at the line (no letter, no line drawn, no place: they stay at the line as the parent moves and the part changes), removed puts them at place and names them with the line's letter → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter?, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Full, half and offset sections are supported so far; aligned and shaded section views are refused as \"not supported yet\". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; drawing.view.edit's set.line moves the cut, checked for kind and shape as a new line is, but kept when it misses the part: the view then shows its placeholder (provenance cut_away, or not_cut for one of its cut faces alone) until the line crosses the part again. One undo step; the design is unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
