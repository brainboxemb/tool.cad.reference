{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_named_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_named_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_named_view.json)

Named views

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_named_view.json)

## Native command JSON Schema

Deletes a named view. Its reference: model\_reference \{"command": "delete\_named\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_named_view" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The named view by its name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_named_view",
    "name": "Front"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a named view. Its reference: model_reference {\"command\": \"delete_named_view\"}.",
  "examples": [
    {
      "cmd": "delete_named_view",
      "name": "Front"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_named_view"
    },
    "name": {
      "description": "The named view by its name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_named_view",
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

Named views

| Command | Fields | Result |
|---|---|---|
| `delete_named_view` | `name` | undo step |
