{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "parameters_csv_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/parameters_csv_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/parameters_csv_preview.json)

Parameter commands and queries \> Parameters as CSV

## Upstream example (not replay-verified)

```json
{
  "csv": "name,expression,comment\r\nwidth,40 mm,the plate's width\r\n",
  "query": "parameters_csv_preview"
}
```

## Native reference text

Parameter commands and queries > Parameters as CSV

| Query | Fields | Result |
|---|---|---|
| `parameters_csv_preview` | `csv` | what `import_parameters_csv` would do (the answer below); nothing changes |
