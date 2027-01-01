{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "table_csv_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/table_csv_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/table_csv_preview.json)

Tables \> Tables as CSV

## Native reference text

Tables > Tables as CSV

| Query | Fields | Result |
|---|---|---|
| `table_csv_preview` | `name`, `csv` | what `import_table_csv` would do (the answer below, without `moves`); nothing changes |

### Tables > Tables as CSV

```json
{"query": "table_csv", "name": "Screws"}
{"query": "table_csv_preview", "name": "Screws", "csv": "Size [Text];d [mm]\r\nM5;5\r\n"}
{"cmd": "import_table_csv", "name": "Screws", "csv": "Size [Text],d [mm]\r\nM5,5\r\n"}
```

The file is UTF-8 (a byte order mark is skipped) with RFC 4180 quoting
and CRLF, read and written as the parameters CSV is; a header with
semicolons and no comma is read with `;` between fields.
