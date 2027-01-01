{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_page_folder",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_page_folder.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_page_folder.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_page_folder.json)

## Native command JSON Schema

Deletes a folder with its pages. An agent's deletion moves their to-dos to the To-dos page. Its reference: model\_reference \{"command": "delete\_page\_folder"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_page_folder" ` | Yes |  |  |
| ` path ` | ` string ` | Yes | The folder's path (Tests/Loads) |  |
| ` author ` | ` string ` | No | Set by MCP to the client's name; a value given is replaced |  |
| ` component ` | ` string ` | No | The component whose Notebook it is (C2); left out: the root's |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_page_folder",
    "path": "Tests"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a folder with its pages. An agent's deletion moves their to-dos to the To-dos page. Its reference: model_reference {\"command\": \"delete_page_folder\"}.",
  "examples": [
    {
      "cmd": "delete_page_folder",
      "path": "Tests"
    }
  ],
  "properties": {
    "author": {
      "description": "Set by MCP to the client's name; a value given is replaced",
      "type": "string"
    },
    "cmd": {
      "const": "delete_page_folder"
    },
    "component": {
      "description": "The component whose Notebook it is (C2); left out: the root's",
      "type": "string"
    },
    "path": {
      "description": "The folder's path (Tests/Loads)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "path"
  ],
  "title": "delete_page_folder",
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
| `add_page_folder`, `rename_page_folder`, `delete_page_folder` | `path`, `component`; `to` when renamed | `changed` |
