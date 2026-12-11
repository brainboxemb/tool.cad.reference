{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "table_csv_preview",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/table_csv_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/table_csv_preview.json)

Tables as CSV

## Native reference text

Tables as CSV

| | Fields | Result |
|---|---|---|
| query `table_csv_preview` | `name`, `csv` | what `import_table_csv` would do; nothing changes |

## Tables as CSV

The preview and the import answer:

```json
{"query": "table_csv", "name": "Screws"}
{"query": "table_csv_preview", "name": "Screws", "csv": "Size [Text];d [mm]\r\nM5;5\r\n"}
{"cmd": "import_table_csv", "name": "Screws", "csv": "Size [Text],d [mm]\r\nM5,5\r\n"}
```

Tests: `tables_csv::tests` (names and units of the header, semicolons and
decimal commas, units in cells, inferred columns, refused cells, files
that are no table, export and import of every unit kind, free names),
`tables_csv_tests` (in the model: a round trip with every unit kind into
the same and another design, a `;`-separated file, units in cells,
inferred and renamed columns, refused cells refusing the import, a
changed cell changing its parameter in one undo step, a key in use that
disappears refusing the import with both failing parameters, a table
with a parameter's name), `api::tables_csv::tests` (the queries and the
command).
