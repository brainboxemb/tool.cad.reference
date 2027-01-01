{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parts_list",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parts_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parts_list.json)

Component libraries \> The parts list

## Native reference text

Component libraries > The parts list

| Query | Fields | Result |
|---|---|---|
| `parts_list` | `properties` (a list of keys `Key` or `Set/Key`, [Properties](parameters.md#properties)); `view` (`list`, the default: every component; `structured`: as the assembly nests them; `parts`: the parts the design is made of; another is refused: `there is no view tree; ...`); `kind` (kinds, any case, `Sheet metal` read as `Sheet part`: only rows of these; every kind when empty or left out; a kind that is none is refused: `there is no kind Gadget; the kinds are Sheet part, ...`); `bom_structure` (structures, any case: only rows of these; every one when empty or left out; one that is none is refused: `there is no BOM Structure Ghost; the structures are Normal, ...`); `group_identical` (default false; true: equal measured parts combined); `welds` (true: the `welds` query's rows beside); `order` (true: each row's `order_parts`, [Order lists](#order-lists)); `equal_parts` (true: each row's `equal_parts`, below) | `rows`, one per component other than the root in the order they were made, each with `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `license_name` (the licence as the lists name it; both null for a component under the MitCad Part Library Licence, which asks nothing of the design), `authors`, `url`, `supplier`, `part_number`, `supplier_url`, `supplier_parts` and `supplier_parts_text`, `kind`, `bom_structure`, `owner` with `edit` (or `owners`), a component with options its `options` (as `library_parts`' gives them), a gear drive's parts `gear_drive`, and with `properties` each row's `properties` (the text of each key's value or null) and, while the digit group separator is on, `properties_plain`; then the purchased rows; `group_identical` as read; with `view` `structured` or `parts` the view's rows and `view`, `totals`; a filtered answer `kinds` and `bom_structures`; with `welds`, `welds` |

## Drawing Only designs

**Bill of Materials.** A component with the Drawing Only policy, no
bodies and nothing placed in it (`Document::is_drawing_container`) is no
physical part: the `parts_list` query's list view leaves it out, its BOM
Structure is worked out as `Phantom` (so the structured and parts-only
views leave it out), and a drawing's parts list shows no row for it. Its
purchased items count once per placement, in every view and on a
drawing's parts list too (each placement within what the view shows,
whether or not a body of it is seen), one row per article.

## Options of inserted components

- **A changed dimension of the row.** A parameter beside the options that the
  row sets (a screw's head height `k`), given another value than the row's,
  makes the component a changed part (compared as values: `3.5 mm` and
  `0.35 cm` are the same). `parts_list`, a drawing's parts list and the order
  data then name it `modified from ISO 4017 M5x20` and give no `part_number`,
  `supplier_url` or `supplier_parts` of the row; a `Part number` of the
  component's own stays. The row has `modified`: `from` (the row's part's
  designation) and `values` ({parameter: its value now, in mm or rad, or a
  text; null when a copy's parameter is gone}); it is left out of other rows.
  Only components changed alike are equal, in the lists, with
  `group_identical` and in `equal_parts`. The options, open ones too, the cut
  length, Modeled Threads and a parameter that the row leaves free change
  nothing here. A bound value counts while it differs, and the part is the
  row's again once all its values are. The component's name and its
  `library` record (`library_parts`) stay the row's. A copy has its own
  parameters: it keeps which of them its row set, with their values (the
  file's `library_row_dimensions`), so it is compared without the library;
  one saved without them is not compared. BUILD's parts are not marked.
  Code: `core/model/src/document/modified_parts.rs`; tests:
  `core/model-tests/links/src/modified_library_parts_8163_tests.rs`.

**What options add to other commands and queries.** These are described
in their own entries; with options they take or give (`insert_component`'s `parameters`, `config`, `moves`, `refused` and `reused`: [Component commands and queries](assemblies.md#component-commands-and-queries)):

| Elsewhere | With options |
|---|---|
| `update_library_parts` | a part with options: its `rev` and `config` as for other parts, which can be in the same command; `changes` |
| `build_place` | `part.parameters` ({option: expression}) beside `part.config`; the command's own `parameters` win for a name in both, and the cut length is `length`'s ([BUILD's commands](build.md#commands)) |
| `form` | with `component` (or `occurrence`): the source's form in the component's values, a bound field `driven` with `bound` and `parameter`; `parameters`, `config`, `row`, `designation`, `error`, `variants`. With `library` and `values` (as `insert_component`'s `parameters`): the form before it is inserted, with `moves`, `refused`, `library`, `rev`, `component`; nothing changes |
| `components` | `has_options` ([Which components have options](#which-components-have-options)); a component whose source keeps values per occurrence: `per_occurrence` ({parameter: text}); one with variants: `variants` (`name`, the Browser entry's; `components`, the family in the design's order) |
| `library_parts`, `parts_list` | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's). `parts_list` counts components with options in one row by source, values (per-occurrence ones left out) and designation |

## Properties

`Thickness` (`length`, read-only, never stored) is a key the
`parts_list` query and a drawing's parts list take as a column, a title
block field's `{Thickness}`, a search's `Thickness > 1 mm`, and a value a
property refers to. The Sheet Rules' thickness stays a parameter slot: a
property that shows it refers to the parameter typed there
(`{param:Name}`); properties never drive the model.

### Properties > Values that refer to other values

- **Stored as written** (`set_property`'s `value`), filled in wherever it
  is read: the `property_sets` answer's `text` (its `written` the value as
  stored), `property_search` (compared as filled in), the `parts_list`
  query's property columns (and so the Build tab's Bill of Materials with
  its CSV and PDF), a drawing's parts list columns and its `part_number`
  and `description` cells, title block fields (`{Weight}`), and a parts
  list row's `part_number` when the Part number refers.

### Properties > Linked designs' properties

A component inserted as Linked (`insert_component` with `link`, the whole
design, not chosen parts) takes the stored properties of its component in
the linked design: its root's, or its one component's when the design
comes in as that component (`single_component`). Every set but the print
settings' comes along; each property's source is `linked`, an own type's
value under its base type (a number keeping its type's unit label), a
value that refers to the design's parameters or stored properties filled
in as the design shows it, one that refers to a computed value (`{Mass}`)
kept as written, so that the linked component fills it in from its own
bodies. A `Part number` and `Description` among them fill the linked
component's Identity rows, so the assembly's `parts_list` (`part_number`
and its property columns) and a drawing's parts list show them.

### Properties > Property value formats

**Where.** The own decimals and the separator apply wherever a stored or
computed property value is filled in: the `property_sets` query's `text`
(Property Sets; a mass, area or volume there takes the design's decimals
too), `{Key}` references in other values, `property_search`'s `text`,
the `parts_list` query's `properties` (the Build tab's bill of materials,
its CSV and PDF), a drawing's parts list columns, title block fields and
the title block's mass; the separator also the parameters in drawings'
notes and texts. One function writes them all:
`DocState::value_text` in `core/model/src/document/physical_decimals.rs`,
so the design's decimals of physical quantities reach the same places.

**Edited and exported ungrouped.** A `property_sets` entry whose `text`
is rounded or grouped has `edit_text`: the value as `format_value` writes
it (`1234.5 kg`), what Property Sets edits. While the separator is on,
each `parts_list` row with `properties` has `properties_plain`: the same
texts never grouped, which the bill of materials' CSV writes so that a
spreadsheet reads them as numbers. Typed values are read with a decimal
comma or point and no group marks.

### Physical Properties > Volume, Area and Mass of a component

What reads them: the `property_sets` answer with `computed` (the
component's level, and an occurrence's inherited from it), references in
property values (`{Mass}`, `{Volume}`, `{Area}` on the component and its
occurrences, filled in without a warning), the `parts_list` query's
property columns (`Mass`, `Area`; one piece of the row), a drawing's parts
list columns, and a title block field that names the property (`{Mass}`,
`{Area}`, `{Volume}`, or a property that refers to one). The title
block's `{mass}` key is a stored `Mass` of the drawing's component, else
the mass of the bodies its views show.

### Queries > welds

`parts_list` and `build_cut_list` take `"welds": true`: their answers then
carry the same rows as `welds` beside their own (the Bill of Materials' and
the cut list's exports list the welds after their tables).

### Gear Drive > The lists

Each component placed in a drive's component (its gears, the carrier,
the rack, the housing) has `gear_drive` (`component`, `name`: the
drive's) in the `parts_list` query's rows, in every view, and so in the
Cut List's `other` rows (`build_cut_list`); the structured view lists
them under the drive's component. The drive's own row has none.

### Flex items > Flex commands and queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid` (needed unless `preview`); `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`; refused when no flex item is being previewed); `frames` (default false) | [The flex query's answer](#the-flex-querys-answer) |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length: the length in metres times the grams per metre), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` (optional: the path the ports' component was picked at, as a node's `on`), `context` (optional, with `occurrence`: the path `component` is seen at; its first when left out), `component` (optional, with `occurrence`: the component of the item that will use the ports, uid or name; the active one when left out) | [End ports](#end-ports) |

### A design linked with its components > Options of a linked tree

- **Queries.** The `components` query gives the linked component of a
  tree `link_options`: `config`, `parameters`, `row` (the row its values
  match, null when none), `closed` (whether the source's rows are its only
  combinations; an open table's rows are presets) and `error`; null for a
  tree without options. A design file without components linked with
  options gives the same `link_options` when it was linked in a row or its
  source has rows ([Rows of a design without
  components](assemblies.md#rows-of-a-design-without-components)).
  `configure` with `component` (and an optional `config` to try),
  `library_parts`' and `parts_list`'s `options` give its options as a
  derived part's (`part` its base feature). `link_parts` gives a file's
  `rows` and `default_row`. `links` gives it `options` true.

### Component libraries > The parts list

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet part"]},
 {"query": "parts_list", "view": "parts", "group_identical": true}]
```

### Component libraries > Library rows' standards, suppliers

- **`parts_list`**: each row adds `supplier_parts` and
  `supplier_parts_text` ([The parts list](#the-parts-list)), a BUILD part's
  those of the row it is made in ([Sources](build.md#sources)); product links
  to the suppliers' shops are made from them ([Suppliers' shops and product
  links](#suppliers-shops-and-product-links)).

## Purchased items of a design

- **The bill of materials** (`parts_list` in each view, as a printable
  bearing's airsoft balls are, [Printable
  bearings](printing.md#printable-bearings); [The parts
  list](#the-parts-list)): each item whose quantity is more than 0 is a
  purchased row after the components' rows, of the part it belongs to:
  the design's own of the root, once; those of an inserted design (with
  options or without, and of the components inside one) of its component,
  `quantity` the item's per placement times the component's placements at
  any depth (its row's quantity), so two placements double it. Identical
  rows (the same designation, length, supplier and part number in one
  component) add up. A row has `name` and `designation` the item's
  designation, with the length of an item cut to one (`Hinge pin, 98
  mm`), `purchased_item` the item's own designation, `length` (mm, when it
  has one), `supplier`, `part_number`, `supplier_url`, `purchased` true,
  `features` empty, `kind` `Library part` and `bom_structure`
  `Purchased`. The structured and the parts-only views list the purchased
  rows right below the design, after its other rows, numbered after them.
  An item whose expressions give nothing (a parameter its design no longer
  has) is left out of the list; the query says why.

## Order lists

| Query | Fields | Result |
|---|---|---|
| `order_list` | `supplier` (an id or a name of a supplier; left out: of `shops` the one that sells the most of the parts, else of all); `shops` (the ids of the suppliers bought from); `region` (`FI`: the articles and links of that region; left out: every article, no links); `packs` (`[{"part_number", "packs", "pieces"}]`: the packs to order of a supplier whose part numbers mean packs, below); `pack_suppliers` (ids or names of further suppliers whose part numbers mean packs, for one that MitCad's list does not have); `kind`, `bom_structure`, `view` as `parts_list` has them; `form` (the id of one of the answer's `forms`) and `file_name` (without a type; `order` when empty) | `supplier` (`id`, `name`, `parts`: how many of the parts it sells, `numbers_are_packs`; null when no supplier sells any), `region`, `suppliers` (those to choose from, the most parts first), `lines`, `unresolved`, `left_out`, `totals` (`lines`, `pieces`, `unresolved`, `left_out`), `forms` (`id`, `name`, `extension`), with `form` also `files` (`name`, `text`) |

**Rows of several designs.** `parts_list` with `order` (true) adds
`order_parts` to each row: the parts it stands for with their quantities
in the whole design, their articles and choices, whatever the view and
`group_identical`. The library command `order_list` (`library_command`)
takes such `rows`, each with its `design` (a name) and `design_path` when
they come from several designs, with `supplier`, `shops`, `region`,
`packs`, `pack_suppliers`, `form` and `file_name`, and answers as the
query; a `choice` then has its `design_path`, and `parts` and `unresolved` their `design`. The Bill of
Materials window makes its list this way from the rows it shows.

## Libraries for subscribers

**The licence** of these libraries is the MitCad Part Library Licence
(`LicenseRef-MitCad-Part-Library-1.0`). Each component records it in its
`library` record as any licence, linked or copied, for updates and
`library_check`. A user has full rights to a component in a design of
theirs, so the bill of materials (`parts_list`) names no licence for it;
only the library, and its components on their own, are not passed on.
`library_check` accepts
it for a library; it warns of a component under it in another library, and
of a component in such a library whose own licence asks something of the
work it is in (only CC0-1.0, CC-BY-4.0, MIT, Apache-2.0 and CERN-OHL-P-2.0
are taken).

### Snap to Grid > What `drawing_snap` snaps

The commands place exactly where they are told; the `drawing_snap` query
([Dimension spacing](drawing-annotations.md#dimension-spacing)) says where
a placing click or a drag snaps. While the drawing's `snap_grid` is on and
the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but center marks, centerlines, center
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's grid)
  to the sheet's grid. The answer: `{"at", "snapped": true, "grid":
  step}`, a dimension's with what it says of the dimension placed
  (`type`, `line_offset`, `label`, …) but no `spacing`: on the grid, the
  grid takes the place of the spacing snap.

## Annotations on drawing views

| `type` | Picks | Shows |
|---|---|---|
| `dimension` | one or two | the dimension its picks choose, stored as that type ([Dimensions chosen by their picks](#dimensions-chosen-by-their-picks)) |
| `linear` | two | the distance of the picks along the view's x (`"along": "horizontal"`), its y (`"vertical"`) or `"aligned"` (square to a straight edge picked, else along the line between them), or along or square to a reference edge (`"parallel_to_edge"`, `"perpendicular_to_edge"` with `reference`: [Linear dimensions aligned to an edge](#linear-dimensions-aligned-to-an-edge)); left out, from the placing click ([Linear and ordinate dimensions](#linear-and-ordinate-dimensions)); a straight edge stands for its middle, its extension line starts at its end nearer the dimension line |
| `angle` | two straight edges, circles or arcs seen edge on, free-form edges drawn as straight lines, centre lines, edge extensions' lines or straight lines drawn in the view | the angle of one sector of their crossing as seen, an arc about their corner (refused for parallel ones) with an arrow at each end, each along the chord from its tip to the arc's point an arrow length back so that its base's middle lies on the arc; the value outside the arc's middle, across its bisector, its near edge 1 mm clear of the arc whatever the text's height ([Angles](#angles)) |
| `radius`, `diameter` | a circle or a round face, or a centre pattern's circle | its true radius or diameter: end on, a line from the centre (across for a diameter) to the rim, run on to the text on a shoulder; from the side, a linear dimension across it ([Radii and diameters](#radii-and-diameters)) |
| `ordinate` | an origin and a point | the point's coordinate from the origin along the view's x or y (`along`), on a leader to the origin's level |
| `center_mark` | a circle seen end on, or a round face from the side | crossed centre lines beyond the rim, or the face's centreline ([Centre marks, centrelines and extensions](#centre-marks-centrelines-and-extensions)) |
| `centerline` | a round face, two circles or points, two parallel edges, or two concentric arcs | the axis; the line through the centres; the line halfway between the edges, over both; a curved slot's centre arc. A circle seen edge on counts as the straight line it is drawn as: two of them, or one beside a straight edge or a section's cut line, whose lines are parallel and not one line give the line halfway between those lines, over both (a turned part's end faces' rims: square to its axis, as long as the larger rim); two drawn on one line keep the line through their centres. A circle seen tilted (drawn as an ellipse, as on an isometric view or on an inclined face) is no such line: it counts by its centre, so two of them give the line through their centres |
| `center_pattern` | one circle seen end on, or several | the pattern's circles found from one, with the circle or the line through their centres |
| `edge_extension` | two straight edges, or one | thin lines running the edges on to where they meet, or one edge beyond its ends |
| `note` | one | `text` (lines split at `\n`) on a shoulder, a leader to the pick's point nearest where it was clicked ([Leaders and symbols](#leaders-and-symbols)) |
| `datum` | one | the letter (`letter`; the first one neither the drawing's datum labels nor the model's have) in a square on a leader ending in a filled triangle (ISO 5459; a filled dot on a face picked face on, `terminator`): the triangle's base along the pick at the tip (an edge's direction, a circle's tangent, a round face's outline; square to the leader on a point), on the square's side of it; the leader from the triangle's apex to the middle of the square's side that faces it (bottom, top, left or right), never through the square or its letter |
| `frame` | one | `frame`'s cells (the characteristic's symbol drawn as lines, the zone, the datums) on a leader from the end of the frame its arrow lies beyond, else from the middle of its lower or upper side, never through the frame |
| `finish` | one; none on the sheet | ISO 1302's symbol on the surface: `finish` `{"process": "any" \| "removal" \| "no_removal", "text": "Ra 1.6", "rotation": 30, "stand": "left"}`, square to its pick on the side away from the material unless turned by `rotation`; without `view`, with `sheet` and `at`, a symbol of the sheet |
| `hole_callout` | a hole's circle seen end on, or its round face from the side | the lines the model's hole callout writes for that hole, on a shoulder with a leader to the pick ([Hole callouts on drawing views](#hole-callouts-on-drawing-views)) |
| `weld` | one: an edge, a corner or a joint's edge | a weld symbol by ISO 2553 or AWS A2.4 as the drawing's standard says ([Weld symbols on drawing views](#weld-symbols-on-drawing-views)) |
| `edge_break` | one: an edge or a corner | an edge break symbol by ISO 13715 ([Edge break symbols on drawing views](#edge-break-symbols-on-drawing-views)) |
| `hole_table`, `parts_list`, `bend_table` | none, or a hole table's origin | a table ([Tables on drawing views](#tables-on-drawing-views)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `line`, `arc`, `rectangle`, `hatch`, `text` | none (`refs` for a drawn item's points) | lines, arcs, rectangles, hatches and texts drawn outside the model, in a view or on the sheet ([Lines, arcs, texts, rectangles and hatches](#lines-arcs-texts-rectangles-and-hatches)); a `text` on the sheet is a text note |

### Annotations on drawing views > Colours, letters and hidden annotations

**Colour.** Every annotation on a view takes a colour of its own
(`AnnotationType::takes_color`): a dimension (`linear`, `angle`,
`radius`, `diameter`, `ordinate`), `hole_callout`, `center_mark`,
`centerline` and `center_pattern`, a leader `note`, the symbols (`datum`, `frame`, `finish`,
`weld`, `edge_break`), a `balloon`, an `edge_extension` and the tables
(`hole_table`, `parts_list`, `bend_table`); so does a text, a surface
finish symbol and a custom table on the sheet (stored as the note's
`color`). An annotation of what is drawn on the sheet takes one too.
`edit_drawing_annotation`'s `color`, one of `red`, `yellow`, `green`,
`cyan`, `blue`, `magenta`, `gray`; `null` sets it back to Auto (the
sheet's ink). It is stored as the annotation's `color` (left out for Auto)
and listed in the `drawing` query's annotation entries, each of which says
whether it takes one (`takes_color`) and a text colour
(`takes_text_color`), what the Drawing panel shows its rows by. A line,
an arc, a hatch or a text drawn in a view or on the sheet keeps its pen in
the sheet's ink and is refused a colour (`only an annotation, a text on
the sheet, a symbol or a table has a color of its own: …`). A table's
colour is its grid's and its texts'; a balloon's its circle's, leader's
and number's; a symbol's its lines', leader's and texts'.

## Tables on drawing views

| `type` | Picks | What it is |
|---|---|---|
| `hole_table` | none, or one point: its origin | the round holes of the bodies the view shows that the view sees end on (`Kernel::round_holes`, with the threads of the `threads` query), where it shows them (in a detail's circle, beside breaks, behind a section's plane), tagged in the view beside each hole and listed |
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows, and the parts to buy of what it shows (purchased items of designs, a printable bearing's balls: [Purchased items of a design](linked-designs.md#purchased-items-of-a-design)); numbered |
| `bend_table` | none | the bends of the Flat Pattern its view shows, a row per bend in the bend order ([Bend Order](sheet-metal.md#bend-order)) |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |
| `parameter_table` | none, and no view: it is on the sheet | the design's parameters with their values ([Parameter tables on drawings](#parameter-tables-on-drawings)) |

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A parts
  list's own: `item`, `quantity`, `name` (a library part's designation,
  else the component's name), `part_number` (the component's own `Part
  number`, else its library or BUILD entry's), `description` (the property
  `Description`), `material` (the computed `Material`); any other column
  is a property of the components, `Key` or `Set/Key`, as the `parts_list`
  query's `properties` give them (its header the key in capitals; `Kind`
  and `BOM Structure` among them: [Bills of Materials](#bills-of-materials)).
  A bend table's: `order`, `direction` (`UP`, `DOWN`), `angle` (`90°`) and
  `radius` (in the sheet's units), any of them in any order. Left out:
  all of a hole table's and a bend table's; `item`, `quantity`, `name`,
  `description`, `material` of a parts list's.

- A parts list's `group_identical` (false): rows of equal parts combined
  (the `parts_list` query's measured key, [Bills of
  Materials](#bills-of-materials)) at both `levels` (`top` keys a
  first-level assembly with what it holds; `parts` as the parts-only
  view), only rows of the same BOM Structure, every grouped source and
  placement keeping the grouped item number for its balloons. Row levels,
  sorting and shown property columns apply as without it. Equal library
  parts are one row without it too, each one's balloon with the row's
  number ([The parts list](linked-designs.md#the-parts-list)).

#### Drawing annotations' commands and queries > `drawing_snap` > Snap to Grid

While the drawing's `snap_grid` is on ([Snap to Grid on a drawing's
sheets](drawing-views.md#snap-to-grid):
the step `grid`; the sheet's grid through the sheet's lower left corner,
a view's through its `place`) and the query is not `free`:

- `add_drawing_annotation` with its `at`: an annotation with a place of
  its own on a view (every type but centre marks, centrelines, centre
  patterns and edge extensions) to the nearest point of its view's grid,
  an angle's arc to a radius of whole steps on the line from its corner
  through the click; a table (`hole_table`, `parts_list`, `bend_table`)
  and a `text` on the sheet (a `text` drawn in a view: its view's) to the
  sheet's grid. The answer: `{"at", "snapped": true, "grid": step}`, a
  dimension's with what it says of the dimension placed but no `spacing`:
  the grid takes the place of the spacing of the dimension before.

## Bills of Materials

What a component is and how it enters a Bill of Materials, as the
`parts_list` query ([Purchased items of a
design](linked-designs.md#purchased-items-of-a-design)) and a
drawing's [parts list](#tables-on-drawing-views) take it, and the list of
sheet-metal parts ([`sheet_metal_list`](#sheet_metal_list))
(`core/model/src/document/bom_kind.rs`, `document/bom_structure.rs`,
`document/bom.rs`, `document/properties.rs`, `api/libraries.rs`,
`api/drawing_tables.rs`, `api/cut_sheets.rs`).

All bodies of one kind give the component that kind; bodies of different
kinds give `Mixed`. A component without bodies of its own (a subassembly)
is an `Assembly`; a library or BUILD part without them keeps its own kind.
`Convert to Sheet Metal` makes an imported body sheet metal, so it is then
a `Sheet part`. Kind is usable wherever properties are: a `parts_list`
query's `properties` column (`Kind`), a drawing parts list's column
(`Kind`, sortable as any column), `property_search` (`Kind = Sheet part`).
The `parts_list` query gives each row its `kind` (a row of one body of a
component of several says that body's kind) and takes `kind`: kinds
(`["Sheet part", "Imported"]`, any case; `Sheet metal` reads as `Sheet
part`): only rows of these; every kind when empty or left out. A kind that
is none is refused (`there is no kind Gadget; the kinds are Sheet part,
...`). A filtered answer adds `kinds`, the filter as read.

The `parts_list` query gives each row its `bom_structure` and takes
`bom_structure` (structures, `["Purchased"]`, any case: only rows of
these; every one when empty or left out; one that is none refused: `there
is no BOM Structure Ghost; the structures are Normal, ...`; a filtered
answer adds `bom_structures`) and `view`: `list` (default: every
component), `structured` (as the assembly nests them) or `parts` (the
parts the design is made of); another is refused (`there is no view tree;
...`). A view's rows are those of the list (the same fields and
`properties` columns) for each component it lists, with `level` (1 right
below the design; deeper in the structured view), `item` (`2`, `2.1`;
null for a Reference), `quantity` (how many its parent holds in the
structured view, how many the whole design needs in the parts-only view; 0
for a Reference), `placed` (how many times it is placed there, a
Reference's too), `bom_structure`, and `mass` (kg; null while a body has
no material) and `volume` (mm³) of one: its own bodies and those of what
it holds, References left out. The design's own bodies are rows of their
own after its components. The answer adds `view` and `totals`: `quantity`
(the rows' quantities), `mass` and `volume` of the whole design,
References left out. The parts-only view lists the hardware to buy for
printable bearings too, each a numbered Purchased item. A drawing's parts
list and its balloons apply the structures as the table says: the row a
body's balloon takes is the one its structures give it (a Phantom's
child's own row at `top`, its Purchased or Inseparable ancestor's at
`parts`).

```json
[{"cmd": "set_property", "owner": "C2", "set": "Bill of Materials", "key": "BOM Structure", "value": "Phantom"},
 {"query": "parts_list", "view": "structured", "properties": ["BOM Structure"]},
 {"query": "parts_list", "view": "parts", "bom_structure": ["Purchased"]}]
```

**Grouping identical parts.** `{"query": "parts_list", "group_identical":
true}` (false when left out) combines equal measured parts. In the list
of every component: single-body components have component rows; root
bodies and the bodies of unstructured multi-body components have `body`
rows instead of also being counted as a component row. Explicit
feature-created, linked and library parts keep their component identity
(including multi-body parts and their separate purchased-item rows). So
does a component with a part number of its own (the row's `part_number`:
Identity › Part number, which Insert › Component from Web sets from the
file's name, or a library or BUILD part's): it is one row with `body` null
and its quantity by its placements, whatever its body count, so a
downloaded bearing of nine bodies is one bearing. A multi-body component
without a part number keeps a row per body. Bodyless component rows remain
available, and purchased items remain separate. Each row has
`group_names` for the source names and its summed `quantity`. Library,
supplier and requested `properties` columns come from the first source.
Grouping is a query only: it changes no saved state, body or undo item.
The model's internal component and library list and the BUILD cut list
keep their own contracts.

**Editing a row's owner.** Each `parts_list` row (every view) of one owner
has `owner`: its component's id (`C3`, shared by its occurrences) or, for
a body listed on its own, the body's (`F7.b0`); and `edit`:
`part_number`, `supplier` and, in `properties`, each column's key, each
the `{set, key}` to `set_property` with that owner (the set the owner
stores it in, its own sets first; else the set `Set/Key` names; else the
set the design keeps that key in; else `Identity`), or null for a value
worked out or a library's alone (`Computed`, `Library`, `Mass`,
`Designation`, `Version`…), which stays read-only. A row combining several
owners (Group identical parts, or equal library parts: [The parts
list](linked-designs.md#the-parts-list)) has `owners`, their count, and no
`edit`.
A component's own `Supplier` comes before its library's, which
`Library/Supplier` and `supplier_parts` keep. A body listed on its own has
its own `part_number`, `supplier` and property columns, a standing
`Identity/Part number` in `property_sets`, and a drawing's parts list's
body row reads them. The project's part numbering is in [Part
numbering](documents.md#part-numbering) (`bom_cell_target` in
`document/properties.rs`).
**Flat Pattern parts on cut sheets.** `add_cut_sheet_parts` with `"flat": true`
put the bodies' Flat Patterns on a cut sheet: [Flat Pattern parts, marks and
tears](manufacturing.md#flat-pattern-parts-marks-and-tears).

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
`tools/ui-bom-kinds-test.sh`, `app.ui-windows-bom-kinds` and
`tools/ui-bom-edit-test.sh`.

## Table formats kept in the sheet template

A sheet template keeps, besides its frame, title block and revision
table, the format a new table of each kind starts with on its sheets:
`table_formats`, keyed `parts_list` (a Bill of
Materials), `hole_table`, `bend_table`, `inspection_table` ([Inspection
balloons and tables](#inspection-balloons-and-tables)) and
`parameter_table` ([Parameter tables on
drawings](#parameter-tables-on-drawings)). A format is a table's
settings (`table` of the `drawing` query's annotation) without `place`,
with `height` (its letters', paper mm; the drawing's when left out):
the columns and their order, `sort`, `descending`, `title`,
`column_formats`, `row_height`, `header_row`, `header_style`,
`split_rows`, `repeat_header`, `split_side`, `split_gap`, a bill of
materials' `levels` and `group_identical`, a hole table's `tags` and
`origin`, and its `dock` when the table was docked (a free table's place
is not kept). Left out of a template while it has none, so older
template files read and write as before; a format with a `place`, an
unknown field or settings its kind refuses makes the template invalid
(`its hole_table format: …`). A Custom Table holds cells, not a format,
and has none.

- **New tables.** `add_drawing_annotation` of a `parts_list`,
  `hole_table` or `bend_table` on a sheet whose template keeps a format
  for its kind starts the table with it, placed `at` (a docked format's
  place worked out from its dock), with the format's `height` unless
  `height` is given; its `table` settings then change what they give
  (the tools send only the options changed from their defaults, so
  Rows, Group identical parts, Origin and Tags left alone keep the
  format's). A format whose widths or row height its letters do not fit
  is refused ("the sheet template's format for a parts list does not
  fit its text: …"). A property column the design lacks shows empty
  cells.

## Printable bearings

- **Parts list:** an airsoft bearing's balls are a purchased row of
  `parts_list` after the components' rows: `name` and `designation`
  `Airsoft ball 6 mm` (the bought diameter rounded), `quantity` the balls
  per bearing times the placements of the component they are in (its
  row's quantity; the root's once), `component` that component,
  `purchased` true, `features` the bearings; rows of the same designation
  in one component add up.

### BUILD: profile assemblies > Sources

The parts list (`parts_list`) has `supplier`, `part_number` and
`supplier_url` in every row: a BUILD part's from its source (the row's
own `part_number` first) and its designation with its values. Its
`supplier_parts` are the articles of the row its values match, whether the
row was chosen by `config` or by an option in `parameters`, also after
`build_edit`; none when they match no row (a length that is no row's). An
inserted library part's are as the library gave them when it was inserted
(a component's `library` record keeps them). A configuration row may
have its own `part_number` and `supplier_url`.

#### BUILD: profile assemblies > A part's automatic name > The standard a part is named by

A size can have a standard of several regions (`ISO 4014` and `JIS B 1180`;
the rows' `standards`, [docs/libraries.md](../../../../docs/libraries.md#standards-and-suppliers-of-rows)).
`standards_region` says by which of them a new part is named:

- The name is kept with the placed component, in its Build record:
  `"standard": {"name": "JIS B 1180", "region": "japan"}`, without `name`
  where the row had none. `designation` in `build_parts`, the component's
  name, `parts_list` (`designation`, `library.standard`) and `build_cut_list`
  follow it, on any computer. Parts of one size named by two standards are two
  rows of the cut list. A design without the field shows what it did.

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

## Text options of a placed part

- **Lists.** The designation writes an option's text for `{Size}`
  (`HEB 200 EN 10365, Steel S355J2, L=500`), in `build_parts`,
  `build_cut_list`, `parts_list` and the part's automatic name. A cut
  list row of such a part has `size` (`Size HEB 200, Material Steel
  S355J2`), and parts of other texts are other rows with stock of their
  own (`Beam (Size HEB 200, Material Steel S355J2)`). A timber member
  that its row names has `size` only with a text of its own. In
  `parts_list` each option's `value` in `options` is its text. The Build
  workspace's lists and their exports show these answers.

## Piping

**Lists.** A pipe's `designation` in `parts_list` gives its size, material
and cut length (`Press pipe 22, Stainless steel, 500 mm`): the library's
designation first, then what it does not say already. `build_cut_list` has a row for every pipe of its own size,
material and length, without stock.
