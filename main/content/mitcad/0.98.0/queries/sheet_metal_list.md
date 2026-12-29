{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "sheet_metal_list",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/sheet_metal_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/sheet_metal_list.json)

Bills of Materials \> \`sheet\_metal\_list\`

## Native reference text

Bills of Materials > `sheet_metal_list`

| Query | Fields | Result |
|---|---|---|
| `sheet_metal_list` | none | `rows`: every sheet-metal body at the marker whose component the design places, in the order of the bodies' ids |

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

## Bills of Materials

What a component is and how it enters a Bill of Materials, as the
`parts_list` query ([Purchased items of a
design](linked-designs.md#purchased-items-of-a-design)) and a
drawing's [parts list](#tables-on-drawing-views) take it, and the list of
sheet-metal parts ([`sheet_metal_list`](#sheet_metal_list))
(`core/model/src/document/bom_kind.rs`, `document/bom_structure.rs`,
`document/bom.rs`, `document/properties.rs`, `api/libraries.rs`,
`api/drawing_tables.rs`, `api/cut_sheets.rs`).

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet part"]},
 {"query": "sheet_metal_list"},
 {"cmd": "add_cut_sheet", "flat": true,
  "bodies": [{"body": "F3.b0", "count": 1}, {"body": "F6.b0", "count": 2}]}]
```

The application's Bill of Materials window has the kind and structure
filters, the views, Group identical parts and a Sheet Metal tab
([app/COMMANDS.md](../../../../app/COMMANDS.md), *Cut List and Bill of
Materials kinds*, *BOM Structure and the Bill of Materials' views*).
Tests: `core/model-tests/sheet/src/bom_kind_tests.rs` (the kinds of
sheet-metal, imported, solid, mixed and subassembly components, as the
property, the rows and a search; the BOM Structure's default, an override,
a value refused, the filters; the Sheet Metal list of a two-part assembly,
one part placed twice; a cut sheet with two flat patterns, one seen from
its back, writing their developed outlines to DXF and SVG, a solid refused
and parts whose body is gone warned of),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal and a library cap Purchased, the user's choice over the library's),
`core/model-tests/drawing/src/bom_structure_tests.rs` (a small assembly
with one component of each structure: the structured and parts-only
views' rows, quantities, numbers, masses and totals, a structure changed;
a drawing's parts list at both levels and its balloons),
`core/model-tests/build-frames/src/bom_group_view_tests.rs` (four placed
library profiles, three equal, and an equal one made by hand: five rows in
the parts-only view, two grouped; the structured view combining siblings
only; a Reference kept apart), `core/model-tests/assembly/src/bom_edit_3538_tests.rs`,
`core/model-tests/links/src/bom_supplier_3538_tests.rs`,
`tools/ui-bom-kinds-test.sh`, `app.ui-windows-bom-kinds`,
`tools/ui-bom-structure-test.sh`, `app.ui-windows-bom-structure` (the
shared `tools/ui-scripts/bom-structure.mitcad-ui`: a subassembly set to
Inseparable, Phantom and Reference and both views changing, Group
identical parts in Parts only and Structured), `tools/ui-bom-edit-test.sh`.

### Panelize > Panelize's Sheet Parts

A [Panelize](#panelize) with `sheet_parts: true` makes each panel a sheet
part of one panel, so that it is listed with its dimensions in the
`sheet_metal_list` query (the Bill of Materials' Sheet Parts tab), goes
onto cut sheets with `add_cut_sheet`'s `flat` and is nested like any other
sheet part. Left out it is false: the Panelize makes plain bodies. The
Panelize panel of the app has it on for a new Panelize.
