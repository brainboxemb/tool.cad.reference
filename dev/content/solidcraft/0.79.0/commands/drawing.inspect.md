{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.inspect.json)

Inspect Drawing

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | → \{id, name, profile (the effective drafting profile, or null if unreadable), profile\_differs\_from\_library: \{saved\_version, library\_version\} or null, profile\_note: why the saved profile is unreadable, or null, units, projection, updates: automatic or deferred, language, font, line\_group, line\_weights: \{layer: mm\} (the layers it sets; the rest are the line group's), tangent\_edges: hide or show (what its views follow unless one chooses), length\_format: "decimal" or \{fractional\_inch: \{denominator\}\}, show\_units: whether its dimensions write the unit after a length, alternate\_unit: \{unit, decimals, place\} or null, dates: how its revision dates show, as drawing.set takes it, view\_letters: \{reuse, given\} (whether a deleted view's letter is given again, and how many letters have been given), font\_note: why its text is set in the built-in font instead (the font isn't on this computer, or can't be set on paper), or null, font\_fallbacks: which font set each script of its title blocks' text that the drawing's font lacks, as lines such as "Kana set in BIZ UDPGothic", properties, sources: \[\{id, path?: another design's file, as this design's file keeps it; none for the design itself\}\], sheets: \[\{id, name, size\_mm, orientation, margins: \{left\_mm, right\_mm, top\_mm, bottom\_mm\} and filing\_margin (both null without a border), title\_block (its definition, or null), title\_block\_cells: \[\{name, text, value?, notes?\}\] (each text cell as the sheet shows it, a cell that shows a logo, its \`image\` in \`title\_block\`, left out: its fields' values, nothing for one with none, or the text typed over it with the value it hides as \`value\`; \`notes\` are what doesn't fit on paper, each \{fit: chars (with count and max), height or width\}, shown whole, or \{refused: why\} for a label or value the drawing's font can't set, left off the sheet), title\_block\_overrides (\{cell: the text typed over it, or \{message: id\} for a built-in template's words, as the title block's labels\}), dpi, line\_group (its own, or null for the drawing's), line\_weights (its own, over the drawing's), terminator (how its dimension lines and leaders end, or null for a filled arrow), documents, excluded, views: \[\{id, kind: base\|projected\|section, parent?, side?, label, dimensions: \[ids\], balloons: \[ids\], notes: \[ids\]\}\], base views by id, each followed by those projected or cut from it, notes: \[ids\] (on the sheet itself), tables, images, revision\_tags: \[ids\], each list by id, gdt: \{frames: \[\{id, view, text?: as ⌖ \| ⌀0.1Ⓜ \| A \| B, none while its standard or pick refuses it\}\], datums: \[\{id, view, letters\}\]\}, the feature control frames and datum features in its views, by id (drawing.gdt.frame.inspect and drawing.gdt.datum.inspect say what each controls and where it sits): what the sheet shows, as the Browser lists it\}\], symbols: \[\{id, name, prompts: \[keys\]\}\], placed\_symbols: \[each as saved: \{id, symbol, anchor, at, scale, angle in radians, answers?\}\], revisions: \{rows: \[\{row, revision, description, designer, checker, date, hidden\}\], the oldest first (the newest is the drawing's revision), next: the revision a new row gets\}\}. Read-only. |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
→ {id, name, profile (the effective drafting profile, or null if unreadable), profile_differs_from_library: {saved_version, library_version} or null, profile_note: why the saved profile is unreadable, or null, units, projection, updates: automatic or deferred, language, font, line_group, line_weights: {layer: mm} (the layers it sets; the rest are the line group's), tangent_edges: hide or show (what its views follow unless one chooses), length_format: "decimal" or {fractional_inch: {denominator}}, show_units: whether its dimensions write the unit after a length, alternate_unit: {unit, decimals, place} or null, dates: how its revision dates show, as drawing.set takes it, view_letters: {reuse, given} (whether a deleted view's letter is given again, and how many letters have been given), font_note: why its text is set in the built-in font instead (the font isn't on this computer, or can't be set on paper), or null, font_fallbacks: which font set each script of its title blocks' text that the drawing's font lacks, as lines such as "Kana set in BIZ UDPGothic", properties, sources: [{id, path?: another design's file, as this design's file keeps it; none for the design itself}], sheets: [{id, name, size_mm, orientation, margins: {left_mm, right_mm, top_mm, bottom_mm} and filing_margin (both null without a border), title_block (its definition, or null), title_block_cells: [{name, text, value?, notes?}] (each text cell as the sheet shows it, a cell that shows a logo, its `image` in `title_block`, left out: its fields' values, nothing for one with none, or the text typed over it with the value it hides as `value`; `notes` are what doesn't fit on paper, each {fit: chars (with count and max), height or width}, shown whole, or {refused: why} for a label or value the drawing's font can't set, left off the sheet), title_block_overrides ({cell: the text typed over it, or {message: id} for a built-in template's words, as the title block's labels}), dpi, line_group (its own, or null for the drawing's), line_weights (its own, over the drawing's), terminator (how its dimension lines and leaders end, or null for a filled arrow), documents, excluded, views: [{id, kind: base|projected|section, parent?, side?, label, dimensions: [ids], balloons: [ids], notes: [ids]}], base views by id, each followed by those projected or cut from it, notes: [ids] (on the sheet itself), tables, images, revision_tags: [ids], each list by id, gdt: {frames: [{id, view, text?: as ⌖ | ⌀0.1Ⓜ | A | B, none while its standard or pick refuses it}], datums: [{id, view, letters}]}, the feature control frames and datum features in its views, by id (drawing.gdt.frame.inspect and drawing.gdt.datum.inspect say what each controls and where it sits): what the sheet shows, as the Browser lists it}], symbols: [{id, name, prompts: [keys]}], placed_symbols: [each as saved: {id, symbol, anchor, at, scale, angle in radians, answers?}], revisions: {rows: [{row, revision, description, designer, checker, date, hidden}], the oldest first (the newest is the drawing's revision), next: the revision a new row gets}}. Read-only.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.inspect",
  "label": "Inspect Drawing",
  "panel": "",
  "params": "→ {id, name, profile (the effective drafting profile, or null if unreadable), profile_differs_from_library: {saved_version, library_version} or null, profile_note: why the saved profile is unreadable, or null, units, projection, updates: automatic or deferred, language, font, line_group, line_weights: {layer: mm} (the layers it sets; the rest are the line group's), tangent_edges: hide or show (what its views follow unless one chooses), length_format: \"decimal\" or {fractional_inch: {denominator}}, show_units: whether its dimensions write the unit after a length, alternate_unit: {unit, decimals, place} or null, dates: how its revision dates show, as drawing.set takes it, view_letters: {reuse, given} (whether a deleted view's letter is given again, and how many letters have been given), font_note: why its text is set in the built-in font instead (the font isn't on this computer, or can't be set on paper), or null, font_fallbacks: which font set each script of its title blocks' text that the drawing's font lacks, as lines such as \"Kana set in BIZ UDPGothic\", properties, sources: [{id, path?: another design's file, as this design's file keeps it; none for the design itself}], sheets: [{id, name, size_mm, orientation, margins: {left_mm, right_mm, top_mm, bottom_mm} and filing_margin (both null without a border), title_block (its definition, or null), title_block_cells: [{name, text, value?, notes?}] (each text cell as the sheet shows it, a cell that shows a logo, its `image` in `title_block`, left out: its fields' values, nothing for one with none, or the text typed over it with the value it hides as `value`; `notes` are what doesn't fit on paper, each {fit: chars (with count and max), height or width}, shown whole, or {refused: why} for a label or value the drawing's font can't set, left off the sheet), title_block_overrides ({cell: the text typed over it, or {message: id} for a built-in template's words, as the title block's labels}), dpi, line_group (its own, or null for the drawing's), line_weights (its own, over the drawing's), terminator (how its dimension lines and leaders end, or null for a filled arrow), documents, excluded, views: [{id, kind: base|projected|section, parent?, side?, label, dimensions: [ids], balloons: [ids], notes: [ids]}], base views by id, each followed by those projected or cut from it, notes: [ids] (on the sheet itself), tables, images, revision_tags: [ids], each list by id, gdt: {frames: [{id, view, text?: as ⌖ | ⌀0.1Ⓜ | A | B, none while its standard or pick refuses it}], datums: [{id, view, letters}]}, the feature control frames and datum features in its views, by id (drawing.gdt.frame.inspect and drawing.gdt.datum.inspect say what each controls and where it sits): what the sheet shows, as the Browser lists it}], symbols: [{id, name, prompts: [keys]}], placed_symbols: [each as saved: {id, symbol, anchor, at, scale, angle in radians, answers?}], revisions: {rows: [{row, revision, description, designer, checker, date, hidden}], the oldest first (the newest is the drawing's revision), next: the revision a new row gets}}. Read-only.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
