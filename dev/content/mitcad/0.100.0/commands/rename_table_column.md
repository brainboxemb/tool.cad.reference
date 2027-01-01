{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_table_column",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_table_column.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_table_column.json)

Tables

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_table_column.json)

## Native command JSON Schema

Renames a table's column; the expressions that use it follow. Its reference: model\_reference \{"command": "rename\_table\_column"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_table_column" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The column |  |
| ` new_name ` | ` string ` | Yes | Its new name |  |
| ` table ` | ` string ` | Yes | The table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_table_column",
    "name": "dk",
    "new_name": "head",
    "table": "Screws"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a table's column; the expressions that use it follow. Its reference: model_reference {\"command\": \"rename_table_column\"}.",
  "examples": [
    {
      "cmd": "rename_table_column",
      "name": "dk",
      "new_name": "head",
      "table": "Screws"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_table_column"
    },
    "name": {
      "description": "The column",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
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
    "name",
    "new_name"
  ],
  "title": "rename_table_column",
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

Tables

| Command | Fields | Result |
|---|---|---|
| `rename_table_column` | `table`, `name`, `new_name` | `{}`; the same; undo step `Rename Column <table>.<name> to <new_name>` |
