{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "move_page",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/move_page.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/move_page.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/move_page.json)

## Native command JSON Schema

Moves a page to a folder and a place in the list. Result: changed. Its reference: model\_reference \{"command": "move\_page"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "move_page" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The page (N3), as the notebook query lists it | minLength: ` 1 ` |
| ` before ` | ` string ` | No | The page it goes before (N2); left out: the last |  |
| ` folder ` | ` string ` | No | The folder's path, "" the top; left out: it stays |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "before": "N1",
    "cmd": "move_page",
    "folder": "Tests",
    "id": "N3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a page to a folder and a place in the list. Result: changed. Its reference: model_reference {\"command\": \"move_page\"}.",
  "examples": [
    {
      "before": "N1",
      "cmd": "move_page",
      "folder": "Tests",
      "id": "N3"
    }
  ],
  "properties": {
    "before": {
      "description": "The page it goes before (N2); left out: the last",
      "type": "string"
    },
    "cmd": {
      "const": "move_page"
    },
    "folder": {
      "description": "The folder's path, \"\" the top; left out: it stays",
      "type": "string"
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
  "title": "move_page",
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
| `move_page` | `id`, `folder` (left out: it stays), `before` (a page; left out: the end) | `changed` |
