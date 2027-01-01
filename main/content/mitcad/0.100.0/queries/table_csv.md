{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "table_csv",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/table_csv.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/table_csv.json)

Tables \> Tables as CSV

## Native reference text

Tables > Tables as CSV

| Query | Fields | Result |
|---|---|---|
| `table_csv` | `name` | `csv`: the table as CSV, `rows`: its number of rows |

### Tables > Tables as CSV

```json
{"query": "table_csv", "name": "Screws"}
{"query": "table_csv_preview", "name": "Screws", "csv": "Size [Text];d [mm]\r\nM5;5\r\n"}
{"cmd": "import_table_csv", "name": "Screws", "csv": "Size [Text],d [mm]\r\nM5,5\r\n"}
```

The file is UTF-8 (a byte order mark is skipped) with RFC 4180 quoting
and CRLF, read and written as the parameters CSV is; a header with
semicolons and no comma is read with `;` between fields.
