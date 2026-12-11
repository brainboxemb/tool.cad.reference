{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.auto_center_mark.exclude — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.auto_center_mark.exclude.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/drawing.auto_center_mark.exclude.md)

[Current command](../commands/drawing.auto_center_mark.exclude.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | ` "view: id; edge: model edge pick with optional occurrence path. Refused on a view that draws another configuration or position. One undo step." ` | ` "view: id; edge: model edge pick with optional occurrence path: a rim of a centre mark, or of a round feature whose centre line it drops. Refused on a view that draws another configuration or position. One undo step." ` |

Native metadata comparison only; runtime compatibility is not verified.
