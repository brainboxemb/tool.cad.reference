{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_style.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.center_style.set.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_style.set.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.center_style.set",
  "label": "Set Center Mark Style",
  "panel": "",
  "params": "extension_mm?: how far automatic centre marks and lines run past their circle or ends, on paper, and where the Center Mark and Center Line tools start; gap_mm?: the gap between a centre mark's small cross and its arms (0: one stroke each way through the centre); mark_mm?: the small cross's size end to end, drawn once there is a gap; break_mm?: the break each side of a dimension's line or text that a centre mark or line crosses. Each 0 to 5000 mm; one left out keeps its value. breaks?: text_and_lines (the default) or text, where a centre mark or line runs on through a dimension's lines; break_at_text?: true to break them at every other annotation that carries text too: notes, balloons, GD&T frames and datum boxes, view labels, detail and section letters, placed symbols' text and revision tags, not tables (default false). pitch_text?: the text a new pitch circle dimension starts with, {value} being its number (null: the default, {value} PCD); placed ones keep their own → {style: {extension_mm, gap_mm, mark_mm, break_mm, breaks, break_at_text, pitch_text}, own: whether the drawing keeps a style of its own (false: the default, saved as nothing), changed: [lengths, breaks, break_at_text and pitch_text]}. A manual mark or line keeps its own overshoot. With nothing given it changes nothing and answers the style. One undo step if changed.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
