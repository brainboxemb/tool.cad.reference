{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.auto_center_mark.exclude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.auto_center_mark.exclude.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.exclude.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /properties/edge/$ref ` | ` "#/$defs/DrawingDimensionEdge" ` | **Not present** |
| ` /properties/edge/anyOf ` | **Not present** | ` [{"$ref": "#/$defs/DrawingDimensionEdge"}, {"type": "null"}] ` |
| ` /properties/edge/description ` | **Not present** | `` "A rim picked on the model. Give this or `reference`, not both." `` |
| ` /properties/reference ` | **Not present** | `` {"default": null, "description": "A rim as the sheet names it (`drawing.scene`'s automatic marks) or as inspect returns an\nexclusion. Give this or `edge`, not both."} `` |
| ` /properties/view/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /required ` | ` ["view", "edge"] ` | ` ["view"] ` |

Native metadata comparison only; runtime compatibility is not verified.
