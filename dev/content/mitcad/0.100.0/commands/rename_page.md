{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_page.json)

## Native command JSON Schema

Renames a page; every link to it follows in the same undo step. Result: changed. Its reference: model\_reference \{"command": "rename\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_page" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The page (N3), as the notebook query lists it | minLength: ` 1 ` |
| ` name ` | ` string ` | Yes | Its new name, not one of another page in its folder |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_page",
    "id": "N1",
    "name": "Load test"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a page; every link to it follows in the same undo step. Result: changed. Its reference: model_reference {\"command\": \"rename_page\"}.",
  "examples": [
    {
      "cmd": "rename_page",
      "id": "N1",
      "name": "Load test"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_page"
    },
    "id": {
      "description": "The page (N3), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    },
    "name": {
      "description": "Its new name, not one of another page in its folder",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id",
    "name"
  ],
  "title": "rename_page",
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
| `rename_page` | `id`, `name` | `changed` |
