{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sheet_bodies",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/sheet_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/sheet_bodies.json)

Bend tables and unfold equations

## Native reference text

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

```json
{"type":"bend_table","values":"allowance","rows":[
  {"thickness":2,"radius":0.5,"angle_deg":90,"value":2.5},
  {"thickness":2,"radius":0.5,"angle_deg":135,"value":3.6}]}
{"type":"bend_table","preset":"steel"}
{"type":"bend_table","csv":"thickness_mm,radius_mm,angle_deg,allowance_mm\n2,0.5,90,2.5\n"}
{"type":"equation","expression":"angle * (radius + 0.44 * thickness)"}
```

**Bend table.** `rows` hold plain numbers, not parameters: `thickness`
and `radius` (the inside radius) in mm, `angle_deg` the bend angle in
degrees (90 for a right angle, without a sign), and `value`. `values` is
`allowance` (the default, left out when written: the flat length of the
fold) or `deduction` (the allowance is `2 (r + t) tan(angle / 2) -
value`, for folds below 180°). A fold takes the rows' value as follows,
the thickness first, then the radius, then the angle: rows whose key is
the fold's (within 1e-6) narrow the table to them; else the rows of the
nearest key below and above are both taken and the value is linear
between them. So a fold that is a row gets that row's value exactly. A
fold outside the rows is refused in words, naming the range it misses
("the bend table does not reach a fold of 2 mm sheet with an inside
radius of 0.5 mm bent 90°: its inside radii for 2 mm sheet run from 1 to
4 mm"). The rules check their own thickness and bend radius at 90° (within
the rows' angles) and warn with that message; the features whose folds
miss the table fail with it.

A command may give, in place of `rows`:

- `preset`: a table MitCad ships, `steel`, `stainless_steel` or
  `aluminium`. Its rows are copied into the rules when the command runs,
  so a later version's tables do not change a saved design; `preset`
  stays as the table's name while the rows are the shipped ones, and is
  dropped when other rows are given. The shipped tables are allowances
  at 5°, 90° and 180° by the correction factor of DIN 6935 (neutral
  surface at `k t / 2` from the inside, `k = 0.65 + 0.5 lg(r / t)`, 1 from
  `r / t = 5`), to three decimals, over usual thicknesses (0.5 to 6 mm)
  and inside radii (0.5 to 8 mm): starting values to replace with
  measured ones.
- `csv`: a table's CSV text (the import). The header names the columns
  `thickness`, `radius`, `angle` and one of `allowance` and `deduction`
  (any order and case, `_mm`, `_deg`, ` (mm)` or ` (deg)` after the name
  allowed); a line per row; commas, semicolons or tabs between cells (with
  semicolons or tabs a decimal comma is read); empty lines and lines
  starting with `#` skipped. The text is read into `rows` and `values`
  and not kept. A cell that is not a number is refused with its line
  ("line 3 of the bend table's CSV text has no radius").

The rows are checked when the command runs and when the rules evaluate:
at least one; finite numbers; thickness above 0, radius 0 or more, angle
above 0° and below 360° (below 180° in a table of deductions); allowances
above 0; no two rows of one fold with different values. `Allowance::settle`
(`core/model/src/features/sheet.rs`), run by `Document::resolve` for
every command that adds or edits these features, does the reading and
checking, so a wrong table is refused when it is entered.

**Unfold equation.** `expression` is an expression of the parameter
language ([the expression rules](../../expr/src/lib.rs)) with three
names: `thickness` and `radius` (lengths) and `angle` (the fold's angle,
without its sign). Its result is the fold's flat length: a length, an
angle times a length (an arc, so `angle * (radius + 0.44 * thickness)` is
the K-factor 0.44 exactly), or a plain number in mm. It is checked when
the command runs, by evaluating it for a sample fold (2 mm sheet, 2 mm
radius, 90°): an expression that does not read, uses another name ("the
unfold equation uses “thicknes”: it may use thickness, radius and angle
only") or gives no length is refused. A fold for which it gives 0 or less
is refused in words. Rolled (curved) faces need a K-factor with either
method.

### `sheet_bend_table` query

`{"query":"sheet_bend_table"}` (MCP read-only) lists the shipped tables;
with one of `rules` (sheet rules whose allowance is a bend table),
`allowance` (an allowance as the rules take it, with `rows`, `preset` or
`csv`: what a panel has) or `preset` (a shipped table's id) it also gives
that table (the export), settled as a command would settle it:

```json
{"query":"sheet_bend_table","rules":"F1"}
{"presets":[{"id":"steel","label":"Steel","rows":264},…],
 "values":"allowance","preset":"steel","rows":[{"thickness":0.5,"radius":0.5,"angle_deg":5,"value":0.058},…],
 "csv":"thickness_mm,radius_mm,angle_deg,allowance_mm\r\n0.5,0.5,5,0.058\r\n…"}
```

Rules of another method are refused ("the allowance is a k factor, not a
bend table").

### In the application

Sheet Rules (and a Face's or Contour's own rules) offer **Bend Table** and
**Equation** under **Allowance** ([app/COMMANDS.md](../../../app/COMMANDS.md#sheet-rules-bend-table-and-equation-mitcad3122)).

Code: `core/model/src/sheet/allowance_table.rs` (rows, interpolation, CSV,
shipped tables, the equation), `core/model/src/features/sheet.rs`
(`Allowance::BendTable`, `Allowance::Equation`, `settle`,
`fold_allowance`, `sample_angle`), `core/model/src/document.rs`
(`resolve`), `core/model-api/src/sheet_bend_allowances.rs` (the query),
`app/commands/SheetCommands.cpp` (the panel). Tests:
`core/model/src/sheet/allowance_table_tests.rs` and
`core/model/src/features/sheet_allowance_tests.rs` (`core.model`),
`core/model-tests/sheet/src/sheet_bend_allowance_tests.rs` (mock kernel:
refusals when entered, presets, CSV, the query, the browser's method),
`tools/cli/tests/sheet_bend_table_equation.json` (ctest
`cli.sheet_bend_table_equation`, OCCT: a row's exact allowance, linear
between rows, a table of deductions, the shipped steel table, a fold
outside the table, an equation equal to the K-factor giving the K-factor's
flat pattern, and the K-factor's again after).


## Discard History

- **Left alone:** linked and library components (refused: *a linked
  component is left alone: …*), BUILD parts (a derived part, a bound
  length, an edge frame: `build_parts`) and sheet metal bodies
  (`sheet_bodies`), with every feature they need and every feature that
  sets them; `left_alone` says it in words.

### Sheet-metal command UI and Flat Pattern DXF > DXF export

With `folds` (mitcad#2442), a pattern laid flat by triangulation also has
the lines its triangles fold along on `BEND_UP` and `BEND_DOWN`
([Approximate development by
triangulation](#approximate-development-by-triangulation-mitcad2442)).
All four (five) layers are declared even when empty. Coordinates are the
pattern's frame (the fixed panel's material axes on the viewed side; `back`
mirrors `x`), so the drawing stays put when the body is edited, and are
written in `units` (the design's length unit when left out, mitcad#1408;
`mm`, `cm`, `m`, `in`, `ft` and the other units `set_units` reads; `unit` is
its older name) with `$INSUNITS` and `$MEASUREMENT` set
([DXF units](commands.md#the-length-unit-of-dxf-exports-mitcad1408)).
`version` is `r2000` (default) or `r12`. The answer has `path`, `body`, `unit`
and `units` (both the unit written), `stationary`, `reference_side`, `entities`, `layers` (`name`, `entities`),
`bends` (`up`, `down`) and `bounds` (in the unit). `mitcad-cli export-flat`
runs it; MCP's `model_export` takes `format: "dxf"` with `flat_pattern` (the
body) instead of `sketch`. The `sheet_reference`, `sheet_seam` and
`sheet_bodies` queries are MCP read-only queries, and the sheet feature types
and `set_flat_pattern`/`remove_flat_pattern` are MCP model commands.

#### Contour Flange, Convert to Sheet Metal and Perforate > Convert to Sheet Metal > Approximate development by triangulation

The feature informs how approximate the pattern is, for example "laid flat
approximately by 96 triangles: lengths along its edges differ from the
faces' by up to 0.012 mm, across it by up to 0.087 mm". The Flat Pattern
(`flat_pattern`) gives it as `approximation`: `method` (`triangulation`),
`triangles`, `edges` (the largest difference, mm, of a length along the
pattern's edges from the faces'), `across` (of a length across it: the
faces' lines between the edges, the straight lines between them, the
diagonals not laid), `seam` (opened at a seam) and `folds` (`start`, `end`
in flat coordinates and `angle` in degrees, positive folded towards the
side seen: where two triangles meet at 0.01° or more); `sheet_bodies`
gives it without the folds. `export_flat_pattern_dxf` with `"folds": true`
writes the fold lines on `BEND_UP` and `BEND_DOWN`. The folded body stays
as it was; sheet features refuse the sheet ("the sheet is laid flat
approximately, by triangulation"), `flat_point` has no place on the body
for it, and ordinary features take its sheet meaning away. The kernel
samples each face over its parameters (`Kernel::sheet_face_grid`). Tests:
`sheet/folded/triangulated_tests.rs`, `geometry.sheet_face_grid`, the CLI
fixture `sheet_convert_triangulated`, the UI test
`sheet-convert-triangulated`.

### Sheet process profiles > Commands by profile

`sheet_bodies` adds `allowance` (the method's type), `process` and `kerf`
to each body; `k_factor` is null for another method than a K-factor.
