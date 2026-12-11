{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "delete_table",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/delete_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/delete_table.json)

Tables

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/delete_table.json)

## Native command JSON Schema

Deletes a table; refused while a parameter or a configuration row uses it. Its reference: model\_reference \{"command": "delete\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_table" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_table",
    "name": "Screws"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a table; refused while a parameter or a configuration row uses it. Its reference: model_reference {\"command\": \"delete_table\"}.",
  "examples": [
    {
      "cmd": "delete_table",
      "name": "Screws"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_table"
    },
    "name": {
      "description": "The table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_table",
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

Tables

| | Fields | Result |
|---|---|---|
| command `delete_table` | `name` | `{}`; refused while a parameter or a configuration row uses it, naming them; undo step `Delete Table <name>` |
