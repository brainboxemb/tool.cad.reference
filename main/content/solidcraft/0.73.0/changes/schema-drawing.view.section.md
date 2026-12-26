{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.view.section — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.view.section.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.section.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /$defs/SectionKind/description ` | ` "full: one straight cut (the only kind supported so far); half, offset and aligned are refused as not supported yet." ` | ` "full: one straight cut; half: a cut to the middle that turns away from its arrows; offset: a stepped cut; aligned is refused as not supported yet." ` |
| ` /properties/line/description ` | **Not present** | `` "The cutting line on the parent's plane, in model millimetres from its origin (give this or\n`line_mm`)." `` |
| ` /properties/line_mm ` | **Not present** | `` {"$ref": "#/$defs/CuttingLineParam", "description": "The same line as drawn across the parent on its sheet, its points in paper millimetres (give\nthis or `line`)."} `` |
| ` /properties/parent/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /required ` | ` ["parent", "line"] ` | ` ["parent"] ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/warnings ` | **Not present** | ` {"description": "A projected view lined up on the other side of its parent than the one asked for, or a flat pattern\nview whose perforations have more holes than a sheet draws.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
