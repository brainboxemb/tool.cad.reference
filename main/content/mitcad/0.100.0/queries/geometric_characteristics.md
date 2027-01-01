{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "geometric_characteristics",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/geometric_characteristics.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/geometric_characteristics.json)

Annotations \> \`geometric\_characteristics\`

## Upstream example (not replay-verified)

```json
{
  "query": "geometric_characteristics"
}
```

## Native reference text

Annotations > `geometric_characteristics`

| Query | Fields | Result |
|---|---|---|
| `geometric_characteristics` | none | the characteristics in the order of [Datums and feature control frames](#datums-and-feature-control-frames), each with its rules, for an editor of frames |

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
