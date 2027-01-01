{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_nest",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_nest.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_nest.json)

Nest Parts

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_nest.json)

## Native command JSON Schema

Deletes a nest with its sheets' setups. One undo step. Result: nest. Its reference: model\_reference \{"command": "delete\_nest"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_nest" ` | Yes |  |  |
| ` nest ` | ` integer ` | Yes | The nest's id |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_nest",
    "nest": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a nest with its sheets' setups. One undo step. Result: nest. Its reference: model_reference {\"command\": \"delete_nest\"}.",
  "examples": [
    {
      "cmd": "delete_nest",
      "nest": 1
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_nest"
    },
    "nest": {
      "description": "The nest's id",
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "nest"
  ],
  "title": "delete_nest",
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

Nest Parts

| Command | Fields | Result |
|---|---|---|
| `delete_nest` | `nest` | `{nest}`: the nest deleted with its sheets' setups; undo step `Delete Nest` |
