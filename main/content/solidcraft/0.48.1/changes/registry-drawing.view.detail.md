{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.view.detail — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.view.detail.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.view.detail.md)

[Current command](../commands/drawing.view.detail.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #4816)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` icon ` | ` "drawing_detail_view" ` | ` "new" ` |
| ` panel ` | ` "VIEWS" ` | ` "" ` |
| ` params ` | See value pair 4 | See value pair 4 |
| ` planned ` | ` "4816" ` | **Not present** |
| ` tab ` | ` "DRAWING LAYOUT" ` | ` "" ` |

#### Value pair 4: ` params `

**0.45.0**

```json
""
```

**0.48.1**

```json
"parent: a saved view's id; boundary: {circle: {centre: [x, y], radius}} or {rectangle: {min: [x, y], max: [x, y]}}, the region on the parent's plane in model mm, or boundary_mm: the same drawn round the parent on its sheet, in paper mm (give one); scale?: \"paper:model\" (default twice the parent's); place?: {at: [x, y]} (default right of the parent, a gap past its boundary) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, letter, outside?}. A detail view: the parent's region drawn again at its own scale, its lines cut to the region, labelled DETAIL and its letter; the parent shows the region's outline, thin, and the letter beside it. Its parent's settings except its scale; a view made from it, and a shaded one, are not supported yet. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
