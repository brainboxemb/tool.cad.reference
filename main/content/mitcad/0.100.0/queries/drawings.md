{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drawings",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drawings.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drawings.json)

Drawings in the design

## Upstream example (not replay-verified)

```json
{
  "query": "drawings"
}
```

## Native reference text

Drawings in the design

| Query | Fields | Result |
|---|---|---|
| `drawings` | none | the design's drawings and cut sheets, each `drawing`, `name`, `kind` (`drawing` or `cut_sheet`), `component`, `component_name`, `exported`, `sheets`. A drawing's sheet: `name`, `size`, `views` (how many, its linked drawing views too), `frame` and `title_block` (whether its template draws them), `contents` (its views, each `view`, `type`, `parent`, `letter`, `label`, `hidden` and `annotations` (`annotation`, `type`, `hidden`), a base view of a Display State also `display_state` (its name) and `display_state_gone` (true when the design no longer has it), a model space view (a base view of the drawing's 2D model space) `"model_space": true` and `model_space_number` (the application names it Model Space View with that number, not Base View: [Model space view numbers](#model-space-view-numbers)), its linked drawing views with `"type": "linked"`; a view out of date is marked, [Out-of-date views](#out-of-date-views)), `items` (its own items on no view, each `annotation` and `type`: *The sheets' contents* below) and `out_of_date_views`; a cut sheet's one sheet: `name`, `size` (`600 x 300 mm`) and `views` (its parts) |

## Drawing Only designs

**Views of the assembly.** The design's sheets show views of the
drawings of the designs that use it, as linked drawing views
([Linked drawing views](drawing-views.md#linked-drawing-views)) marked
`containing`: `linked_drawing_views` with `file` (this design's own file)
lists, after the linked designs, each design of its project (outside a
project, of its folder and the folders below it) that has a linked
component followed to that file, each once, by its path relative to this
design's folder (`source`), with `design` (its file's name), `file`,
`components` (its components that link this design), `containing: true`
and its `drawings`. Two assemblies that use the design are two sources
with their own paths. `add_linked_drawing_view` takes `containing: true`
with such a `source`: the view is kept with `containing` and no
`component`, found by its path alone within the project
(`Document::using_design_file`), read only and drawn from the file as it
is now, without a link back to it; a file that is gone keeps the view's
place with `error` ("… is not there") until it is back. The design is
worked out for the view without drawing its own linked views, so a
schematic and its assembly showing each other's views do not draw each
other again. The `drawing` query lists the view with `containing: true`.

### Drawings in the design > A drawing in the design file

Classes: the commands and the `drawings` and `drawing` queries are the
model's (`classes.rs`). `export_drawing` with `drawing` writes a kept
drawing, and so does `mitcad-cli export-drawing` with `--drawing`
([Exporting drawings](#exporting-drawings)).

### Drawing settings > The decimal separator

With `comma`, every number the drawing writes itself takes a comma, on the
sheet (`drawing` query: the groups' texts, the annotations' `label`, the
`title_fields`), in print and in `export_drawing` (PDF, SVG, DXF, DWG):

- the scale in a view's default label (a detail's, or a view's that is not
  at the sheet's; also in the views' `label` of the `drawing` query, and a
  detail's in that of the `drawings` query), a Flat Pattern's bend notes;

## Sheets

A drawing's sheets are in an order of the user's, numbered from 0. The
order is the one the sheet tabs, the Drawings card's sheet rows, the
`drawing` and `drawings` queries, the title blocks' sheet numbers (`1/3`)
and `export_drawing` of all the sheets (the PDF's pages, the numbered SVG
and DXF files) follow. A sheet is added with `add_drawing_sheet`, changed
with `edit_drawing_sheet` and deleted with `delete_drawing_sheet`
([Drawings in the design](#drawings-in-the-design)); these commands move,
rename and copy whole sheets:

| Command | Fields | Result |
| --- | --- | --- |
| `move_drawing_sheet` | `drawing`, `sheet` (the sheet moved, from 0), `to` (its place after the move, from 0) | `drawing`, `sheet` (its new place); undo step `Move Sheet3 of Drawing1` |
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |

```json
{"cmd": "move_drawing_sheet", "drawing": "D1", "sheet": 2, "to": 0}
{"cmd": "renumber_drawing_sheets", "drawing": "D1"}
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
```

### Sheets > Sheet sizes

Wherever a sheet size is given (a sheet's `size` in `add_drawing`,
`add_drawing_sheet`, `edit_drawing_sheet`, a template's `size`,
`export_drawing`'s `sheet`, the design file) it is a name (`A4` … `A0`,
`ANSI_A` … `ANSI_E`) or a size of its own, `{"width": 500, "height": 300}`
in mm, each side 10 to 10 000 mm. A sheet of its own size lies as given:
its `orientation` turns nothing. A template of such a size brings it to a
new drawing as a named one does, and `save_drawing_template` keeps it. The
`drawing` query's sheet `size` is the name, or `custom` with the sheet's
`width` and `height`; the `drawings` query, the title block's `{size}` and
the simple block's SHEET cell name it `500 x 300 mm`. Exports are written
at that size (the PDF's page, the SVG's `width` and `height`, the DWG's
paper). Refused: a side out of range (`a sheet of its own size is 10 to
10000 mm each way`), an object with other fields than `width` and
`height`, an unknown name.

## The drawing book

| Command | Fields | Result |
| --- | --- | --- |
| `set_drawing_book` | `title` (on the cover page), `cover` (false: a cover page with the title before the first sheet), `drawings` (`[{source, drawing, name}]`, all of them in the book's order); each field given replaces the book's | `changed`, `drawings` (the count); undo step `Edit Drawing Book` |

`{"query": "drawing_book", "base": "<the design file's folder>"}` (`base`
left out: the folder the design was read from):

| Field | Meaning |
|---|---|
| `title`, `cover` | as kept |
| `drawings` | the book's drawings in its order: `source`, `design` (the file's name; empty for the design itself), `drawing`, `name` (its current name, or as kept when it is gone), `sheets` (its current count; 0 when it is gone), `source_index` (its source in `sources`; null when its design is not linked any more), `problem` when it cannot be printed |
| `problems` | the drawings' problems: `Drawing1 is no longer in b.mitcad`, `Drawing1 of b.mitcad: b.mitcad is no longer linked in this design`, `Drawing1 of a.mitcad: cannot read a.mitcad: …`, `Assembly is no longer in this design` |
| `sources` | what can go into the book: the design itself first (`source` null), then each linked design once, in the order of the components that link it (several components or placements linked to one file are one source): `source` (the first link's path), `design`, `file` (the file it is followed to), `components` (the linked components' names), `drawings` (`drawing`, `name`, `component_name`, `sheets`), `problem` when the file is not followed (outside the project) or cannot be read |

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

### Views > Linked drawing views

The `drawing` query lists it among its sheet's views with `type`
`"linked"`, `component`, `source`, `file` (the file it is followed to),
`source_drawing`, `source_view`, `label`, `place`, `own_scale`,
`hidden`, and on the drawn sheet `scale`, `scale_text` (its architectural
notation when it has one; at its own drawing's scale that view's
notation, if any), `source_name` (its drawing's name), `source_kind`,
`source_model_space` (true when that view is a model space view, with
its `source_model_space_number`),
`source_label`, `source_sheet` (the sheet of its drawing that holds it),
`box` and `group` (`L<id>`: the id of every group it draws on the sheet),
its design's `warnings` about it. One that cannot be drawn (its design is
not linked any more or its file is not there, its drawing or view is
gone, it cannot be worked out) keeps its place with `error`, `broken` and
a box there to pick and delete it; the sheet's `warnings` say why. The
`drawings` query lists it in its sheet's `contents` as `type`
`"linked"`. With `cached` it is drawn from the projection cache only
(kept by the file's text, the drawing, the view and the scale).

### Views > Out-of-date views

`out_of_date` is true while either list has a row. A view from one that
is out of date (projected, section, detail) adds `out_of_date_from`: the
id of the view whose subject it shows; its own omissions are that view's
and are not counted again. Each sheet adds `out_of_date_views`: the ids
of its views out of date whose warning is on and that are not hidden, for
its tab. The `drawings` query's sheets add the same `out_of_date_views`,
and their `contents` rows the same fields as the views, worked out from
the definitions and the design's placements without drawing a sheet. A
view of an occurrence follows it and has none of these.

### Views > Hidden views

**The sheets' contents.** The `drawings` query gives each sheet of a
drawing (not a cut sheet) `frame` and `title_block` (whether its
template draws them: true for the simple title block, the template's
`show_frame` and `show_title_block` otherwise; the title block editor's
Frame and Title block options set them, `edit_drawing_title_block`) and
`contents`: its views in their order (a parent before the views from
it), each `{"view", "type", "parent", "letter", "label", "hidden",
"annotations": [{"annotation", "type", "hidden"}]}`, worked out from the
definition alone (nothing is projected). `views` is the count. `items`
are the sheet's own items, on no view, in the order they
were made, each `{"annotation", "type"}` with the `drawing` query's type:
its text notes (`text`), surface finish symbols (`finish`), custom tables
(`custom_table`) and parameter tables (`parameter_table`); what is drawn on it (`line`, `arc`, `text`,
`hatch`), a circle an `arc` with `"circle": true`, a rectangle one item
`"type": "rectangle"` whose `sides` are the numbers of its four lines and
whose `annotation` is the first of them, as long as it has all four; and
the dimensions, center marks, centerlines, notes and balloons of what is
drawn (`linear`, `radius`, `center_mark`, …). A view's row has `items` of
its own, what is drawn in the view (`line`, `arc`, `rectangle`, `text`,
`hatch`; a hatch is always drawn in a view), as the sheet's. None of them
can be hidden alone. Leaders between views and inspection items are not
listed.

Tests: `core/model-tests/drawing-views/src/hidden_items_tests.rs` (mock
kernel: a hidden view's groups, dimension and section line gone, its
section drawn, no pick, the SVG without them, saved and read back hidden,
Undo and Show; a hidden section's line; a hidden dimension kept and shown
again, Undo and Redo, the refusals for a text note and a line; the
`drawings` query's contents, a sheet's and a view's items and a Blank template's
frame and block), and
the application's UI test of the Drawings card (`app/COMMANDS.md`).

## Model space view numbers

A model space view (a base view whose subject is `model_space`) has a
number of its own, `model_space_number`, by which the application names
it: Model Space View 1 is the drawing's first one, whatever views of the
3D model the drawing has. The other views are named by their ids. The
same value is in the `drawings` query's `contents` (beside
`model_space`), in the `drawing` query's `views`, in
`linked_drawing_views` and, as `source_model_space_number`, on a linked
view of one.

### Views at the sheet's scale > The sheet's own scale

**The scale in a view's label.** A view whose scale is not the sheet's says
it under the view: `SCALE 1:2`, or after the name its kind gives it,
`SECTION A-A (1:2)` and `VIEW A (1:2)`. It comes and goes as either scale
changes, in every drawing, also one made before; it is written in the
view's notation and with the drawing's decimal separator, on the sheet and
in the PDF, SVG, DXF and DWG files of `export_drawing`. Two scales written
as the same ratio are one. As before, a detail's label always says its
scale (`DETAIL B (2:1)`), a label typed for the view stays as typed, and a
revolved cross-section and a linked drawing's view get none. Lists of views
(the `drawings` query, a linked drawing's views to choose from) name a view
without this scale.

## Views moved to another sheet

In the `drawing` query, and in the `drawings` query's `contents`, such a view
has `parent_sheet`, its parent's sheet (from 0). The sheet the parent is on
lists the views whose lines and circles it draws in `callouts`: each as the
views are listed, with `sheet` (the view's own) and no `box`. A view whose
out-of-date base view is on another sheet has `out_of_date_from_sheet`
beside `out_of_date_from`, and its sheet's `out_of_date_views` lists it.

#### Import and export > Export Drawing Pack > What a design offers a pack: pack_items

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
| `step`, `3mf` | an item (`{"kind": "step", "bodies": [...], "stem"}`), or null: the design's has no `bodies` (all of them, as File › Export…'s All bodies), a component's the bodies it places (its own and those of the components placed in it, without a [reference wing](solid-features.md#wing-structure-ribs-and-spars), which the item's `left_out` lists), a body's itself |
| `drawings` | the drawings of the design (all) or of the component (its own), each `{"kind": "drawing", "drawing", "name", "stem"}`; cut sheets are not offered; a body row has none |
| `flat_patterns` | the sheet-metal bodies of the row with a Flat Pattern that is valid (or none yet, which its export makes with a new item's settings), each `{"kind": "flat_dxf", "body", "name", "stem"}` |
| `face_stem` | a body row's: the stem of its faces' DXF files (`<stem> face`) |
| `faces` | a body row's planar faces, each face the kernel names and gives a plane of (as `export_face_dxf` takes it), the largest first (equal areas by name): `{"kind": "face_dxf", "body", "face", "name" (the body's), "index" (from 1 in that order), "area" (mm²), "stem"}`, the stem `<face_stem> <index>` (`face_stem` alone for a body's only planar face). So a design read without a window offers its faces as the one open in a window does |
| `notes` | why a kind is not offered, in words: `step` (`the design has no bodies`, `the component places no bodies`, `the component places only the wing that a wing structure is made in`), `drawings` (`the design has no drawings`, `the component has no drawings`, `drawings belong to the design or a component`), `flat_patterns` (`the design has no sheet-metal body`, `the component places no sheet-metal body`, `the body is not sheet metal`, `the Flat Pattern of Bracket is not valid`), a body's `faces` (`the body has no planar face`) |

## Cut sheets

A cut sheet (`core/model/src/drawing/cut_sheet_def.rs`,
`core/model-drawing/src/cut_sheet.rs`, `core/model-api/src/cut_sheets.rs`)
is a drawing of its own kind in a Drawings folder: it collects flat parts
at 1:1 on a sheet of material and writes their outlines as DXF or SVG for
cutting (a laser, a water jet, a plasma cutter), or a plasma torch's
program ([below](#cutting-a-cut-sheet-with-a-plasma-torch)). It has no
title block, frame, scale, dimensions, hole table, hidden or tangent
lines: only the edges to cut. It is kept with the design's drawings
(`drawings` lists it with `"kind": "cut_sheet"`, the others `"drawing"`),
is copied and deleted with its component as they are, and follows the
model: its outlines are worked out whenever they are asked for.

### Display States > Display States in renders and exports

A Display State can be chosen where a picture or a drawing is made,
without applying it: the model works out the bodies the
state shows on copies of the display and the light bulbs
(`Document::display_state_instances`, `document/display_states.rs`), the
state put in as `apply_display_state` would put it: View › Show's kinds of
the design and of each occurrence, the folders' eyes, Isolate and the
light bulbs of the bodies and occurrences. The design's own display stays
as it is and no undo step is made. One function serves all of these:

- The `drawings` query's sheet `contents` give a base view of a state
  its `display_state` and, once the state is deleted,
  `"display_state_gone": true`: the application's Drawings
  card marks such a view. The application chooses the states in the
  Render workspace's Frame stage, a base view's panel and File › Export
  (`app/COMMANDS.md`, "Display States for shots, drawing views and
  Export").

### 2D drafting: a block from a list or a file > `drafting_file_blocks` query

- Answer: `file` (absolute), `design` (a `.mitcad` file), `drawings`:
  a DXF or DWG file's one (`id` null, `name` the file's name without its
  extension) or each drawing of the design (`id`, `name`), each with its
  `blocks` (the blocks offered, by name without case): `name`,
  `description`, `entities` (how many), `attributes` (how many values a
  reference asks for), `blocks` (the names of the blocks it holds).
