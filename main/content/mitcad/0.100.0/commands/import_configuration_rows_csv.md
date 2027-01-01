{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "import_configuration_rows_csv",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/import_configuration_rows_csv.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/import_configuration_rows_csv.json)

Configurations: options, rows and rules \> Filling a closed table

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/import_configuration_rows_csv.json)

## Native command JSON Schema

Imports the configuration table's rows from CSV text. Result: what it did (as the configuration\_rows\_csv\_preview query), moves. Its reference: model\_reference \{"command": "import\_configuration\_rows\_csv"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "import_configuration_rows_csv" ` | Yes |  |  |
| ` csv ` | ` string ` | Yes | The CSV text, read as a table CSV: the first column of values is the key option; Name, Designation, Part Number and Supplier URL fill the rows' fields |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "import_configuration_rows_csv",
    "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Imports the configuration table's rows from CSV text. Result: what it did (as the configuration_rows_csv_preview query), moves. Its reference: model_reference {\"command\": \"import_configuration_rows_csv\"}.",
  "examples": [
    {
      "cmd": "import_configuration_rows_csv",
      "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"
    }
  ],
  "properties": {
    "cmd": {
      "const": "import_configuration_rows_csv"
    },
    "csv": {
      "description": "The CSV text, read as a table CSV: the first column of values is the key option; Name, Designation, Part Number and Supplier URL fill the rows' fields",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "csv"
  ],
  "title": "import_configuration_rows_csv",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Configurations: options, rows and rules > Filling a closed table

| Command | Fields | Result |
|---|---|---|
| `import_configuration_rows_csv` | `csv` | what it did, as the preview, and `moves` (the cascade's, as `generate_configuration_rows`'s; empty when nothing changed); one undo step `Import Configuration Rows`, none when the table is already as the file has it; nothing recomputed |

### Configurations: options, rows and rules > Filling a closed table

| Query | Fields | Result |
|---|---|---|
| `configuration_rows_csv` | none | `csv`: the rows as CSV, `rows`: their number |
| `configuration_rows_csv_preview` | `csv` | what `import_configuration_rows_csv` would do (the answer below); nothing changes |

```json
{"query": "configuration_rows_csv"}
{"query": "configuration_rows_csv_preview", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
{"cmd": "import_configuration_rows_csv", "csv": "size,d [mm],k [mm]\r\nM3,3,1.86\r\n"}
```

The file is read as a table CSV is ([Tables as CSV](#tables-as-csv): UTF-8,
RFC 4180 quoting, semicolons, units in the header's brackets, decimal
commas, inferred columns, free names, at most 10 000 rows and 100
columns).
