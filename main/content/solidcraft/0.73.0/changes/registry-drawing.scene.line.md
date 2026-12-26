{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.scene.line — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.scene.line.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.scene.line.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"sheet: id or name; point_mm: [x, y] on paper; band_mm?: how far from a line the point may be (default 1) → {line: {view, occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, distance_mm} or null}: in the view drawing.scene.hit finds there (over the views alone), the nearest line within the band, of two as near the one drawn on top, named as drawing.view.snapshot names its lines. The sheet's views out of date are drawn first, as the page draws them; a view that can't be drawn has no lines. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged."
```

**0.73.0**

```json
"sheet: id or name; point_mm: [x, y] on paper; band_mm?: how far from a line the point may be (default 1); prefer_hidden?: on non-section views, prefer a hidden line in the band, including an exact edge covered by another body on an unbroken, non-detail view (default false) → {line: {view, occurrence, body, reference, source: {kind: edge, edge, tangent} or {kind: silhouette, face}, distance_mm} or null}: in the view drawing.scene.hit finds there (over the views alone), the nearest line within the band, of two as near the one drawn on top, named as drawing.view.snapshot names its lines; flat?: on a flat pattern view, which draws no model lines, {view, body, place: {edge: [x, y]}, {bend: [x, y]} or {hole: [x, y]} in the flat's own mm, as drawing.dimension.add's flat kinds take it, distance_mm}: its nearest straight edge, bend line or round cut-out within the band. The sheet's views out of date are drawn first, as the page draws them; a view that can't be drawn has no lines. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
