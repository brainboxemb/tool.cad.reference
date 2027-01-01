{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "contour_roll_join",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/contour_roll_join.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/contour_roll_join.json)

Queries \> contour\_roll\_join

## Native reference text

### contour_roll_join

```json
{"query": "contour_roll_join", "sketch": "F5", "curves": ["c6"]}
```

Which sheet body a [sheet_contour_roll](#sheet_contour_roll) with this
profile (`sketch`, `curves`) would join: `{"body": "F3.b0"}`, or `{"body":
null}` when the profile is not one line or lies along no free straight edge
of a flat face of a valid sheet, on the edge's end face from one end of the
edge to the other (a sheet of a contour roll or a lofted flange is not
offered). The Contour Roll panel asks it when the profile is picked and gives
the roll that `body`.

Code: `core/model/src/document/flat_patterns.rs` (the query),
`core/model/src/sheet/folded/roll.rs` (the edge). Tests: the query in
`tools/cli/tests/sheet_contour_roll_join.json` (ctest
`cli.sheet_contour_roll_join`).
