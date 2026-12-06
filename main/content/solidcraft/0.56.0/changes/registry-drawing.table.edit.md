{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.table.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.table.edit.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.table.edit.md)

[Current command](../commands/drawing.table.edit.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides as a drawing saves them → as drawing.table.add. One undo step, none when nothing changes."
```

**0.56.0**

```json
"table: its id; set: {sheet?, list?: {component?, levels?, group_by?, group_children?, show_purchased_contents?, press_in_hardware?: a row for each kind of press-in hardware, true on a new list, mass?: {unit: g|kg|lb, decimals}}, columns?, heading?: top|bottom, row_height_mm?, cap_mm?, filter?, overrides?, place?: {anchor: {corner, offset_mm?}} or {at: [x, y]}}, columns, filter ({only?, ballooned?: sheet|drawing: only the rows a balloon there reads, text?}) and overrides as a drawing saves them → as drawing.table.add. One undo step, none when nothing changes."
```

Native metadata comparison only; runtime compatibility is not verified.
