{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.view.base.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.base.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/VisualStyle/description ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible or shaded_visible_hidden." ` | ` "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible, shaded_visible_hidden or unlit_visible (assigned colours without lighting, with visible edges)." ` |
| ` /$defs/VisualStyle/enum ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden"] ` | ` ["visible", "visible_hidden", "shaded", "shaded_visible", "shaded_visible_hidden", "unlit_visible"] ` |

Native metadata comparison only; runtime compatibility is not verified.
