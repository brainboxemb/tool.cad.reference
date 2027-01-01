{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.table.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.table.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.table.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, press_in_hardware?: a row for each kind of press-in hardware, true on a new list, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides ([{row, column, text}]: row, a row's key or its part number, saved as the key) as a drawing saves them → as drawing.table.add, warnings naming any override that names no row. One undo step, none when nothing changes."
```

**0.79.0**

```json
"table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, press_in_hardware?: a row for each kind of press-in hardware, true on a new list, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, padding_horizontal_mm? and padding_vertical_mm?: from a cell's text to its lines, 1 on a new table, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides ([{row, column, text}]: row, a row's key or its part number, saved as the key) as a drawing saves them → as drawing.table.add, warnings naming any override that names no row. One undo step, none when nothing changes."
```

Native metadata comparison only; runtime compatibility is not verified.
