{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.sheet.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.sheet.set.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.set.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"sheet: id or name; name?, size?, orientation?, margins?: {left_mm?, right_mm?, top_mm?, bottom_mm?} on an existing border; filing_margin?: true for a 20 mm left margin or false to use the saved left margin; title_block?: a definition, \"built-in\" or \"compact\" (the built-in block's older 49 mm form, without scale, type, status, language, revision, units and department; its general tolerances empty) or null (a new block keeps the overrides of the text cells it still has), dpi?, scale?: \"paper:model\" such as \"1:2\", which its views with no scale of their own draw at, or null for none (each view then keeps the scale it had as its own), line_group?: the ISO 128 line group its views are drawn in (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), or null for the drawing's; terminator?: how its dimension lines, leaders and balloons' leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow, what every drawing had before; documents?: {source: id, component: id (0 the design)} or null; excluded?: {count?, print?}; title_block_overrides?: {cell: text, shown in place of its value, or null to drop it} or null to drop them all → the drawing's sheets, and after a change of paper, border margins, title block or scale `outside`: the sheet's views, and those the scale redraws on other sheets, whose boundary leaves its drawing space or lies over its title block (none is moved), and after a new title block `lost`: the cells whose typed text it drops. One undo step, none when nothing changes."
```

**0.79.0**

```json
"sheet: id or name; name?, size?, orientation?, margins?: {left_mm?, right_mm?, top_mm?, bottom_mm?} on an existing border; filing_margin?: true for a 20 mm left margin or false to use the saved left margin; title_block?: a definition, \"built-in\" or \"compact\" (the built-in block's older 49 mm form, without scale, type, status, language, revision, units and department; its general tolerances empty) or null (a new block keeps the overrides of the text cells it still has), dpi?, scale?: \"paper:model\" such as \"1:2\", which its views with no scale of their own draw at, or null for none (each view then keeps the scale it had as its own), line_group?: the ISO 128 line group its views are drawn in (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), or null for the drawing's; line_weights?: {layer: width in mm, text such as \"0.014 in\", or null}, merged into its own (a layer it doesn't set follows the drawing's), or null to drop them all; terminator?: how its dimension lines, leaders and balloons' leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow, what every drawing had before; documents?: {source: id, component: id (0 the design)} or null; excluded?: {count?, print?}; title_block_overrides?: {cell: text, shown in place of its value, or null to drop it} or null to drop them all → the drawing's sheets, and after a change of paper, border margins, title block or scale `outside`: the sheet's views, and those the scale redraws on other sheets, whose boundary leaves its drawing space or lies over its title block (none is moved), and after a new title block `lost`: the cells whose typed text it drops. One undo step, none when nothing changes."
```

Native metadata comparison only; runtime compatibility is not verified.
