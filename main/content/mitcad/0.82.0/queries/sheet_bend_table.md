{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sheet_bend_table",
  "type": "reference",
  "url": "/mitcad/0.82.0/queries/sheet_bend_table.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.82.0/queries/sheet_bend_table.json)

Bend tables and unfold equations \> \`sheet\_bend\_table\` query

## Native reference text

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
