{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.sheet.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.sheet.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.sheet.add.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"after?: a sheet (id or name; default the last); name?; size?: {standard: a3} or {custom: {sides_mm: [w, h]}}; orientation?: landscape|portrait; title_block?: a definition, \"built-in\" or null; dpi?: 25..2400; scale?: \"paper:model\" its views follow, or null for none; line_group?: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2, or null for the drawing's; terminator?: how its dimension lines and leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow (each defaulting to the sheet it follows); documents?: {source: id, component: id (0 the design)}; excluded?: {count?, print?}; title_block_overrides?: {cell: text} (none of these unless given) → sheet: the new sheet's id, sheets. One undo step."
```

**0.79.0**

```json
"after?: a sheet (id or name; default the last); name?; size?: {standard: a3} or {custom: {sides_mm: [w, h]}}; orientation?: landscape|portrait; title_block?: a definition, \"built-in\" or null; dpi?: 25..2400; scale?: \"paper:model\" its views follow, or null for none; line_group?: 0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2, or null for the drawing's; line_weights?: {layer: width or null}, its own over the drawing's; terminator?: how its dimension lines and leaders end, filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for filled_arrow (each defaulting to the sheet it follows); documents?: {source: id, component: id (0 the design)}; excluded?: {count?, print?}; title_block_overrides?: {cell: text} (none of these unless given) → sheet: the new sheet's id, sheets. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
