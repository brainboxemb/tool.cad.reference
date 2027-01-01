{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_page.json)

## Native command JSON Schema

Deletes a page. An agent's deletion moves its to-dos to the To-dos page. Its reference: model\_reference \{"command": "delete\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_page" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The page (N3), as the notebook query lists it | minLength: ` 1 ` |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_page",
    "id": "N3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a page. An agent's deletion moves its to-dos to the To-dos page. Its reference: model_reference {\"command\": \"delete_page\"}.",
  "examples": [
    {
      "cmd": "delete_page",
      "id": "N3"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "delete_page"
    },
    "id": {
      "description": "The page (N3), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_page",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `delete_page` | `id`, `author` | |
