{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_comment",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_comment.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_comment.json)

Comments

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_comment.json)

## Native command JSON Schema

Deletes a comment; its id is not given again. Its reference: model\_reference \{"command": "delete\_comment"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_comment" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The comment (C3) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_comment",
    "id": "C1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a comment; its id is not given again. Its reference: model_reference {\"command\": \"delete_comment\"}.",
  "examples": [
    {
      "cmd": "delete_comment",
      "id": "C1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_comment"
    },
    "id": {
      "description": "The comment (C3)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_comment",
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

Comments

| Command | Fields | Result |
|---|---|---|
| `delete_comment` | `id` | undo step `Delete Comment C1`; its id is not given again |
