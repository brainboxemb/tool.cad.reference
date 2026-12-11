{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "parts_list",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/parts_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/parts_list.json)

Component libraries \> Library parts

## Native reference text

Component libraries > Library parts

| Query | Result |
|---|---|
| `parts_list` | `rows`, one per component other than the root in the order they were made: `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `authors`, `url` (with `properties`, a list of keys `Key` or `Set/Key`: each row's `properties`, the text of each key's value or null; [Properties](#properties)) |

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `parts_list` | (mitcad#2691) | components with options count in one row by source, values (per-occurrence ones left out) and designation |
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

## A whole design linked with its components

`insert_component` linked (the default) of a whole design that has
components (no `parts`, not a library part; with `parameters` or
`config` too, see Options below) keeps the design's structure, read only, so that its occurrence can be made
Flexible ([Flexible subassemblies](#flexible-subassemblies-mitcad1793))
and moves as a flexible copy does:

- **Options (mitcad#2695).** With `parameters` (values of the design's
  user parameters, expressions of **this** design's parameters or
  constants) or `config` (a row; alone it is `parameters: {}`) the design
  is kept as a source in `library_sources` (as a design linked with
  options without components is) and read configured: its row, the
  values, the cascade of its rules (constants move, `moves`), a closed
  table's row setting its other parameters, its bindings settled; then
  read as above. The link's `tree.options` records `source`, `config`
  (null: the default row), `parameters` (option → expression text, after
  the cascade's moves; a number given is written in the parameter's unit,
  `450 mm`), `values` (the values they had, numbers as mm or rad, texts as
  they are) and `error` (null, or why the design is not read in the
  values now). The first component of a file is named after it (`slide`);
  an insert of the same file (the same link path) in the same `config`
  and `parameters` texts places another occurrence of that component;
  other options make a new component named after the row (`slide (L450)`,
  made unique). A copy with options is refused as before. Chosen parts
  with options, and `set_link_parts` of a design linked with options, are
  read in the options since mitcad#3958
  ([Chosen parts in a preset](#chosen-parts-of-a-design-linked-in-a-preset-mitcad3958)).
  - `set_component_parameters` (`component`, `parameters` with null
    dropping a value, so that the row's holds, no error when there is
    none; `config`) configures the kept source again (a design linked
    without options yet reads its file and keeps it) and updates the tree
    in place as Update Link does: uids stay, so a flexible occurrence's
    own values stay within the new limits and joints of this design on
    its parts hold. One undo step, `Change Options of slide`; the answer
    as for a derived part, `part` being the linked component's base
    feature.
  - **Bound values.** An edit of this design's parameters that changes
    the values of a design linked with options reads it again in its
    options in that undo step. A value its rules or closed table do not
    allow (or one that cannot be evaluated) leaves the tree as it was and
    sets `error` (the rule in words, `refused`'s `text`); the edit itself
    goes through (decision 11). A later value that is allowed reads it
    again and clears the error.
  - **Read again** (Update Link, Update All Links, opening): a changed
    file becomes the kept source and is read in the options; when a
    bound value breaks its rules now the tree stays, the options take the
    new source with the `error`, and `messages` says so.
  - **Queries.** The `components` query gives the linked component of a
    tree `link_options`: `config`, `parameters`, `row` (the row its values
    match, null when none), `closed` (mitcad#2691: whether the source's
    rows are its only combinations; an open table's rows are presets) and
    `error`; null for a tree without options.
    `configure` with `component` (and an optional `config` to try),
    `library_parts`' and `parts_list`'s `options` give its options as a
    derived part's (`part` its base feature). `link_parts` gives a file's
    `rows` and `default_row`. `links` gives it `options` true.

### Weld > The `welds` query

`parts_list` and `build_cut_list` take `"welds": true`: their answers then
carry the same rows as `welds` beside their own (the Bill of Materials'
and the cut list's exports list the welds after their tables).

## Gear Drive: housing, lists, edit in place and the worm drive

**The lists.** Each component placed in a drive's component (its gears,
the carrier, the rack, the housing) has `gear_drive` (`component`,
`name`: the drive's) in the `parts_list` query's rows, in every view,
and so in the Cut List's `other` rows (`build_cut_list`); the structured
view lists them under the drive's component. The drive's own row has
none.

## Purchased items of a design

- **The bill of materials** (`parts_list` in each view, as the bearings'
  airsoft balls are, [Printable bearings](commands-2.md#printable-bearings)):
  each item whose quantity is more than 0 is a purchased row after the
  components' rows, of the part it belongs to: the design's own of the
  root, once; those of an inserted design (with options or without, and
  of the components inside one, mitcad#2941) of its component,
  `quantity` the item's per placement times the component's placements
  at any depth (its row's quantity), so two placements double it. Identical rows (the
  same designation, length, supplier and part number in one component)
  add up. A row has `name` and `designation` the item's designation, with
  the length of an item cut to one (`Hinge pin, 98 mm`), `purchased_item`
  the item's own designation, `length` (mm, when it has one), `supplier`,
  `part_number`, `supplier_url`, `purchased` true, `features` empty, `kind`
  `Library part` and `bom_structure` `Purchased`. The structured and the
  parts-only views list the purchased rows right below the design, after
  its other rows, numbered after them. An item whose expressions give
  nothing (a parameter its design no longer has) is left out of the list;
  the query says why.

## Decimals of physical properties

- **A drawing's parts list** (mitcad#3370): a column naming a property
  of a row's component whose value is a mass, area or volume number (its
  `Mass` column, stored or computed) takes them, as a title block does: a
  mass of 1.2 kg reads `1.20 kg`; a `Mass` stored as text is reproduced
  as written. Exported drawings draw the same cells. Code:
  `Document::component_property_text_for_list`, used by the parts list's
  cells in `core/model-api/src/drawing_tables.rs`; the `parts_list` query
  (the Bill of Materials) keeps its texts.

## Bill of Materials editing

Each `parts_list` row (every view) of one owner has `owner`: its
component's id (`C3`, shared by its occurrences) or, for a body listed on
its own, the body's (`F7.b0`); and `edit`: `part_number`, `supplier` and,
in `properties`, each column's key, each the `{set, key}` to
`set_property` with that owner (the set the owner stores it in, its own
sets first; else the set `Set/Key` names; else the set the design keeps
that key in; else `Identity`), or null for a value worked out or a
library's alone (`Computed`, `Library`, `Mass`, `Designation`, `Version`…),
which stays read-only. A row combining several owners (Group identical
parts) has `owners`, their count, and no `edit`.

### Component libraries > Standards and suppliers of library rows

- **`parts_list`**: each row adds `supplier_parts` and
  `supplier_parts_text` (`Würth 0084 6 8 (8.8 zinc-plated); …`, the
  parts lists' "Supplier part numbers" column).

### BUILD: profile assemblies > Sources

The parts list (`parts_list`) has `supplier`, `part_number` and
`supplier_url` in every row: a BUILD part's from its source (the row's
own `part_number` first) and its designation with its values; an
inserted library part's as the library gave them when it was inserted
(a component's `library` record keeps them). A configuration row may
have its own `part_number` and `supplier_url`.

### BUILD: profile assemblies > End caps

- `build_cut_list` lists the plates apart, in `plates`: `designation`
  (`Plate 40 x 40 x 5`, a disc's `Plate D46.3 x 5`), `width`, `height`,
  `thickness`, `area` (mm²), `disc`, `material` (the members' species, if
  any), `quantity`, `mass` (each, kg, by the members' density),
  `components` and `members`; the caps are not among its `other` parts.
  The parts list (`parts_list`) gives each cap that designation, and the
  cap's body takes its member's material and look.

## Printable bearings

- **Parts list:** an airsoft bearing's balls are a purchased row of
  `parts_list` after the components' rows: `name` and `designation`
  `Airsoft ball 6 mm` (the bought diameter rounded), `quantity` the balls
  per bearing times the placements of the component they are in (its
  row's quantity; the root's once), `component` that component,
  `purchased` true, `features` the bearings; rows of the same designation
  in one component add up.

## Tables on drawing views

| `type` | Picks | What it is |
|---|---|---|
| `hole_table` | none, or one point: its origin | the round holes of the bodies the view shows that the view sees end on (`Kernel::round_holes`, with the threads of the `threads` query, as File › Export Drawing finds them), where it shows them (in a detail's circle, beside breaks, behind a section's plane), tagged in the view beside each hole and listed |
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows, and the parts to buy of what it shows (purchased items of designs, a printable bearing's balls, mitcad#2941: [Purchased items of a design](commands.md#purchased-items-of-a-design-mitcad2913)); numbered |
| `balloon` | one: an edge or a face of a component's body | that component's number in a parts list, in a circle on a leader to the pick |

`add_drawing_annotation` takes a table's place, `at` (its upper left
corner on the sheet, mm; needed), and `table`, its settings:

- `columns`: the columns shown, in order. A hole table's: `tag`, `x`,
  `y`, `size` (`Ø6.6`, with a counterbore or countersink), `depth`
  (`THRU` or the depth), `thread` (the designation, `-` without). A
  parts list's own: `item`, `quantity`, `name` (a library part's
  designation, else the component's name), `part_number` (the parts
  list's: the component's own `Part number`, else its library or BUILD
  entry's, mitcad#2138), `description`
  (the property `Description`), `material` (the computed `Material`);
  any other column is a property of the components, `Key` or
  `Set/Key`, as the `parts_list` query's `properties` give them (its
  header the key in capitals). Left out: all of a hole table's; `item`,
  `quantity`, `name`, `description`, `material` of a parts list's.

### Flex > Queries

| Query | Fields | Result |
|---|---|---|
| `flex` | `uid`; `preview` (default false: true reads the previewed definition's evaluation instead, the uid left out for a previewed `add_feature`); `frames` (default false) | below |
| `flex_items` | | every Flex item before the timeline marker, in timeline order: `{"uid", "name", "item" (its name), "type" (its origin's id, when it has one), "body", "length", "length_parameter" (the name of the parameter that holds it), "mass" (grams, when the item has a mass per length), "warnings" (how many)}`; the rows of a cut list. The `parts_list` query's row of an item's body has the item's name as its `designation`, and `flex` (the item's uid), `length` and `flex_type` (its origin's id) beside it; the body's computed properties have its `Length` |
| `end_ports` | `feature` (optional: only that Pipe's or Flex item's), `body` (optional: only the ports of that body, the one under the pointer; only its faces are looked at), `occurrence` and `context` (optional: where the ports' component was picked, as a node's `on`), `component` (optional, with `occurrence`: the component of the item that will use the ports; the active one when left out) | [End ports](#end-ports) |
| `flex_types` | `text` (optional: only the types whose name or id holds every word), `project` (optional: the project's folder, for the project's types) | [Flex types](#flex-types) |

## Bill of Materials kinds and the Sheet Metal list

Kind is usable wherever properties are: a `parts_list` query's
`properties` column (`Kind`), a drawing parts list's column (`Kind`,
sortable as any column), `property_search` (`Kind = Sheet part`).

**The `parts_list` query** gives each row its `kind` (a row of one body
of a component of several says that body's kind) and takes a filter:

| Field | |
|---|---|
| `kind` | kinds (`["Sheet part", "Imported"]`, any case; `Sheet metal` reads as `Sheet part`): only rows of these; every kind when empty or left out. A kind that is none is refused (`there is no kind Gadget; the kinds are Sheet part, ...`) |

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet part"]},
 {"query": "sheet_metal_list"},
 {"cmd": "add_cut_sheet", "flat": true,
  "bodies": [{"body": "F3.b0", "count": 1}, {"body": "F6.b0", "count": 2}]}]
```

The application's Bill of Materials window has the filter and a Sheet
Metal tab ([app/COMMANDS.md](../../../app/COMMANDS.md), *Cut List and Bill
of Materials kinds*). Tests: `core/model-tests/sheet/src/bom_kind_tests.rs`
(the kinds of sheet-metal, imported, solid, mixed and subassembly
components, as the property, the rows and a search; the BOM Structure's
default, an override, a value refused, the filters; the Sheet Metal list of a
two-part assembly, one part placed twice; a cut sheet with two flat
patterns, one seen from its back, writing their developed outlines to DXF
and SVG, a solid refused and parts whose body is gone warned of),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal and a library cap Purchased, the user's choice over the library's),
`tools/ui-bom-kinds-test.sh` and `app.ui-windows-bom-kinds` (the shared
`tools/ui-scripts/bom-kinds.mitcad-ui`).

## BOM Structure and the Bill of Materials' views

**The `parts_list` query** gives each row its `bom_structure` and takes:

| Field | |
|---|---|
| `bom_structure` | structures (`["Purchased"]`, any case): only rows of these; every one when empty or left out. A structure that is none is refused (`there is no BOM Structure Ghost; the structures are Normal, ...`) |
| `view` | `list` (default: every component, as before), `structured` (as the assembly nests them) or `parts` (the parts the design is made of). Another is refused (`there is no view tree; ...`) |

```json
[{"cmd": "set_property", "owner": "C2", "set": "Bill of Materials", "key": "BOM Structure", "value": "Phantom"},
 {"query": "parts_list", "view": "structured", "properties": ["BOM Structure"]},
 {"query": "parts_list", "view": "parts", "bom_structure": ["Purchased"]}]
```

The application's Bill of Materials window has the view and the filter
([app/COMMANDS.md](../../../app/COMMANDS.md), *BOM Structure and the Bill
of Materials' views*). Tests: `core/model-tests/drawing/src/bom_structure_tests.rs`
(a small assembly with one component of each structure: the structured
and parts-only views' rows, quantities, numbers, masses and totals, a
structure changed; a drawing's parts list at both levels and its
balloons), `core/model-tests/sheet/src/bom_kind_tests.rs` (the default, an
override, a value refused, the filter),
`core/model-tests/build-frames/src/bom_kind_tests.rs` (a BUILD profile
Normal, a library cap Purchased), `tools/ui-bom-structure-test.sh` and
`app.ui-windows-bom-structure` (the shared
`tools/ui-scripts/bom-structure.mitcad-ui`: a subassembly set to
Inseparable, Phantom and Reference and both views changing).
