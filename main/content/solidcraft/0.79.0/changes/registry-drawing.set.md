{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.set.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.set.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"name?, profile?: a built-in drafting profile id or complete profile record, copied to this drawing and used to format its dimensions. language?: a BCP 47 tag; a drawing saved before the words SolidCraft gives a sheet followed it prints them as it did until its language or profile is set, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: 3.5); a dimension may still set a height of its own. line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. alternate_unit?: the second unit its dimensions' lengths show (#22084): {unit: a length unit such as in or mm, decimals: 0 to 8, place: brackets (after the first value, as 25 [0.984 in]) or below (on a line under it)}, or null for none (the default). dates?: how its revision dates show: iso (2026-12-21, what a new drawing has), day_month_year_slash (21/12/2026), month_day_year_slash (12/21/2026) or day_month_year_dot (21.12.2026), a day typed in that format stored as ISO and other text as typed; or computer, what a drawing saved before formats has: every date as typed, those the app fills in written as the computer's region writes them. One undo step."
```

**0.79.0**

```json
"name?, profile?: a built-in drafting profile id or complete profile record, copied to this drawing and used to format its dimensions. language?: a BCP 47 tag; a drawing saved before the words SolidCraft gives a sheet followed it prints them as it did until its language or profile is set, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: 3.5); a dimension may still set a height of its own. line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. line_weights?: {layer: width or null}, merged into the ones it has, a width for any of its layers of lines (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline: the outline of the material a section cuts, drawn only with a weight of its own, sketch) drawn instead of the line group's: a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\"; null for a layer follows the line group again, null for the whole object clears them all; a sheet may set its own. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. show_units?: whether a dimension writes the unit after its length, as 80 mm or 3 1/8 in (default: false); after a tolerance, before a fit, and with the number where its own text says {value}; angles keep their degree sign. alternate_unit?: the second unit its dimensions' lengths show (#22084): {unit: a length unit such as in or mm, decimals: 0 to 8, place: brackets (after the first value, as 25 [0.984 in]) or below (on a line under it)}, or null for none (the default). dates?: how its revision dates show: iso (2026-12-21, what a new drawing has), day_month_year_slash (21/12/2026), month_day_year_slash (12/21/2026) or day_month_year_dot (21.12.2026), a day typed in that format stored as ISO and other text as typed; or computer, what a drawing saved before formats has: every date as typed, those the app fills in written as the computer's region writes them. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
