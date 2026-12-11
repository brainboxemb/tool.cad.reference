{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.standard — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.view.standard.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.standard.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"sheet: id or name; view?: the main view's direction, as drawing.view.base takes it (front by default); scale?: \"paper:model\" for all of them (default: the largest preset scale at which they keep gap_mm to the sheet's border and title block and twice it between them); gap_mm?: the least paper gap from each view to the border and the title block, 0 to 1000 (default: the room one row of dimensions takes, at the largest preset at which the main view is at most a third of the sheet's width, down to two thirds of the scale at which they fit 20 mm apart; else 20 mm apart, centred, with no room round them); views keep twice it between them, and spare room is shared out evenly; iso?: an isometric view in the fourth corner (default true) → {view, top, right, iso?, sheet, scale: {text, factor, fitted}, outside?: [those that leave the sheet's drawing space or lie over its title block at a given scale]}. The main view as a base view, its top and right views projected from it and lined up with it on the sides the drawing's projection puts them (above and right in third angle, below and left in first), and an isometric base view in the corner between them, laid out together. One undo step; no model is evaluated."
```

**0.61.0**

```json
"sheet: id or name; view?: the main view's direction, as drawing.view.base takes it (front by default); scale?: \"paper:model\" for all of them (default: the largest preset scale at which they keep gap_mm to the sheet's border and title block and twice it between them); gap_mm?: the least paper gap from each view to the border and the title block, 0 to 1000 (default: the room one row of dimensions takes, at the largest preset at which the main view is at most a third of the sheet's width, down to two thirds of the scale at which they fit 20 mm apart; else 20 mm apart, centred, with no room round them); views keep twice it between them, and spare room is shared out evenly; iso?: an isometric view in the fourth corner (default true) → {view, top, right, iso?, sheet, scale: {text, factor, fitted}, outside?: [those that leave the sheet's drawing space or lie over its title block at a given scale]}. The main view as a base view, its top and right views projected from it and lined up with it on the sides the drawing's projection puts them (above and right in third angle, below and left in first), and an isometric view projected from the main view in the corner between them, so it follows the main view's orientation. Laid out together. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
