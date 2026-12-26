{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.parts_list.renumber — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.parts_list.renumber.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.parts_list.renumber.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` disabled_reason ` | ` "not supported yet (issue #3874)" ` | ` "open a drawing first (drawing.open, or drawing.create)" ` |
| ` icon ` | ` "drawing_parts_renumber" ` | ` "bom" ` |
| ` panel ` | ` "ASSEMBLY" ` | ` "" ` |
| ` params ` | See value pair 4 | See value pair 4 |
| ` planned ` | ` "3874" ` | **Not present** |
| ` ribbon ` | **Not present** | ` [{"group": "Assembly", "in_menu": true, "label": "Renumber", "tab": "Parts & Tables"}] ` |
| ` tab ` | ` "DRAWING PARTS" ` | ` "" ` |

#### Value pair 4: ` params `

**0.61.0**

```json
""
```

**0.73.0**

```json
"table?: a parts list's id (default: the sheet's only parts list when `sheet` is given, else the drawing's only one; with several, give one); sheet?: id or name; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: item (default: the order the list shows, closing the gaps) | list (by part number). Numbers the rows of the list's view as assembly.bom.renumber does: each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. The numbers are the design's, so every parts list of that view and every balloon that reads one shows them, on every sheet. A list of a linked design is refused. One undo step of the drawing, none when nothing changes; no model is evaluated → {table, component, levels, numbered, rows: as assembly.bom gives them, total_occurrences}"
```

Native metadata comparison only; runtime compatibility is not verified.
