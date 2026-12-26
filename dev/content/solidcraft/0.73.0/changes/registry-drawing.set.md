{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.set.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.set.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"name?, language?: a BCP 47 tag, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. One undo step."
```

**0.73.0**

```json
"name?, profile?: a built-in drafting profile id or complete profile record, copied to this drawing and used to format its dimensions. language?: a BCP 47 tag, units?: \"follow_model\" or one length unit such as \"mm\", projection?: first or third (angle), which every projected view follows, updates?: automatic, or deferred: its views follow a changed model only on drawing.update, font?: the font family its text is set in, by name, never a file (\"\": the built-in font). text_height?: the height its dimension texts are set at, in millimetres, 1 to 50 (default: 3.5); a dimension may still set a height of its own. line_group?: the ISO 128 line group its lines are drawn in, by its wide line: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2; a sheet or a view may choose another. tangent_edges?: hide or show, whether its views draw edges where faces meet smoothly (a view's own choice wins). revision_numbering?: {start: 0 or 1}, the number new revisions count from: rows already there stay as typed. view_letters_reuse?: whether a deleted view's letter is given again (true, the default) or never (false). length_format?: how a dimension writes a length: decimal (the default), or fractional_inch, as 1 3/8 where the drawing's unit is the inch; fraction_denominator?: 2, 4, 8, 16 (the default), 32 or 64, what fractional_inch rounds to. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
