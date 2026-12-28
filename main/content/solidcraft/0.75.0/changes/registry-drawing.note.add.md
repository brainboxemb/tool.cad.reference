{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.note.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.note.add.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.note.add.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"anchor: {sheet: id or name}, {view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority)}, {edge: {view, edge}} or {corner: {view, corner}} (an edge or a corner as drawing.dimension.add takes it; its leader ends there); at: [x, y] on paper in mm, from the sheet's lower-left corner or the view's centre; content: text, or [{text} or {field: {source: component|drawing|sheet|revision, key, format?}}]; cap_mm?: 0.5..100, its text height; wrap_mm?: 1..5000, the width on paper its lines wrap to, broken between words (a word wider than it stands alone; its own line breaks stay; default: none, each line as long as its text); align?: left (default: the text starts at `at`), centre (the text is centred on `at`) or right (the text ends at `at`), each line of several standing the same way; at_edge?: middle (default) or picked, where an edge anchor's leader ends: on the edge's middle, or at its `point`, kept as a part of the edge's length; branches?: [{edge} or {corner}], more leaders of a note on a view, 16 leaders in all, its anchor's included → what drawing.note.inspect answers for it. Saved by name, never the point picked; an edge or a corner on a part its view doesn't draw is refused. One undo step; no model is evaluated."
```

**0.75.0**

```json
"anchor: {sheet: id or name}, {view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority)}, {edge: {view, edge}} or {corner: {view, corner}} (an edge or a corner as drawing.dimension.add takes it; its leader ends there), or {centre: {view, centre: {mark}, {line}, {line_end: {line, end: a or b}} or {circle}}} (a centre annotation of the view by id; its leader ends on the mark's or circle's centre, the line's own end, or the line's middle); at: [x, y] on paper in mm, from the sheet's lower-left corner or the view's centre; content: text, or [{text} or {field: {source: component|drawing|sheet|revision, key, format?}}]; cap_mm?: 0.5..100, its text height; wrap_mm?: 1..5000, the width on paper its lines wrap to, broken between words (a word wider than it stands alone; its own line breaks stay; default: none, each line as long as its text); align?: left (default: the text starts at `at`), centre (the text is centred on `at`) or right (the text ends at `at`), each line of several standing the same way; at_edge?: middle (default) or picked, where an edge anchor's leader ends: on the edge's middle, or at its `point`, kept as a part of the edge's length; branches?: [{edge}, {corner} or {centre: a centre annotation as the anchor names one}], more leaders of a note on a view, 16 leaders in all, its anchor's included → what drawing.note.inspect answers for it. Saved by name, never the point picked; an edge or a corner on a part its view doesn't draw is refused. One undo step; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
