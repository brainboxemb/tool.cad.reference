{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "next_datum_letter",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/next_datum_letter.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/next_datum_letter.json)

Annotations \> \`next\_datum\_letter\`

## Upstream example (not replay-verified)

```json
{
  "query": "next_datum_letter"
}
```

## Native reference text

Annotations > `next_datum_letter`

| Query | Fields | Result |
|---|---|---|
| `next_datum_letter` | none | `{"letter": "C"}`: the letter a new datum label takes when none is given; refused with `every datum letter is in use` when none is left |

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

## Annotations on drawing views

**Datum letters** are one set for the model and its drawings: a datum
label of a drawing takes the first letter that neither the model's nor
any drawing's datum labels have and no frame refers to (the model's
[`next_datum_letter`](#next_datum_letter), which counts the drawings'
too), and a letter in use anywhere is refused (`datum A exists: DatumA`,
`datum B exists: a datum label of Drawing1`), in the model as on a
drawing. An edit that keeps an annotation's letter is no new claim (a file
where two drawings share a letter edits as it is). A copy of a component
(Paste New, Insert Component as a copy) gives its drawings' datum labels
the next free letters where theirs are in use in the design, and their
frames refer to the new letters. A datum's new letter reaches every frame
that refers to its old one, in the same undo step: a model datum's
(`edit_annotation` with `letter`) the model's frames and every
drawing's, a drawing datum's (`edit_drawing_annotation` with `letter`)
its own drawing's frames, the other drawings' and the model's. A frame,
of the model or of a drawing, warns of a datum no label has only when
neither the model nor any drawing has that label.
