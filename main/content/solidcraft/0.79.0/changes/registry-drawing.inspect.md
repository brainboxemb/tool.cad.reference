{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"→ {id, name, profile (the effective drafting profile, or null if unreadable), profile_differs_from_library: {saved_version, library_version} or null, profile_note: why the saved profile is unreadable, or null, units, projection, updates: automatic or deferred, language, font, line_group, tangent_edges: hide or show (what its views follow unless one chooses), length_format: \"decimal\" or {fractional_inch: {denominator}}, alternate_unit: {unit, decimals, place} or null, dates: how its revision dates show, as drawing.set takes it, view_letters: {reuse, given} (whether a deleted view's letter is given again, and how many letters have been given), font_note: why its text is set in the built-in font instead (the font isn't on this computer, or can't be set on paper), or null, font_fallbacks: which font set each script of its title blocks' text that the drawing's font lacks, as lines such as \"Kana set in BIZ UDPGothic\", properties, sources: [{id, path?: another design's file, as this design's file keeps it; none for the design itself}], sheets: [{id, name, size_mm, orientation, margins: {left_mm, right_mm, top_mm, bottom_mm} and filing_margin (both null without a border), title_block (its definition, or null), title_block_cells: [{name, text, value?, notes?}] (each text cell as the sheet shows it, a cell that shows a logo, its `image` in `title_block`, left out: its fields' values, nothing for one with none, or the text typed over it with the value it hides as `value`; `notes` are what doesn't fit on paper, each {fit: chars (with count and max), height or width}, shown whole, or {refused: why} for a label or value the drawing's font can't set, left off the sheet), title_block_overrides ({cell: the text typed over it, or {message: id} for a built-in template's words, as the title block's labels}), dpi, line_group (its own, or null for the drawing's), terminator (how its dimension lines and leaders end, or null for a filled arrow), documents, excluded, views: [{id, kind: base|projected|section, parent?, side?, label, dimensions: [ids], balloons: [ids], notes: [ids]}], base views by id, each followed by those projected or cut from it, notes: [ids] (on the sheet itself), tables, images, revision_tags: [ids], each list by id, gdt: {frames: [{id, view, text?: as ⌖ | ⌀0.1Ⓜ | A | B, none while its standard or pick refuses it}], datums: [{id, view, letters}]}, the feature control frames and datum features in its views, by id (drawing.gdt.frame.inspect and drawing.gdt.datum.inspect say what each controls and where it sits): what the sheet shows, as the Browser lists it}], symbols: [{id, name, prompts: [keys]}], placed_symbols: [each as saved: {id, symbol, anchor, at, scale, angle in radians, answers?}], revisions: {rows: [{row, revision, description, designer, checker, date, hidden}], the oldest first (the newest is the drawing's revision), next: the revision a new row gets}}. Read-only."
```

**0.79.0**

```json
"→ {id, name, profile (the effective drafting profile, or null if unreadable), profile_differs_from_library: {saved_version, library_version} or null, profile_note: why the saved profile is unreadable, or null, units, projection, updates: automatic or deferred, language, font, line_group, line_weights: {layer: mm} (the layers it sets; the rest are the line group's), tangent_edges: hide or show (what its views follow unless one chooses), length_format: \"decimal\" or {fractional_inch: {denominator}}, show_units: whether its dimensions write the unit after a length, alternate_unit: {unit, decimals, place} or null, dates: how its revision dates show, as drawing.set takes it, view_letters: {reuse, given} (whether a deleted view's letter is given again, and how many letters have been given), font_note: why its text is set in the built-in font instead (the font isn't on this computer, or can't be set on paper), or null, font_fallbacks: which font set each script of its title blocks' text that the drawing's font lacks, as lines such as \"Kana set in BIZ UDPGothic\", properties, sources: [{id, path?: another design's file, as this design's file keeps it; none for the design itself}], sheets: [{id, name, size_mm, orientation, margins: {left_mm, right_mm, top_mm, bottom_mm} and filing_margin (both null without a border), title_block (its definition, or null), title_block_cells: [{name, text, value?, notes?}] (each text cell as the sheet shows it, a cell that shows a logo, its `image` in `title_block`, left out: its fields' values, nothing for one with none, or the text typed over it with the value it hides as `value`; `notes` are what doesn't fit on paper, each {fit: chars (with count and max), height or width}, shown whole, or {refused: why} for a label or value the drawing's font can't set, left off the sheet), title_block_overrides ({cell: the text typed over it, or {message: id} for a built-in template's words, as the title block's labels}), dpi, line_group (its own, or null for the drawing's), line_weights (its own, over the drawing's), terminator (how its dimension lines and leaders end, or null for a filled arrow), documents, excluded, views: [{id, kind: base|projected|section, parent?, side?, label, dimensions: [ids], balloons: [ids], notes: [ids]}], base views by id, each followed by those projected or cut from it, notes: [ids] (on the sheet itself), tables, images, revision_tags: [ids], each list by id, gdt: {frames: [{id, view, text?: as ⌖ | ⌀0.1Ⓜ | A | B, none while its standard or pick refuses it}], datums: [{id, view, letters}]}, the feature control frames and datum features in its views, by id (drawing.gdt.frame.inspect and drawing.gdt.datum.inspect say what each controls and where it sits): what the sheet shows, as the Browser lists it}], symbols: [{id, name, prompts: [keys]}], placed_symbols: [each as saved: {id, symbol, anchor, at, scale, angle in radians, answers?}], revisions: {rows: [{row, revision, description, designer, checker, date, hidden}], the oldest first (the newest is the drawing's revision), next: the revision a new row gets}}. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
