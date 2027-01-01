{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_circle.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.center_circle.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_circle.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | ` "circle: id; overshoot_mm: how far each radial line runs past its hole on paper. One undo step if changed." ` | ` "circle: id; overshoot_mm: how far each radial line runs past its hole on paper; from_centre: whether each radial line starts at the circle's centre. Give one or both; what is left out stays. One undo step if changed." ` |

Native metadata comparison only; runtime compatibility is not verified.
