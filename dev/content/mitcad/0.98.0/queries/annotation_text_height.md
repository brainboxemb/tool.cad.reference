{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "annotation_text_height",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/annotation_text_height.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/annotation_text_height.json)

Annotations' look: text height, Auto colour and placement \> \`annotation\_text\_height\`

## Upstream example (not replay-verified)

```json
{
  "query": "annotation_text_height"
}
```

## Native reference text

Annotations' look: text height, Auto colour and placement > `annotation_text_height`

| Query | Fields | Result |
|---|---|---|
| `annotation_text_height` | none | `{"text_height"` (the one set, `null` for the automatic one)`, "in_use"` (mm), `"automatic"` (the one the size gives), `"series": [2.5, 3.5, 5.0, 7.0, 10.0]}` |

# Drawing annotations

Each command and query of this topic has one entry, a heading with its
name: [`add_annotation`](#add_annotation), [`edit_annotation`](#edit_annotation),
[`delete_annotation`](#delete_annotation), [`annotations`](#annotations-1),
[`next_datum_letter`](#next_datum_letter),
[`geometric_characteristics`](#geometric_characteristics),
[`set_annotation_text_height`](#set_annotation_text_height),
[`annotation_text_height`](#annotation_text_height) (the model's
annotations); [`add_drawing_annotation`](#add_drawing_annotation),
[`edit_drawing_annotation`](#edit_drawing_annotation),
[`delete_drawing_annotation`](#delete_drawing_annotation),
[`propose_drawing_welds`](#propose_drawing_welds),
[`drawing_pick`](#drawing_pick), [`drawing_snap`](#drawing_snap),
[`drawing`](#drawing) (a drawing's annotations, picks and sheets);
[`edit_drawing_sheet`](#edit_drawing_sheet),
[`edit_drawing_title_block`](#edit_drawing_title_block) (sheets and title
blocks); [`sheet_metal_list`](#sheet_metal_list). The sections before
the entries say what the entries share: the annotations' fields, the
picks on a drawing's views, the annotation types and how they are drawn.

### Annotations' look: text height, Auto colour and placement > `set_annotation_text_height`

The design file keeps a height set as `annotation_text_height`.
