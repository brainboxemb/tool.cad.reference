{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_table.json)

Tables

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_table.json)

## Native command JSON Schema

Renames a table; the expressions that use it follow. Its reference: model\_reference \{"command": "rename\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_table" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The table |  |
| ` new_name ` | ` string ` | Yes | Its new name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_table",
    "name": "Screws",
    "new_name": "Bolts"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a table; the expressions that use it follow. Its reference: model_reference {\"command\": \"rename_table\"}.",
  "examples": [
    {
      "cmd": "rename_table",
      "name": "Screws",
      "new_name": "Bolts"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_table"
    },
    "name": {
      "description": "The table",
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "new_name"
  ],
  "title": "rename_table",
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
| `rename_table` | `name`, `new_name` | `{}`; the expressions, limits, configuration values and rules that use it follow, and so do the distances and angles of explode steps and the values of CAM setups and operations; undo step `Rename Table <name> to <new_name>` |
