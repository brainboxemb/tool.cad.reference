{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "bend_table",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/bend_table.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/bend_table.json)

Bend Order

## Native reference text

## Bend Order

The order a press brake makes a sheet's bends in, numbered from 1, kept
with the sheet's Flat Pattern item (`FlatPatternDef::bend_order`, file
field `bend_order` of its `flat_patterns` entry, left out while the order
is automatic). Only the bends with a line on the Flat Pattern are numbered
(those the bend table lists). Code: `core/model/src/sheet/bend_order.rs`,
`document/flat_patterns.rs`.

- **Automatic order** (no order set): from the outside in, the bend whose
  line lies farthest from the middle of the blank's bounds first (the
  distance from that point to the line through each piece of the bend's
  centre line, the farthest piece's); bends as far out (within 0.01 mm)
  by the length of their lines, the shorter first, then by id. It does
  not depend on the viewed side.
- **A set order** lists bends; the order in force is its bends that the
  sheet still has, in its order, then the others in their automatic
  order. So a bend removed later is passed over and the others close up,
  and a bend added later takes the next number.
- **`set_bend_order`**:
  `{"cmd": "set_bend_order", "body": "F3.b0", "bends": [{"feature": "F6", "slot": 0}, {"feature": "F4", "slot": 0}], "first": 1}`:
  the bends given take the numbers from `first` (1 when left out) on, in
  the order given; the other bends keep their order around them (one bend
  with `first` moves it to that number). The whole order in force is
  kept, with a new Flat Pattern item's settings when the body has none.
  `{"cmd": "set_bend_order", "body": "F3.b0", "automatic": true}` takes the
  order away (nothing to do when the body has no item). One undo step
  (`Bend Order`, `Automatic Bend Order`); the same order again is none.
  The answer is `bend_order`: `[{"number": 1, "bend": {...}}, …]`, the order
  in force. Refused in words: a pick that is no bend with a line on the
  Flat Pattern, a bend picked twice, a `first` that leaves the picks no
  room (`the first number of the picked bends is from 1 to 3: the sheet's
  bends are numbered up to 4`), no bends without `automatic`, `automatic` with bends or
  `first`, and a body that is no sheet or whose Flat Pattern cannot be
  made (the Flat Pattern's refusal). An MCP model command.
- **The `flat_pattern` query** of a valid pattern has `bend_order`:
  `{"set": false, "bends": [{"number": 1, "bend": {"feature": "F5", "slot": 0}}, …]}`
  (`set` whether an order is kept), and its `settings` the kept
  `bend_order`.
- **The `bend_table` query**: `{"query": "bend_table", "body": "F3.b0"}`
  (optional `reference_side`) answers what `export_bend_table` writes in
  JSON, without a file: `bends` and `rows`, in the bend order, each row
  with `order`, its bend's number. `export_bend_table` writes its rows in
  the bend order too, `order` the last CSV column (commands-2.md, "Bend
  table export").
- **Drawings**: a Flat Pattern view's bend notes start with the bend's
  number (`1: UP 90° R3`); the `drawing` query lists its `bend_lines` in
  the bend order, each with `number`. A table annotation `bend_table`
  (`add_drawing_annotation` with `at` and an optional `table`, as a hole
  table; no picks) lists the bends of the Flat Pattern its view shows, a
  row per bend in the bend order: the columns `order`, `direction` (`UP`,
  `DOWN`), `angle` (`90°`) and `radius` (in the sheet's units), any of
  them in any order (`columns`), sorted by `order` unless `sort` names
  another, its title `BENDS (mm)` unless `title` is given; tags, origin,
  levels and grouping are refused. A view that shows no Flat Pattern is
  refused (`a bend table lists the bends of a Flat Pattern: this view
  shows no Flat Pattern; …`). Its `drawing` query entry has `columns`,
  `available`, `sort`, `rows` and `cells` (the rows' texts). Code:
  `core/model-api/src/drawing_bend_table.rs`, `drawing_flat.rs`
  (`bend_numbers`), `tables_def.rs` (`BEND_COLUMNS`, `check_bends`).
- **Unchanged**: the order is not part of the Flat Pattern's evaluation
  (its fingerprint leaves it out, as `shown`): the developed blank, its
  bend lines and its DXF file are the same with any order or none.

Tests: `core/model-tests/sheet/src/sheet_bend_order_tests.rs` (the
automatic order of a bracket's four bends, a set order with a bend
removed and bends added, picks moved to their numbers and the refusals,
the bend table's rows and CSV column; on the mock kernel the command's
refusals in words, the order saved and opened with the Flat Pattern and
the same blank and DXF with it), `cli.sheet_bend_order`
(`tools/cli/tests/sheet_bend_order.json`, OCCT: a 100 x 60 bracket with
four flanges in its automatic order and two set orders through the
`bend_table` and `flat_pattern` queries and a drawing's Flat Pattern view
with its numbered notes and a bend table; a bend deleted and one added),
`cli.drawing_flat_pattern_view` (the numbered note), and
`app/tests/drawing_tools.cpp` (the Bend Table tool).


## Bend tables and unfold equations

Two more allowance methods of `sheet_rules` (and of a fold's own
`allowance` on `sheet_flange`, `sheet_bend` and `sheet_fold`), beside
those of [Sheet process profiles](commands-2.md#allowance-methods). Each gives a fold
its flat length `A` at the fold's own angle; the fold engine takes the
effective K-factor `(A / |angle| - r) / t` from it, as for every method,
so the Flat Pattern, its DXF, `export_bend_table` (its `k_factor` and
`allowance_mm` columns) and a drawing's flat pattern view follow the
chosen method. The `sheet_bodies` query names it in `allowance`
(`bend_table`, `equation`; `k_factor` is null), and the browser's rules
row says "bend table" or "unfold equation".

## Fillet and Chamfer on sheet corners away from bends

An ordinary `fillet` of constant radii, or `chamfer` of equal distances,
on a valid sheet whose edges are all thickness edges at panel corners
(`sheet_reference` names each as a `corner`, with `straight: true`) and
none beside a bend now also rounds or bevels them in the developed outline
as `sheet_corner_round` and `sheet_corner_chamfer` do, when each corner
lies between two straight boundaries of its panel that no seam or bend
tangent line joins: for example the inside corners at the back of a
flange's rectangular relief. The body stays a sheet: `sheet_state` is
`valid`, `sheet_unfold`, `sheet_refold`, `sheet_bend`, `sheet_fold`,
`sheet_perforate`, `flat_pattern`, `export_flat_pattern_dxf`, the
`bend_table`, a drawing's Flat Pattern view and a nested cut sheet have
the rounded or bevelled corners. The result is the ordinary feature's own
shape, so the feature does not warn. A round or bevel larger than the
corner's sides fails with the limit in words (`Fillet1 cannot round a
corner of the sheet through its thickness: the round is larger than the
sides of the corner allow; make it smaller.`, `… cannot bevel … the
chamfer is longer than …`). Corners on a seam or a bend's tangent line,
or on an arc, and selections with an edge of a face's surface go on as
before: the ordinary feature, re-derived by the sheet-domain adapter or
kept as an overlay.
