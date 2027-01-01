{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "generate_configuration_rows",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/generate_configuration_rows.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/generate_configuration_rows.json)

Configurations: options, rows and rules \> Configurations and tables

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/generate_configuration_rows.json)

## Native command JSON Schema

One configuration row per key of a table's column, setting an option to it. Result: rows, added, updated, created, moves. Its reference: model\_reference \{"command": "generate\_configuration\_rows"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "generate_configuration_rows" ` | Yes |  |  |
| ` column ` | ` string ` | Yes | Its column of keys |  |
| ` option ` | ` string ` | Yes | The option (a user parameter) the rows set |  |
| ` table ` | ` string ` | Yes | The table |  |
| ` columns ` | ` array ` of (` string `) | No | Other columns of the table as the closed table's parameter columns |  |


### Structure: ` columns `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "generate_configuration_rows",
    "column": "Size",
    "option": "Size",
    "table": "Screws"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "One configuration row per key of a table's column, setting an option to it. Result: rows, added, updated, created, moves. Its reference: model_reference {\"command\": \"generate_configuration_rows\"}.",
  "examples": [
    {
      "cmd": "generate_configuration_rows",
      "column": "Size",
      "option": "Size",
      "table": "Screws"
    }
  ],
  "properties": {
    "cmd": {
      "const": "generate_configuration_rows"
    },
    "column": {
      "description": "Its column of keys",
      "type": "string"
    },
    "columns": {
      "description": "Other columns of the table as the closed table's parameter columns",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "option": {
      "description": "The option (a user parameter) the rows set",
      "type": "string"
    },
    "table": {
      "description": "The table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "table",
    "column",
    "option"
  ],
  "title": "generate_configuration_rows",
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

Configurations: options, rows and rules > Configurations and tables

| Command | Fields | Result |
|---|---|---|
| `generate_configuration_rows` | `table`, `column`, `option` (a user parameter), `columns` (optional: other columns of the table as parameter columns, [Filling a closed table](#filling-a-closed-table)) | `rows` (the rows of the column's keys, in the table's order), `added`, `updated` (row names), `created` (the parameters the columns made), `moves`; one undo step `Generate Rows from Screws` (the parameters made, the rows and the table; undo takes the parameters made back too), nothing recomputed |

### Configurations: options, rows and rules > Filling a closed table

**Generated rows with columns.** `generate_configuration_rows` takes
`columns`, other columns of the table:

```json
{"cmd": "generate_configuration_rows", "table": "Screws", "column": "Size",
 "option": "Size", "columns": ["d", "k"]}
```

- Each column sets the parameter of its name in every row, from the first
  row of the table with the row's key (a column of the option's kind and
  dimension, or a unitless one read in the parameter's unit, as for the
  key). A parameter that is an option of the table takes it as the
  option's value; any other becomes a parameter column of the table
  (`parameters`), and the table becomes closed. An empty cell takes the
  row's value of that parameter out.

- A parameter the design lacks is made with the column's unit (`Text` for
  a text column, none for a unitless one), its expression the value of the
  row the options choose at the time, else of the first row; `created` lists them.
  A column whose name no parameter can have (`in`, `m`) is refused.

- A row of the same name is updated (listed in `updated` when a value
  changed), the others added. In a closed table, a row without a value of
  an option takes the option's current value (its constant expression).

| Command | Fields | Result |
|---|---|---|
| `import_configuration_rows_csv` | `csv` | what it did, as the preview, and `moves` (the cascade's, as `generate_configuration_rows`'s; empty when nothing changed); one undo step `Import Configuration Rows`, none when the table is already as the file has it; nothing recomputed |
