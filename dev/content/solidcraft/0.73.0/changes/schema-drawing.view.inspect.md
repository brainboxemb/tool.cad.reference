{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.inspect.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /properties/view/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/centre_circles ` | **Not present** | ` {"description": "Its pitch circles, in id order; absent when there are none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/hatch_thin_faces ` | **Not present** | ` {"description": "Whether thin faces are hatched, for section views that offer the choice.", "type": ["boolean", "null"]} ` |
| ` /properties/name ` | **Not present** | ` {"description": "What the person named it, when they have.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
