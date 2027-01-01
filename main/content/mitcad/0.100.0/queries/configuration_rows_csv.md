{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "configuration_rows_csv",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/configuration_rows_csv.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/configuration_rows_csv.json)

Configurations: options, rows and rules \> Filling a closed table

## Native reference text

Configurations: options, rows and rules > Filling a closed table

| Query | Fields | Result |
|---|---|---|
| `configuration_rows_csv` | none | `csv`: the rows as CSV, `rows`: their number |

### Configurations: options, rows and rules > Filling a closed table

```json
{"query": "configuration_rows_csv"}
{"query": "configuration_rows_csv_preview", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
{"cmd": "import_configuration_rows_csv", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
```

The file is read as a table CSV is ([Tables as CSV](#tables-as-csv): UTF-8,
RFC 4180 quoting, semicolons, units in the header's brackets, decimal
commas, inferred columns, free names, at most 10 000 rows and 100
columns).
