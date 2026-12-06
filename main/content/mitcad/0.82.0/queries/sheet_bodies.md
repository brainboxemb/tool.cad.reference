{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sheet_bodies",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/sheet_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/sheet_bodies.json)

Sheet process profiles \> Commands by profile

## Native reference text

### Commands by profile

`{"query":"sheet_process"}` (optional `component`, the active one when
left out; MCP read-only) gives the profile of the component's newest sheet
rules at the marker, else of its material, and the commands the profiles
filter:

```json
{"component":"C0","rules":"F1","process":"board","label":"Board","source":"rules",
 "commands":[{"command":"sheet.corner_relief","available":false,
   "reason":"Corner reliefs are for metal sheet; this part's sheet rules are for board."},
  {"command":"sheet.glue_flap","available":true}, …]}
```

`source` is `rules`, `material` or `default`. Without sheet rules every
command is available. The reason is in words, as the disabled command's
tooltip shows it. Filtered: Corner Relief and Hem (metal); Glue Flap, Standard Box
and Export Die Line (board); Finger Joint, T-Nut Slot, Kerf Bend and Flat
Pack (laser sheet). The other sheet commands are offered
for every profile.

`sheet_bodies` adds `allowance` (the method's type), `process` and `kerf`
to each body; `k_factor` is null for another method than a K-factor.


## Bend tables and unfold equations

Two more allowance methods of `sheet_rules` (and of a fold's own
`allowance` on `sheet_flange`, `sheet_bend` and `sheet_fold`), beside
those of [Sheet process profiles](#allowance-methods). Each gives a fold
its flat length `A` at the fold's own angle; the fold engine takes the
effective K-factor `(A / |angle| - r) / t` from it, as for every method,
so the Flat Pattern, its DXF, `export_bend_table` (its `k_factor` and
`allowance_mm` columns) and a drawing's flat pattern view follow the
chosen method. The `sheet_bodies` query names it in `allowance`
(`bend_table`, `equation`; `k_factor` is null), and the browser's rules
row says "bend table" or "unfold equation".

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
