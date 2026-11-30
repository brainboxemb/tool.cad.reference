{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "import_table_csv",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/import_table_csv.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/import_table_csv.json)

Tables as CSV

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/import_table_csv.json)

## Native command JSON Schema

Creates a table from CSV text, or replaces it whole. Result: what it did (as the table\_csv\_preview query), moves. Its reference: model\_reference \{"command": "import\_table\_csv"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "import_table_csv" ` | Yes |  |  |
| ` csv ` | ` string ` | Yes | The CSV text: a header of column names with their units in brackets (Size \[Text\],d \[mm\]), then a row per line |  |
| ` name ` | ` string ` | Yes | The table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "import_table_csv",
    "csv": "Size [Text],dk [mm]\r\nM5,8.5\r\nM6,10\r\n",
    "name": "Screws"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Creates a table from CSV text, or replaces it whole. Result: what it did (as the table_csv_preview query), moves. Its reference: model_reference {\"command\": \"import_table_csv\"}.",
  "examples": [
    {
      "cmd": "import_table_csv",
      "csv": "Size [Text],dk [mm]\r\nM5,8.5\r\nM6,10\r\n",
      "name": "Screws"
    }
  ],
  "properties": {
    "cmd": {
      "const": "import_table_csv"
    },
    "csv": {
      "description": "The CSV text: a header of column names with their units in brackets (Size [Text],d [mm]), then a row per line",
      "type": "string"
    },
    "name": {
      "description": "The table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "csv"
  ],
  "title": "import_table_csv",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Tables as CSV

| | Fields | Result |
|---|---|---|
| command `import_table_csv` | `name`, `csv` | what it did, as the preview, and `moves`: the configuration options it moved, as `set_table`'s ([Configurations and tables](#configurations-and-tables), mitcad#849; empty when the table is already as the file has it); one undo step `Import Table <name>`, none when the table is already as the file has it |

## Configurations and tables

- **A table edit** (`set_table`, a CSV import) that takes an option's
  value out of its column moves the option before the parameters are
  evaluated with the new table: to the nearest value for a number (the
  lower of two as near), else to the default row's value when the column
  still has it, else to the column's first value. The cascade then runs as
  after any change, and `set_table`'s answer lists every move in `moves`
  (`Size M7 → M6: its possible values Screws.Size`), and so does
  `import_table_csv`'s (mitcad#849; Rust:
  `Document::configuration_moves`). A driven
  option is not moved: the edit is refused when its value would fail, as
  for any parameter. The edit and the moves are one undo step.

Tests: `core/model-base/src/configurations/from_tables.rs` (column
domains, `in_table`, generated rows, moves) and
`core/model-tests/api/src/configuration_tables_tests.rs` (the commands
with tables; `import_table_csv`'s moves).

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
