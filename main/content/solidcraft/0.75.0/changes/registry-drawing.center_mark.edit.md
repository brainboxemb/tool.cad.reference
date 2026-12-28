{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_mark.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.center_mark.edit.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_mark.edit.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | ` "mark: id; overshoot_mm: extension on paper at each end; end?: one arm only, +x, +y, -x or -y along the sheet, as a drag on its end sets it. One undo step if changed." ` | ` "mark: id; overshoot_mm: extension on paper at each end; end?: one arm only, +x, +y, -x or -y along the mark's own axes (the sheet's, or its edge's when it lies along one), as a drag on its end sets it. One undo step if changed." ` |

Native metadata comparison only; runtime compatibility is not verified.
