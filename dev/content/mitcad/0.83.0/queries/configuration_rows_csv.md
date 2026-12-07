{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "configuration_rows_csv",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/configuration_rows_csv.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/configuration_rows_csv.json)

Filling a closed table

## Native reference text

Filling a closed table

| | Fields | Result |
|---|---|---|
| query `configuration_rows_csv` | none | `csv`: the rows as CSV, `rows`: their number |

## Filling a closed table

The preview and the import answer:

```json
{"query": "configuration_rows_csv"}
{"query": "configuration_rows_csv_preview", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
{"cmd": "import_configuration_rows_csv", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
```

**Add Option on a closed table with rows** is `set_configurations` with
the option in `options` and every row's value of it (the application gives
each row the parameter's current value, a parameter column keeps its
rows' values): a closed table refuses an option that a row has no value of
(`M3: no value for Color`).
