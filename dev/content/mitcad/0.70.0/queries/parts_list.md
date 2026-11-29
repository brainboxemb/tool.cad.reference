{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "parts_list",
  "type": "reference",
  "url": "/mitcad/0.70.0/queries/parts_list.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.70.0/queries/parts_list.json)

Component libraries \> Library parts

## Native reference text

Component libraries > Library parts

| Query | Result |
|---|---|
| `parts_list` | `rows`, one per component other than the root in the order they were made: `component`, `name`, `designation` (a library part's, else the name), `quantity` (how many times the design places it, through every occurrence of the components it is in), `linked`, `library`, `version`, `config`, `license`, `authors`, `url` (with `properties`, a list of keys `Key` or `Set/Key`: each row's `properties`, the text of each key's value or null; [Properties](#properties)) |

Options of inserted components

| Query | Fields | Result |
|---|---|---|
| `library_parts`, `parts_list` | | a component with options has `options`: `part`, `source`, `config`, `parameters` (its values as written: the part's own expression, or the name of the design's parameter), `row`, `designation`, `error` (the rule a bound value breaks, or why the source cannot be made; null) and `options` (as the `configure` query's) |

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
| `parts_list` | none | the components the view shows, each once with how many of its occurrences the view shows; numbered |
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
sortable as any column), `property_search` (`Kind = Sheet metal`).

**The `parts_list` query** gives each row its `kind` (a row of one body
of a component of several says that body's kind) and takes a filter:

| Field | |
|---|---|
| `kind` | kinds (`["Sheet metal", "Imported"]`, any case): only rows of these; every kind when empty or left out. A kind that is none is refused (`there is no kind Gadget; the kinds are Sheet metal, ...`) |

```json
[{"query": "parts_list", "properties": ["Kind"], "kind": ["Sheet metal"]},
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
