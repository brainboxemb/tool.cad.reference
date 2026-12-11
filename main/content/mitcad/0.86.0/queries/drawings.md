{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "drawings",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/drawings.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/drawings.json)

The drawing book

## Native reference text

## The drawing book

A design keeps a **drawing book**: a print set of drawings that already
exist, of the design itself and of the designs it links (its linked
components' files; library parts are not offered), in the book's order,
with a title and an optional cover page. It keeps references, never
copies: each drawing by `source`, the linked design's file as its link
saves it (relative to the design's folder; left out for the design's own
drawing), and `drawing`, its id there, with `name`, its name when it was
chosen. Cut sheets are not offered. It is saved with the design
(`drawing_book`, when anything of it is set).

```json
{"cmd": "set_drawing_book", "title": "Project", "cover": true,
 "drawings": [{"source": "b.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"source": "a.mitcad", "drawing": "D1", "name": "Drawing1"},
              {"drawing": "D1"}]}
```

`set_drawing_book`: each field given replaces the book's (`drawings` all
of them, in their order; a design's own drawing without `name` takes its
name). One undo step, `Edit Drawing Book`, that recomputes nothing; a
book as it was is no step. Result: `changed`, `drawings` (the count). A
drawing listed twice, or a `source` that is empty, is refused. The
drawings are not looked up here: a linked file may be unreadable for now.

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its name now, or as kept when it is gone), `sheets` (now; 0 when it is gone), `source_index` (its source in `sources`; null when its design is no longer linked), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project, mitcad#929) or cannot be read |

A linked design's drawings are read from its file as it is now (read
only), so a drawing added, renamed or deleted there and saved shows in
the next answer.

`{"query": "drawing_book_sheets", "folder": "<folder>", "base": "…",
"title": "<the design's name>"}` writes every sheet of the book's drawings
as an SVG file into `folder` (made when missing), in the book's order and
each drawing's sheets in theirs, drawn as `export_drawing` draws them: the
design's own drawings on a copy of the design (`title`: their title where
they have none of their own), a linked design's on the design read from
its file and evaluated on a kernel of its own (its file's name as that
title). No design changes. Result: `title`, `cover`, `drawings` (as the
`drawing_book` query's, `sheets` the sheets written) and `files` (`file`,
`source`, `design`, `drawing`, `name`, `sheet` from 1). Refused while the
book is empty ("the drawing book has no drawing; choose its drawings
first") or names a drawing that cannot be printed ("the drawing book
cannot be printed: Drawing1 is no longer in b.mitcad").

Both queries read other designs' files (API class file IO); the command
is the model's own. The application's File › Drawing Book…
(`app/COMMANDS.md`, "Drawing book") shows the first query, sets the book
and prints the second's sheets with an optional cover page first.

Code: `core/model/src/document/drawing_book.rs` (`DrawingBook`,
`Document::set_drawing_book`, `drawing_book_sources`,
`drawing_book_entries`), `core/model-api/src/drawing_book.rs`,
`core/model/src/file/v2.rs` (`drawing_book`). Tests: `core.model`
(`core/model-tests/drawing/src/drawing_book_tests.rs`): the design and
each linked design once as sources, a linked design placed twice offered
once; same-named drawings of two designs chosen apart; the book an undo
step and read back from the design file; the sheets in the book's order,
the unchosen drawing left out, a sheet saved to a source in the next
print, the source files unchanged; a drawing deleted from its design and
an unreadable file named before printing and refused by the sheets.


## Hidden views and annotations, and the sheets' contents

**The sheets' contents.** The `drawings` query gives each sheet of a
drawing (not a cut sheet) `frame` and `title_block` (whether its
template draws them: true for the simple title block, the template's
`show_frame` and `show_title_block` otherwise; the title block editor's
Frame and Title block options set them, `edit_drawing_title_block`) and
`contents`: its views in their order (a parent before the views from
it), each `{"view", "type", "parent", "letter", "label", "hidden",
"annotations": [{"annotation", "type", "hidden"}]}`, worked out from the
definition alone (nothing is projected). `views` stays the count.

Tests: `core/model-tests/drawing-views/src/hidden_items_tests.rs` (mock
kernel: a hidden view's groups, dimension and section line gone, its
section drawn, no pick, the SVG without them, saved and read back hidden,
Undo and Show; a hidden section's line; a hidden dimension kept and
shown again, Undo and Redo, the refusals for a text note and a line; the
`drawings` query's contents and a Blank template's frame and block), and
the application's UI test of the Drawings card (`app/COMMANDS.md`).

## Moving a drawing sheet

A drawing's sheets are in an order of the user's: a sheet added later can
be moved to where it belongs. The order is the one the sheet tabs, the
Drawings card's sheet rows, the `drawing` and `drawings` queries, the
title blocks' sheet numbers (`1/3`) and `export_drawing` of all the
sheets (the PDF's pages, the numbered SVG and DXF files) follow.

## Export Drawing Pack

**`pack_items`** (`{"name": "<the design file's name>"}`), on a computed
design: what it offers a pack. The answer has `name`, `stem`,
`part_number` (the root's `Part number` property, or null), `units` (the
design's length unit, the DXF files') and `rows`: the design's first,
then each component that places bodies or has drawings, then each body.
A row has `row` (`design`, `component`, `body`), `name`, `stem`,
`part_number`, `component` (a component row's uid; a body's component),
`body` (a body row's uid) and its items:

| Field | Items |
|---|---|
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces (mitcad#3531), each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

## Out-of-date views

`out_of_date` is true while either list has a row. A view from one that
is out of date (projected, section, detail) adds `out_of_date_from`: the
id of the view whose subject it shows; its own omissions are that view's
and are not counted again. Each sheet adds `out_of_date_views`: the ids of
its views out of date whose warning is on and that are not hidden, for
its tab. The `drawings` query's sheets add the same `out_of_date_views`,
and their `contents` rows the same fields as the views, worked out from
the definitions and the design's placements without drawing a sheet. A
view of an occurrence follows it and has none of these.

### Drawing views oriented in their component, and linked drawing views > Linked drawing views

The `drawing` query lists it among its sheet's views with `type`
`"linked"`, `component`, `source`, `file` (the file it is followed to),
`source_drawing`, `source_view`, `label`, `place`, `own_scale`,
`hidden`, and on the drawn sheet `scale`, `scale_text`, `source_name`
(its drawing's name now), `source_kind`, `source_label`,
`source_sheet` (the sheet of its drawing that holds it), `box` and
`group` (`L<id>`: the id of every group it draws on the sheet), its
design's `warnings` about it. One that cannot be drawn (its design is no
longer linked or its file is not there, its drawing or view is gone, it
cannot be worked out) keeps its place with `error`, `broken` and a box
there to pick and delete it; the sheet's `warnings` say why. The
`drawings` query lists it in its sheet's `contents` as `type`
`"linked"`. With `cached` it is drawn from the projection cache only
(kept by the file's text, the drawing, the view and the scale).

## Drawings in the design

The `drawings` query lists the drawings: `drawing`, `name`, `component`,
`component_name`, `exported`, `sheets` (`name`, `size`, `views`: their
count). `exported` numbers the drawings `add_drawing` laid out from a
`layout`, in the order they were made (1, 2, …; 0 for the others): File ›
Export Drawing offers the highest one first and writes it as it is
(mitcad#725). A drawing is never laid out again: what was made on it by
hand stays.

## Cut sheets

A cut sheet (mitcad#853; `core/model/src/drawing/cut_sheet_def.rs`,
`core/model-drawing/src/cut_sheet.rs`, `api/cut_sheets.rs`) is a drawing
of its own kind in a Drawings folder: it collects flat parts at 1:1 on a
sheet of material and writes their outlines as DXF or SVG for cutting
(a laser, a water jet, a plasma cutter). It has no title block, frame,
scale, dimensions, hole table, hidden or tangent lines: only the edges
to cut. It is kept with the design's drawings (`drawings` lists it with
`"kind": "cut_sheet"`, the others `"drawing"`), is copied and deleted
with its component as they are, and follows the model: its outlines are
worked out whenever they are asked for.

## Drawing templates of one's own: sizes, images and the title block

**Custom sheet sizes.** Wherever a sheet size is given (a sheet's `size`
in `add_drawing`, `add_drawing_sheet`, `edit_drawing_sheet`, a template's
`size`, `export_drawing`'s `sheet`, the design file) it is a name (`A4`
… `A0`, `ANSI_A` … `ANSI_E`) or `{"width": 500, "height": 300}` in mm,
each side 10 to 10 000 mm. Such a sheet lies as given: its `orientation`
turns nothing. A template of such a size brings it to a new drawing as a
named one does, and `save_drawing_template` keeps it. The `drawing`
query's sheet `size` is the name, or `custom` with the sheet's `width`
and `height`; the `drawings` query, the title block's `{size}` and the
simple block's SHEET cell name it `500 x 300 mm`. Exports are written at
that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.
