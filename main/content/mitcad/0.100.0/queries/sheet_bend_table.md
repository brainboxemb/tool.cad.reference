{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_bend_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_bend_table.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_bend_table.json)

Queries \> sheet\_bend\_table

## Native reference text

### sheet_bend_table

The bend tables MitCad ships, and the table of a rules feature or an allowance,
for the Bend Table allowance method of [sheet_rules](#sheet_rules). An MCP
read-only query.

```json
{"query": "sheet_bend_table","rules":"F1"}
{"presets":[{"id":"steel","label":"Steel","rows":264},…],
 "values":"allowance","preset":"steel","rows":[{"thickness":0.5,"radius":0.5,"angle_deg":5,"value":0.058},…],
 "csv":"thickness_mm,radius_mm,angle_deg,allowance_mm\r\n0.5,0.5,5,0.058\r\n…"}
```

Without arguments it lists the shipped tables (`presets`: `id`, `label`,
`rows`). With one of `rules` (sheet rules whose allowance is a bend table),
`allowance` (an allowance as the rules take it, with `rows`, `preset` or
`csv`: what a panel has) or `preset` (a shipped table's id) it also gives that
table (the export: `values`, `preset`, `rows`, `csv`), settled as a command
would settle it. Rules of another method are refused (`the allowance is a k
factor, not a bend table`).

Code: `core/model-api/src/sheet_bend_allowances.rs` (`bend_table_json`).
Tests: `core/model-tests/sheet/src/sheet_bend_allowance_tests.rs` (the query).


#### Feature definitions > sheet_rules > Rules: bend table and unfold equation

The rows are checked when the command runs and when the rules evaluate: at
least one; finite numbers; thickness above 0, radius 0 or more, angle above 0°
and below 360° (below 180° in a table of deductions); allowances above 0; no
two rows of one fold with different values. `Allowance::settle`
(`core/model/src/features/sheet.rs`), run by `Document::resolve` for every
command that adds or edits these features, does the reading and checking, so a
wrong table is refused when it is entered. The
[`sheet_bend_table`](#sheet_bend_table) query lists the shipped tables and
gives a table (the export).
